cd /home/claude/game; for f in site/*.js; do node --check $f || exit 1; done; rm -f site/_*.html site/_g.*; ./dang.sh "$1" 2>&1 | tail -4
