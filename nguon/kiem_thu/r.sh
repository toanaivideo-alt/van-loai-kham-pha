# r.sh <giây> <script> args…: chạy, ghi ra tệp rồi in
S=$1; shift; timeout $S python3 -u "$@" > /tmp/p/o.txt 2>&1; echo "[mã $?]"; grep -v '^      \|\^\^\|^  File' /tmp/p/o.txt | cut -c1-3800 
