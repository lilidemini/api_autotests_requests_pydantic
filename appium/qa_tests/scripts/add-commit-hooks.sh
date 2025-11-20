#!/bin/sh

# Добавить пре-коммит хуки проекта в файл конфигурации арка .arcconfig в папке home пользователя.
# Если файл .arcconfig уже существует, он не будет перезаписан, а дополнен с конца.
# Это может вызвать множественное дублирование хуков ниже при повторном запуске скрипта.
# См. документацию https://docs.yandex-team.ru/devtools/src/arc/hooks#pre-commit

# При наличии ошибок в хуках - можно вручную их отключить через arc commit --no-verify

echo '[pre-commit-hook "games/qa/qa_tests"]' >> ~/.arcconfig
echo '	ya-style-hook = games/qa/qa_tests/scripts/pre-commit-style.sh' >> ~/.arcconfig
