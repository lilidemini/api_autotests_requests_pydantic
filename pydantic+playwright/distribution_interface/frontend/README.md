Автотесты
======================

## Зависимости
```
python3.11
brew
```

## Установка

автоматическая
```
make i
```

ручная
```
brew install postgresql
python3 -m pip install  -r path_to_req_file.txt
python3 -m playwright install
```

## Запуск
```
# сейчас запускаются с хоста кека, но можно подставить в мейкфайл любой
# по-дефолту запускается хромиум, но можно явно указать, напр. --browser firefox

# headless
make test-FRONTEND_PORT

# headed
make headed_test-FRONTEND_PORT
```

## Структура тестов
```
locators/                       Локаторы для элементов (обычно attr data-testid)
pages/                          Сами тесты для конкретных страниц
conftest.py                     Конфигурация авторизации и прочие конфиги
Makefile                        Скрипты запуска/установки
test_check_*.py                 Исполняемый файл, в котором запускаются тесты
```
