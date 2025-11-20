#!/bin/sh

# Применение ya style на все python файлы в коммите.
# Скрипт можно запустить вручную или добавить как pre-commit hook для автоматического применения на arc commit.

# Скрипт получает путь к корню репозитория аркадии. После через arc diff ищет имена файлов, которые были изменены и уже добавлены в коммит.
# К ним применяется ya style, все изменения добавляются и после всех пре-коммит хуков коммитятся в ветку.
# Файлы, которые не добавлены в коммит (через arc add) не будут затронуты.

ARC_ROOT=$(arc root)

cd "$ARC_ROOT/games/qa/qa_tests" || exit 1

DIFF_FILENAMES=$(arc diff --cached --name-status --relative=. | grep -e "^[^D] .*\.py$" | sed  -e "s/^[AMCR][ ]*//g")

if [ -z "$DIFF_FILENAMES" ]; then
    echo "[ya-style-hook] Nothing staged for commit or no python changes detected!"
    exit 0
fi
echo $DIFF_FILENAMES

"${ARC_ROOT}"/ya style $DIFF_FILENAMES

arc add $DIFF_FILENAMES
