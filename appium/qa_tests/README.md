# GamesAutotests

## Установка:

1. Установить Python 3.11:
   1. MacOS: https://www.python.org/downloads/macos/
   2. Windows: https://www.python.org/downloads/windows
2. Проверить корректность установки, результат должен вывести Python 3.11.x
    1. MacOS\Linux
    ```bash
    python3.11 --version
    ```
    2. Windows
    ```bash
    python --version
    # Если установлено несколько версий, понадобится указать полный путь к нужной версии (или использовать mklink)
    C:\Misc\Python311\python.exe --version
    ```
3. Установить и активировать виртуальное окружение для установки зависимостей (устанавливать лучше в домашнюю директорию пользователя, а не в папку с репозиторием)
   1. MacOS/Linux:
      ```bash
       python3.11 -m venv ~/venv
       source ~/venv/bin/activate
       ```
   2. Windows:
       ```bash
       python -m venv "%USERPROFILE%\venv"
       %USERPROFILE%\venv\Scripts\activate.bat  # для cmd.exe (recommended)
       # ИЛИ
       & "$env:USERPROFILE\venv\Scripts\Activate.ps1"  # для PowerShell
       ```
4. Установить основные зависимости (находясь в репозитории проекта `/games/qa/qa_tests/`):
    ```bash
    pip3 install -r requirements.txt
    ```
5. Для MacOS (OSX) предварительно потребуется установить [Google Chrome](https://www.google.com/intl/ru/chrome/) и chromedriver
    ```bash
    brew install --cask chromedriver && xattr -d com.apple.quarantine `which chromedriver`
    ```
6. А так же:
    ```bash
    brew install libjpeg
    # и прописать в PATH (см подсказки homebrew после установки):
    export PATH="/opt/homebrew/opt/jpeg/bin:$PATH"
    ```
7. При сложностях с установкой отдельных библиотек можно попробовать почистить кеш `rm -rf .pytest_cache` и точечно переустановить проблемную библиотеку

8. **(Опционально, mac/linux only)** Можно настроить автоформатирование файлов при коммите - необходимо выполнить скрипт:
    ```
    /bin/sh scripts/add-commit-hooks.sh
    ```
    Теперь для `arc commit` будет выполняться пре-коммит хук с форматированием, автоматически.
    (**ВНИМАНИЕ**: на Windows не тестировалось и работоспособность не гарантируется).
    Подробнее см. раздел [pre-commit хуки](#pre-commit-хуки).

## Полезные ссылки:
- [Регламент автотестов](https://wiki.yandex-team.ru/mini-stor-igr/testirovanie-jandeks.igr/reglament-avtotestov/)
- [Маппинг с тесткейсами](https://wiki.yandex-team.ru/mini-stor-igr/testirovanie-jandeks.igr/osnovnye-pravila-raboty-v-testpalm-dlja-proekta-games/testcases-rules/kak-mappit-avtotesty-s-ruchnymi-testami/)
- [Как разбирать падения тестов](https://wiki.yandex-team.ru/mini-stor-igr/testirovanie-jandeks.igr/autotests-read-guide/)
- [Как запускать автотесты админки](https://wiki.yandex-team.ru/mini-stor-igr/testirovanie-jandeks.igr/admin-autotests/)
- [Инфраструктура](https://wiki.yandex-team.ru/mini-stor-igr/testirovanie-jandeks.igr/automation-infra/)
- [Генерация пользователей для автотестов](https://wiki.yandex-team.ru/mini-stor-igr/testirovanie-jandeks.igr/automation-infra/kak-sozdavat-novyx-polzovatelejj-dlja-avtotestov/)

## Создание теста:
1. Подтянуть свежий trunk, создать от него ветку с ID задачи, например, `GAMESAUTOMATION-NNN` или `test/GAMES-NNN` (если для задачи разработки)
2. Создать метод теста в базовой странице тестов этой категории (начинается с "test_")
3. Описать шаги тестового сценария в коде
4. Проверить тест в стандартном режиме (с отрисовкой браузера)
5. Подумать, возможно ли вынести часть проверок в метод класса страницы или объекта для переиспользования, вынести при возможности
6. Проверить, что не сломались другие тесты
7. Проверить работу теста в разных окружениях (престейбл, краудтестинг, прод)
8. Закоммитить изменения и запушить ветку
9. Создать пуллреквест

## Создание тестов для новой страницы или элемента:
1. Описать локаторы
2. Создать класс страницы или элемента
3. Создать тесты

## В имя или параметризацию теста можно добавить специальные параметры:
- `mobile` - для запуска теста в мобильном эмуляторе (по дефолту - портретная ориентация). К этому спецслову можно также добавить:
  - `tablet` - для запуска эмулятора планшета
  - `landscape` - альбомная ориентация эмулированного девайса
- `mobile_ios` - для запуска теста в мобильном эмуляторе с iOS User Agent (по дефолту - портретная ориентация). Аналогично `mobile` можно также добавить:
  - `landscape` - альбомная ориентация эмулированного девайса
- `_custom_exp_` и номер эксперимента - запуск теста под экспериментом
- `_gdpr_` - появление GDPR плашки в автотесте и использование в тесте ТОЛЬКО VPN GDPR страны вне зависимости от переданных настроек (только для Proxy запусков)
- `_usa_only_` - использование в тесте ТОЛЬКО VPN США вне зависимости от переданных настроек (только для Proxy запусков)
- `_ru_only_` - использование в тесте ТОЛЬКО VPN России вне зависимости от переданных настроек (только для Proxy запусков)
- `_eu_only_` - использование в тесте ТОЛЬКО VPN Европейской страны вне зависимости от переданных настроек (только для Proxy запусков)
- `_hscreenshot_` - включение headless режима запуска браузера
- `_eng_browser` - для запуска теста в браузере на английском языке


### Каждый тест должен содержать указание на список поддерживаемых сервисов
В каждом тесте используем декоратор, который содержит список поддерживаемых сервисов: `@pytest.mark.applicable_services('yandex', 'playhop')`.
Для самых частых сценариев лучше использовать готовые списки сервисов:
- `@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)` - тест актуален для всех сервисов (и Яндекс, и Playhop, и иные межнар сервисы, которые мы будем добавлять)
- `@pytest.mark.applicable_services(*INT_SERVICES)` - тест только для межнар сервисов вроде Playhop или иных доменов
- `@pytest.mark.applicable_services(ServiceNames.YANDEX)` - тест только для Яндекс домена

### Название теста не должно быть длинным
Необходимо стараться не писать длинные названия тестов, а также ids в параметризации. Длинные нейминги могут быть обрезаны со стороны SW и параметры не будут применены.

### IDs параметризованного теста пишем на английском языке
При написании ids в тесте (например, `ids=['portrait', 'landscape']`) используем английский язык.

## Запуск тестов:
Для запусков на удаленных машинах необходим токен авторизации робота SurfWax `surfwax-oauth-temp`. Получить его можно в [секретнице](https://yav.yandex-team.ru/secret/sec-01h9r1404yckye0kgn7ecphgwb/).
PyTest: `pytest -v -s --alluredir=./reports  --sw-oauth=<oAuth> --manual=true --enable_headless=True`
Параметр `--manual=true` нужен для локального запуска на SW, параметр `--enable_headless=True` включает запуск тестов в headless по умолчанию (кроме тестов, размеченных как `@pytest.mark.not_for_headless`)

### Запуск локальных тестов
Для запуска локальных тестов требуется указать токен авторизации робота SurfWax `surfwax-oauth-temp`. Получить его можно в [секретнице](https://yav.yandex-team.ru/secret/sec-01h9r1404yckye0kgn7ecphgwb/).

Если значение токена изменится, то нужно поменять его в секретнице

`pytest -v -s --alluredir=./reports --games_local=True --sw-oauth=<oAuth>`

### Запуск локальных тестов на Playhop
PyTest: добавить к команде `--games_service=playhop`
При запуске `--custom_url` - ссылка должна быть на стенд Playhop, например, `--games_service=playhop --custom_url="https://games-test.playhop.com/"`

### Запуск локальных тестов в admin консоли
Поддерживается только testing и prestable окружения
Конфиг запуска в целом такой же как для обычных запусков, но дополнительно с admin_token и api_token аргументами, значения можно взять в [секретнице](https://yav.yandex-team.ru/secret/sec-01h9r1404yckye0kgn7ecphgwb/).
`pytest -v -s tests/admin/admin_module_developer_tests.py --games_env=prestable --admin_token=<test-admin-token> --api_token=<test-api-token-prest> --alluredir=./reports --games_local=True --sw-oauth=<oAuth> --manual=True`


### Запуск конкретного теста:
PyTest: `pytest -v -s --alluredir=./reports tests/screenshot/test_screenshot.py::test_popup_shortcut_screenshot --sw-oauth=<oAuth>`

### Запуск только скриншотных тестов:
PyTest: `pytest -v -s --alluredir=./reports tests/screenshot --sw-oauth=<oAuth> --manual=true --enable_headless=True`
Для обновления [эталонных скриншотов](https://a.yandex-team.ru/arcadia/games/qa/qa_tests/data/screenshot_tests_files/basic) - добавить аргументы `--manual=true --update_screenshots=1 --enable_headless=True` (скриншотные тесты проверяем и переснимаем скриншоты только на remote SurfWax сессии)

### Распараллелить запуск тестов:
PyTest: Добавить к команде: `-n=10`

### Запустить тесты на prestable:
PyTest: в yatest_sham.py прописать `games_env=prestable`

### Запустить тесты на crowdtest:
PyTest: в yatest_sham.py прописать `games_env=crowdtest` `crowd_pwd=<секрет crowd-password>`

Секрет `crowd-password` можно взять в [секретнице](https://yav.yandex-team.ru/secret/sec-01h9r1404yckye0kgn7ecphgwb/) или узнать у olga-taran

### Запустить тесты с API:
В аргументы запуска добавить --api_token= или --api_token_testing= токены брать из [секретницы](https://yav.yandex-team.ru/secret/sec-01h9r1404yckye0kgn7ecphgwb/explore/version/ver-01hna1y16kt4snhbhadrf1f1je/)

### Запустить тесты под экспериментами:
PyTest: в yatest_sham.py прописать `games_exp=<test-ids>`

Прописать после = тестиды экспериментов: `games_exp=1`

Несколько экспериментов записываются через `_` : `games_exp=1_22_123456`

По умолчанию тесты запускаются с `test-id=1` (Чистый Яндекс) - чтобы на сессию не наслоились другие эксперименты


### Запустить международные тесты через Animals Proxy:
Для локального запуска добавить `--games_local=True --animals_proxy_port=4017 --tvm_secret=<client_secret>`.
Значение `animals_proxy_port` можно подставить любое из https://animals.yandex-team.ru/credentials (важно - обратите внимание, что GDPR тесты будут падать в не-GDPR стране)
Секрет `client_secret` можно взять в [секретнице](https://yav.yandex-team.ru/secret/sec-01hp49cs23ra4eb0mc1n56hwpd/explore/versions)

Для запуска на краудтестинге к аргументам выше нужно также добавить `--crowd_webauth_token=<webauth_oauth_token> --games_env=crowdtest --crowd_pwd=<секрет crowd-password>`

Персональный webauth_oauth_token можно получить, если открыть нужный краудтестинг стенд в браузере, залогиниться через стафф-аккаунт, открыть DevTools и в Cookies найти поле webauth_oauth_token. Именно его значение целиком нужно передать аргументом в команду. Этот токен является короткоживущим и используется только для доступа к краудтестинг-стенду, ни к чему больше доступ он не предоставляет.
Секрет `crowd-password` можно взять в [секретнице](https://yav.yandex-team.ru/secret/sec-01h9r1404yckye0kgn7ecphgwb/) или узнать у olga-taran

### Показать отчёт allure после запуска тестов:
`allure serve reports`

Для Аркадии: готовый отчёт генерируется в директорию allure-report

## CI
https://a.yandex-team.ru/projects/yandex-game-store/ci?autoSelect=true
- Основной робот: [robot-games](https://staff.yandex-team.ru/robot-games)
- Секреты робота: [в секретнице](https://yav.yandex-team.ru/secret/sec-01h9r1404yckye0kgn7ecphgwb/)
- Робот для интеграции с allure-testops: [allure-robots](https://yav.yandex-team.ru/secret/sec-01gv55wn6bkxe7jdv0a77pykn6/)


## Как запустить автотесты на конкретное окружение в CI:
1. Открыть Run Autotests custom:
https://a.yandex-team.ru/projects/yandex-game-store/ci/actions/launches?dir=games%2Fqa%2Fqa_tests&id=custom-params-autotests-flow
2. Нажать на запуск "Run action"
https://jing.yandex-team.ru/files/zemiratul/2023-07-03T13:11:35Z.eb19be6.png
3. Если нужно запустить на конкретной ветке тестов (для дебага, например) - поменять trunk на нужную ветку:
https://jing.yandex-team.ru/files/zemiratul/2023-07-03T13:14:35Z.4fe4daf.png
4. Если нужно запустить на конкретном тестовом стенде - во вкладке "Custom parameters" указать URL стенда в поле "Custom Url" и выбрать Окружение:
https://jing.yandex-team.ru/files/zemiratul/2023-07-03T13:17:08Z.af188e6.png
5. Если нужно запустить только конкретные модули - во вкладке "Custom parameters" указать их в "Exact Tests" через пробел:
https://jing.yandex-team.ru/files/zemiratul/2023-07-03T13:21:44Z.a5acce6.png
6. Если нужно запустить тесты на Playhop - отмечаем чекбокс "Playhop", для кастомного стенда - указываем ссылку на Playhop стенд:
https://jing.yandex-team.ru/files/olga-taran/2023-10-12T17:26:41Z.e36ddec.png
7. Нажать на "Run action"

## Разное
1. При добавлении файла с новыми тестами не забудь прописать его в ya.make

## Форматировать код по стайлгайдам Arcadia
```ya style``` или pre-commit хуком (см. [установка п. 6](#установка))

## Работа с PR
Краткое вступление:
PR (Pull request) / ПР (пулл реквест) - запрос на слияние написанного кода с основной веткой для дальнейшей публикации.
При каждом PR формируется отдельная страница, где коллеги могут оставить комментарии или внести дополнительные изменения в его код.

   `Как создать PR:`
1. Открыть PyCharm
2. Создать новую ветку
   * В правом нижнем углу нажать на "иконку git" -> "Create new branch" (т.е. мы создаем свою ветку, в которой будут вноситься изменения)
   * или
   * Верхняя панель меню: "VSC" -> "arc" -> "Create new branch"
3. Указать "Base branch" (базовая ветка, от которой мы отводим свою, т.е. с неё мы сделаем свою локальную копию) и "New branch name" (название для ветки)
   * "Base branch":
     * "Current" - за основу берется текущая ветка, в которой мы находимся
     * "Latest trunk" - за основу берется последняя актуальная версия из trunk (транк, он же master / main)
     * "Latest heated" - Для нас фактически не актуально. За основу берется отдельная ветка, в которой вся сборка максимально закеширована в глобальном распределенном кеше.
   * "New branch name": Копируем название нашего тикета, по которому планируем вносить изменения (например, `GAMESAUTOMATION-80`) или если добавляем PR к задаче разработки - добавляем префикс `test/GAMES-80` -> OK

   `Примечание "Несколько PR":`

    Если по задаче потребуется несколько PR, то дописываем порядковый номер (GAMESAUTOMATION-80-1 и т.д.)

   `Примечание "Как создать PR через консоль":`

   * Подтянуть изменения
     * arc pull
   * Создать новую ветку и перейти в неё
     * arc co -b <название ветки>
   * Посмотреть изменения
     * arc st
   * Добавить измененные файлы
     * arc add <пути до нужных файлов>
   * Закоммитить изменения
     * arc commit -m "<описание коммита>"
   * Создать пуллреквест
     * arc pr create --push --no-edit
   * Отправить изменения
     * arc push
   * Переключиться на транк
     * arc co trunk
   * Подтянуть изменения
     * arc pull
   * Удалить ветку
     * arc br -D <название ветки>

   `Примечание "Как проверить, что я нахожусь в нужной ветке":`

    После создания ветки PyCharm автоматически переключит на созданную локальную ветку (выполнит checkout). Убедиться в этом можно, посмотрев на название ветки в правом нижнем углу, где расположена иконка git.
    Или выполнить команду arc st (arc status), отобразится текущая ветка и изменения, если есть.
4. Выполнить необходимые действия в рамках нашего тикета (написать новые тесты, внести изменения в старые и т.д.)
5. Нажать на "иконку commit" (сделать коммит / закоммитить)
6. В новом диалоговом окне выполнить действия:
   * Выбрать нужные файлы, которые хотим закоммитить
   * В Commit message указать название нашего тикета
   * Нажать на "стрелочку у кнопки Сommit" -> "Commit and Push" (либо "Commit, Push and create PR", если вы хотите сразу создать PR)
7. В новом диалоговом окне нажать на "стрелочку у кнопки Push" -> "Push and create PR"

   `Примечание "Окно Push and create PR":`

    Данное окно позволяет нам посмотреть на итоговый коммит. Если выполнили команду "Commit, Push and create PR", то окна не будет
8. В новом диалоговом окне Create Pull Request нажимаем на Create

   `Примечание "PR создан":`

    PyCharm выполнит команду создания PR и уведомит об этом сообщением "Pull request created". Можно из PyCharm сразу перейти на веб-форму PR, либо через свой профиль в Arc

   `Как работать с PR:`
1. Открыть Веб-форму с нашим PR и выполнить действия:
   * Добавить Reviewers (ревьюеров, которые будут проверять изменения на корректность)
     * Для непростых PR (рефакторинг, новые методы и проч.) - можно привлекать бекенд-разработку к кодревью
   * Нажать на "Publish" (опубликовать коммит для команды ревьюеров, чтобы они могли его увидеть и проверить)

   `Примечание "Правки PR":`

    Т.к. внесение изменений - это динамический процесс, если необходимо после создания PR добавить новые правки (что-то забыли), то создавать новую ветку и PR не нужно. Необходимо убедиться, что мы находимся в нашей ветке, внести свои правки, выполнить "Commit and Push" -> "Push". И в созданном PR появятся новые изменения
2. Для ревью также нужно запустить автотесты на своей ветке
    * Для удобства: в PR можно запустить проверку `games/qa/qa_tests: Run Autotests PR Check`
    * Для проверки Playhop или запусков отдельных тестов - открыть [Run Autotests custom](https://a.yandex-team.ru/projects/yandex-game-store/ci/actions/launches?dir=games%2Fqa%2Fqa_tests&id=custom-params-autotests-flow):
    * Указать свою ветку с изменениями в "Branch"
    * Указать окружение "games_env" - Crowdtest/Production
    * Запустить, дождаться результатов
    * Оставить комментарий в ПРе:

    `Пример:`

    Prestable:
*Ссылка*
*Описание результата прогона*

    Production Playhop:
*Ссылка*
*Описание результата прогона*

   `Примечание "Запуск автотестов во время PR":`

    Запуск автотестов необходим для того, чтобы убедиться, что новые изменения не сломали существующие тесты, а если есть какие-либо ошибки, то они не связаны с нашими правками
3. Дождаться, когда обязательные ревьюеры проверят PR и подтвердят его (Шипнут / выполнят Ship)

   `Примечание "Правки PR во время ревью":`

    Во время ревью может возникнуть ситуация, что найдены какие-либо ошибки, неточности (ревьюером и/или автопроверкой в CI). Необходимо устранить замечания в коде и закоммитить их.
4. Добавить свои изменения в транк (Выполнить "merge")


## Pre-commit хуки
- [Документация arc](https://docs.yandex-team.ru/devtools/src/arc/hooks#pre-commit)

При выполнении коммита `arc commit` будут автоматически запущены скрипты, указанные в файле конфигурации `.arcconfig` (если есть и расположен в домашней директории `$HOME`).

Эти проверки можно пропустить в случае поломок скриптов через флаг `--no-verify`: `arc commit --no-verify`

Все скрипты распологаются в папке `scripts` в репозитории проекта. Подробности о том, что делает каждый из них - можно прочитать в комментариях внутри файлов.

**Установка**
1. Найти файл `scripts/add-commit-hooks.sh`
2. Запустить этот скрипт (из IDE или командой `/bin/sh scripts/add-commit-hooks.sh`)
3. Теперь на arc commit будет выполняться пре-коммит хук с форматированием, автоматически

Скрипт создает/дополняет файл конфигурации аркадии `.arcconfig`, который находится в домашней папке пользователя, добавляя в него хук и путь к скрипту.
Множественный запуск этого скрипта, конечно, повлечет дублирование в файле списка хуков. Тогда необходимо подчистить руками или удалить/забэкапить исходный файл `.arcconfig` и переустановить хуки.

**ВНИМАНИЕ**: на Windows не тестировалось и работоспособность не гарантируется


