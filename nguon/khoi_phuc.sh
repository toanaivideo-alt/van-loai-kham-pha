#!/bin/bash
# Dựng lại chỗ làm việc từ kho GitHub trên một máy Linux mới. Chạy: bash nguon/khoi_phuc.sh
set -e
R=$(cd "$(dirname "$0")/.." && pwd); N=$R/nguon; G=/home/claude/game; M=/home/claude/mh
if [ "$R" != /home/claude/van-loai-kham-pha ]; then mkdir -p /home/claude; ln -sfn "$R" /home/claude/van-loai-kham-pha; fi
if [ -e $G/vaC.py ] && [ "$1" != de ]; then echo "Đã có $G. Thêm chữ 'de' ở cuối lệnh nếu muốn ghi đè."; exit 1; fi
mkdir -p $G/site/mau $M /tmp/p
cp -r $N/game/. $G/; mv $G/play.html $G/site/play.html; cp -r $N/mh/. $M/; cp $N/kiem_thu/* /tmp/p/
# bản đã dựng ở gốc kho: bỏ số phiên bản trong tên tệp rồi đặt vào site
cp $R/*.js $R/*.webp $R/*.png $R/bia.jpg $R/manifest.json $G/site/; cp $R/mau/* $G/site/mau/
sed -i -E 's/\?v=[0-9]+//g' $G/site/game.js $G/site/worker.js $G/site/dat.js
chmod +x $G/*.sh; mkdir -p /home/claude/vl; cp -r $N/lam_mau/vl/. /home/claude/vl/; for d in rua voi vuon xuong; do mkdir -p $M/$d; cp -r $N/lam_mau/$d/. $M/$d/ 2>/dev/null || true; done
echo "Xong. Dựng: bash /tmp/p/bd.sh   Thử: bash /tmp/p/r.sh 110 /tmp/p/xt.py   Đăng: bash /tmp/p/dl.sh \"nội dung\""
