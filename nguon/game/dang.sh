#!/bin/bash
# chép bản đã dựng sang kho GitHub, gắn số phiên bản rồi đẩy lên
set -e
S=/home/claude/game/site; R=/home/claude/van-loai-kham-pha; V=$(date +%s)
cp $S/*.js $S/tn*.webp $S/nha*.webp $S/nv.webp $S/bia.jpg $S/icon*.png $S/manifest.json $R/; rm -f $R/mau/ng_nam_* $R/mau/ng_nu_*; cp $S/mau/*.js $S/mau/*.webp $R/mau/; cp $S/play.html $R/index.html; cd $R
sed -i -E "s/src=\"([a-z0-9_.]+\.js)\"/src=\"\1?v=$V\"/g" index.html
sed -i "s/new Worker('worker.js')/new Worker('worker.js?v=$V')/" game.js
sed -i "s/new Worker('dat.js')/new Worker('dat.js?v=$V')/" game.js
sed -i -E "s/'([a-z0-9_.]+\.js)'/'\1?v=$V'/g" worker.js dat.js
grep -c "?v=$V" index.html game.js worker.js
bash /home/claude/game/luu_nguon.sh; cd $R; git add -A; git commit -qm "${1:-Cập nhật trò chơi}"; git push 2>&1 | tail -1; echo $V
