cd /home/claude/game; python3 vaA.py >/dev/null && python3 vaB.py && python3 vaC.py && node --check site/game.js 2>&1 | head -4
for f in site/*.js; do node --check $f 2>&1 | head -c 400; done
