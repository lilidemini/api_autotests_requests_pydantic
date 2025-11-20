from collections import defaultdict
from itertools import cycle

from xdist.scheduler import LoadScheduling


class CustomScheduling(LoadScheduling):
    """
    Минимальное переопределение класса LoadScheduling для более равномерной загрузки воркеров.
    xdist по-умолчанию распределяет сразу все тесты по потокам, здесь мы сохраняем 2 теста на поток за раз,
    чтобы освободившиеся быстрее потоки быстрее забирали тесты из общей очереди.

    Там уже есть механизм балансировки тестов внутри check_schedule()
    на основе maxschedchunk - тут хардкодим значение на 1,
    чтобы по итогу рабочая пачка была из двух тестов - 1 в работе и 1 ожидает.

    В самом schedule делаем следующее (код частично копирует такой из родительского класса):
    -   собираем все тесты
    -   определяем initial_batch - либо у нас по 2 теста на каждый воркер для исходного распределения,
        либо мы распределяем все имеющиеся тесты
    -   фильтруем тесты с xdist_group
    -   сгруппированные тесты в первую очередь отправляем по воркерам
    (сразу полностью, смысла в них пачку до 2 ограничивать пока нет ибо так и так те же самые тесты попадут на тот же воркер,
    но в будущем есть смысл подтюнить в зависимости статистики скорости тестов, но сейчас хватит и этого)
    -   на основе initial_batch проходимся по воркерам и докидываем оставшиеся тесты,
    при этом в первую очередь заполняя наименее загруженные
    (на случай, если будет много групповых тестов на одном воркере и мало на других, чтобы этот самый загруженный воркер пропустить)

    Так, у нас первичная пачка тестов либо все сгруппированные тесты + по 2 на каждый оставшийся воркер максимум, либо все тесты сразу (если их меньше, чем нужно для воркеров)

    Далее дефолтное дораскидывание тестов
    внутри check_schedule базового класса - если на воркере остался 1 тест, докидываем еще 1.
    """

    def __init__(self, config, log=None):
        super().__init__(config, log)
        self.maxschedchunk = 1

    def schedule(self):
        """
        Initiate distribution of the test collection

        Initiate scheduling of the items across the nodes.  If this
        gets called again later it behaves the same as calling
        ``.check_schedule()`` on all nodes so that newly added nodes
        will start to be used.

        This is called by the ``DSession.worker_collectionfinish`` hook
        if ``.collection_is_completed`` is True.
        """
        assert self.collection_is_completed

        # Initial distribution already happened, reschedule on all nodes
        if self.collection is not None:
            for node in self.nodes:
                self.check_schedule(node)
            return

        if not self._check_nodes_have_same_collection():
            self.log("**Different tests collected, aborting run**")
            return

        # Collections are identical, create the index of pending items.
        self.collection = list(self.node2collection.values())[0]
        if not self.collection:
            return

        # A list of ordered indices of collected tests
        self.pending[:] = range(len(self.collection))

        # Send a batch of tests to run. If we don't have at least two
        # tests per node, we have to send them all so that we can send
        # shutdown signals and get all nodes working.
        initial_batch = min(len(self.pending), 2 * len(self.nodes))

        # Filtering grouped tests
        group_pending = defaultdict(list)
        for idx, testname in enumerate(self.collection):
            if testname.rfind('@') > testname.rfind(']'):
                group_pending[testname.split('@')[-1]].append(idx)
                self.pending.remove(idx)

        # Distribute all of xdist_group tests first across available workers
        if group_pending:
            nodes = cycle(self.nodes)
            for group_tests in group_pending.values():
                node = next(nodes)
                self.node2pending[node].extend(group_tests)
                node.send_runtest_some(group_tests)

        # Distribute tests round-robin up to the batch size (or until we run out),
        # starting with the least loaded nodes
        nodes = cycle(self.nodes)
        for _ in range(initial_batch):
            min_pending = len(min(self.node2pending.values(), key=len))
            node = next(nodes)
            if len(self.node2pending[node]) <= min_pending:
                self._send_tests(node, 1)

        if not self.pending:
            # initial distribution sent all tests, start node shutdown
            for node in self.nodes:
                node.shutdown()
