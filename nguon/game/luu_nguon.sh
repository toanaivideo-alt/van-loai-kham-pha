#!/bin/bash
# chép toàn bộ mã nguồn, công cụ dựng và kịch bản thử vào thư mục nguon/ của kho GitHub
set -e
G=/home/claude/game; M=/home/claude/mh; V=/home/claude/vl; N=/home/claude/van-loai-kham-pha/nguon
mkdir -p $N/game/goc_site $N/game/thu $N/mh/luu_truocdt $N/kiem_thu $N/lam_mau
cp $G/moi_*.js $G/moi*.css $G/vaA.py $G/vaB.py $G/vaC.py $G/css.py $G/lap.sh $G/dang.sh $G/luu_nguon.sh $G/choi.py $G/thunap.py $G/anhnho.py $G/package.json $N/game/
cp $G/goc_site/game.js $N/game/goc_site/; cp $G/thu/*.js $N/game/thu/; cp $G/site/play.html $N/game/play.html
cp $M/va_dt.py $M/va_dt2.py $M/va_tk1.py $M/*.txt $N/mh/; cp $M/luu_truocdt/* $N/mh/luu_truocdt/
for f in r.sh bd.sh dl.sh d2.py d3.py d5.py d6.py m1.py m2.py m3.py xt.py pe.py lk.py q1.py bd1.py va1b.py va2b.py tt.py tt2.py; do [ -f /tmp/p/$f ] && cp /tmp/p/$f $N/kiem_thu/; done
for d in rua voi vuon xuong; do mkdir -p $N/lam_mau/$d; find $M/$d -maxdepth 1 -type f \( -name '*.py' -o -name '*.mjs' -o -name '*.js' -o -name '*.sh' \) -size -300k -exec cp {} $N/lam_mau/$d/ \; ; done
mkdir -p $N/lam_mau/vl/moi_js; cp $V/*.py $V/*.mjs $V/xem.html $N/lam_mau/vl/; cp $V/moi_js/* $N/lam_mau/vl/moi_js/
