HOST=https://cergmin.idya.yandex.ru
BASE_URL=$(HOST):$(*)
BACKEND_URL=$(HOST):$(shell expr $(*) + 100)
TEST_CMD=python3.11 -m pytest --base_url=$(BASE_URL) --backend_url=$(BACKEND_URL)

test-%:
	$(TEST_CMD)

headed_test-%:
	$(TEST_CMD) --headed -p no:flaky

i:
	brew install postgresql
	python3.11 -m pip install -r ../backend/requirements.txt --extra-index-url https://pypi.yandex-team.ru/simple/
	python3.11 -m playwright install
