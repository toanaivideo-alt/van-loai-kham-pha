# Vạn Loài khám phá: hướng dẫn sửa mã

Trò chơi 3D chạy trên trình duyệt (three.js r128, không cần máy chủ). Trang chơi: https://toanaivideo-alt.github.io/van-loai-kham-pha/

Đọc `TOM-TAT.md` để biết trò chơi có gì và những yêu cầu cố định của chủ dự án. Tệp này chỉ nói cách sửa.

## Quy tắc quan trọng nhất

- **Không sửa `game.js`, `world.js`, `index.html` ở gốc kho.** Đó là bản đã dựng, mỗi lần đăng sẽ bị ghi đè. Sửa trong `nguon/` (sau khi khôi phục là `/home/claude/game`).
- Trả lời chủ dự án bằng tiếng Việt, ngắn gọn. Làm xong thì tự chơi thử, sửa lỗi rồi đăng lên web.

## Bắt đầu trên máy mới

```bash
git clone --depth 1 https://github.com/toanaivideo-alt/van-loai-kham-pha /home/claude/van-loai-kham-pha
bash /home/claude/van-loai-kham-pha/nguon/khoi_phuc.sh     # đặt mọi thứ vào /home/claude/game, /home/claude/mh, /tmp/p
bash /tmp/p/bd.sh                                          # dựng; dòng "fCell 1" và "chú ý 4 sv.nvl" là bình thường
```

Cần Python 3, Node, và để chơi thử thì cần `pip install playwright pillow` cùng Chromium của Playwright. Các đường dẫn trên được viết cố định trong mã, đừng đổi.

Dấu hiệu hỏng khi dựng: `THIẾU …` (đoạn cần thay không còn trong mã), `HONG`, `SyntaxError`.

## Quá trình dựng

`bd.sh` chạy lần lượt:

1. `mh/va_dt.py`: tạo lại `world.js`, `flora.js`, `data*.js`… từ `mh/luu_truocdt/` và các tệp `mh/dt_*.txt` (dữ liệu loài, tầng Địa Tâm).
2. `css.py`: ghép `moi.css` và `moi_dt.css` vào `site/play.html`.
3. `lap.sh`: `vaA.py` → `vaB.py` → `vaC.py`, lấy `goc_site/game.js` làm gốc, vá dần thành `site/game.js`.

Trong `vaC.py`:

- `R("cũ","mới")` thay một đoạn mã; `G2('moi_x.js')` chèn cả tệp.
- Khối vá mới đặt ngay trước lệnh ghi tệp `open(p,'w').write(s)` cuối phần game.
- `H('cũ','mới')` ở cuối tệp vá trang HTML, luôn kèm điều kiện `if … not in t` vì trang được vá chồng nhiều lần.
- Muốn gọi hàm khi thử thì thêm tên vào `window.G={…}`.

Mọi `moi_*.js` nằm chung một vùng tên:

- Trùng `const` thì báo lỗi, nhưng **trùng `function` thì hàm sau lặng lẽ đè hàm trước**. Trước khi đặt tên mới phải tìm xem đã có chưa.
- Tên lớp CSS cũng dễ trùng. Lỗi ngày 27/12/2026 là lớp `.mlb` của la bàn đè lên khung nút lưu. Luôn viết kèm khung cha, ví dụ `#mo .mvla`.

## Chơi thử tự động

```bash
cd /home/claude/game; timeout 118 bash /tmp/p/r.sh 110 /tmp/p/<kịch bản>.py    # in ra /tmp/p/o.txt, ảnh /tmp/p/r.jpg
```

Mỗi lần chạy một kịch bản, đừng chạy hai cái cùng lúc. Trò chơi nạp mất 20–30 giây.

| Kịch bản | Việc |
|---|---|
| `xt.py` | Đi qua mọi trạng thái ở hai góc nhìn, ba nhân vật; báo xương, súng, vải hỏng và thời gian mỗi bước |
| `lk.py` | Mở các bảng, tìm nút và chữ đè nhau (`T=1` là cỡ điện thoại, `Q=help,map` chọn bảng) |
| `d2.py` | Chụp giao diện điện thoại và dò chỗ đè nhau (`WH=844x390`, `ST=di,cuoi,them…`) |
| `d5.py` | Thao tác chạm nhiều ngón: cần xoay, bắn, chụm, nút Thêm |
| `m1.py` | Ảnh động tác nhân vật từ ngoài (`NG0` số nhân vật, `GO` góc, `ST` tư thế) |
| `m2.py` | Ảnh từng nhân vật trước và sau lưng (`LS='[0,8]'`) |
| `m3.py` | Góc nhìn thứ nhất |
| `pe.py` | Bạn chơi cùng phòng |
| `va1b.py`, `va2b.py` | Chơi hết nhiệm vụ Kim tự tháp, Maya |

Mẹo:

- `choi.py` có `run`, `shot`, `den` (đứng ở một chỗ nhìn về một hướng), `ghep` (ghép ảnh). Trong trang có `tick(n, dt)` và `paint()`.
- Khi thử, vòng vẽ bị tắt, nên gọi `G.hud(.12)`, `G.aimHud()`, `G.veNhiem()` trước khi chụp giao diện.
- Dịch chuyển tức thời bằng mã thì đặt `G.KVT.o=null` trước, nếu không bộ va chạm sẽ kéo người chơi lại.

## Đăng lên web

```bash
bash /tmp/p/dl.sh "Nội dung thay đổi"
```

Lệnh này chép bản dựng và mã nguồn vào kho, gắn số phiên bản, commit rồi push. Trang cập nhật sau khoảng 3 phút.

- Sửa chất liệu hay shader thì chạy `python3 thunap.py` (khoảng 4 phút) trước khi đăng để lần nạp đầu nhanh hơn. Chỉ sửa giao diện thì không cần.
- Thêm loại tệp mới vào trang thì bổ sung vào dòng `cp` của `dang.sh`.
- Sau khi đăng, mở trang thật với `?v=<số mới>` và xem `game.js?v=` đã đổi chưa.
- Có thêm tính năng thì cập nhật `TOM-TAT.md`.

## Muốn sửa gì thì mở tệp nào

Các tệp nằm trong `nguon/game/`.

| Việc | Tệp |
|---|---|
| **Người chơi** | |
| Danh sách nhân vật, năng lực, đồ đeo | `moi_nv.js` |
| Mẫu người, da, tóc | `moi_ng.js`, `moi_nguoi.js` |
| Động tác cầm súng, chạy, ngồi, nhảy, lướt ván | `moi_dtac.js` |
| Góc nhìn thứ nhất, hình khẩu súng | `moi_gn1.js` |
| Áo choàng vải, dây đeo súng | `moi_vai.js` |
| **Giao diện** | |
| Điện thoại | `moi_dt.js`, `moi_dt.css` |
| Máy tính và kiểu chung | `moi.css`, các khối `H(…)` trong `vaC.py` |
| Độ nét, tốc độ | `moi_net.js`, `moi_muot.js`, `THANG`, `NHE` và `tuNet` (vá trong `vaC.py`) |
| Bản đồ tổng, la bàn | `laBan` trong `vaC.py`, `moi_dao.js` (tách nhãn) |
| Bảng tìm khoáng thạch | `moi_vat.js` |
| **Nhiệm vụ** | |
| Bảng nhiệm vụ, chỉ đường | `moi_nhiem.js`, `moi_thuan.js` (hàng thẻ) |
| Cốt truyện sửa tàu | `moi_truyen.js` |
| Vua Hùng, Hercules | `moi_thach.js` |
| Kim tự tháp, Maya | `moi_aicap.js`, `moi_maya.js` |
| Sinh vật huyền bí | `moi_hb.js` |
| Phòng thủ, đua vượt rào, nhiếp ảnh | `moi_dau.js`, `moi_dua.js`, `moi_anh.js` |
| **Vùng đất** | |
| Sơn Đoòng, hang | `moi_sondoong.js`, `moi_hang.js` |
| Địa Tâm | `moi_diatam.js`, `moi_diatang.js`, `moi_diatang2.js`, `moi_dtnv.js` |
| Cây Thế Giới, Fansipan, Đảo Rồng, Đảo Khổng Lồ | `moi_caytg.js`, `moi_fan.js` và `moi_dinh.js`, `moi_rong.js`, `moi_kl.js` |
| Đảo Cô Lập, Trường Thành; đảo trên trời | `moi_dao.js`; `moi_troi.js` |
| Biển, vực Mariana, câu cá | `moi_nuoc.js`, `moi_vuc.js`, `moi_cauca.js` |
| **Thú và phương tiện** | |
| Kỹ năng thú cưỡi, yên cương, nhảy và bơi | `moi_cuoi.js`, `moi_yen.js`, `moi_nhay.js` |
| Quả cầu chứa thú | `moi_cau.js` |
| Giáp robot, tàu bay, tàu lặn, phản lực | `moi_giap.js`, `moi_ptien.js`, `moi_phanluc.js` |
| Tàu mẹ, viên nang | `moi_tau.js`, `moi_nang.js` |
| **Xây dựng và va chạm** | |
| Nhà tự xây, đào và lấp đất | `moi_nha.js`, `moi_nha2.js`, `moi_dao2.js` |
| Va chạm công trình cổ; va chạm chung | `moi_kv.js`; `moi_vacham.js` |
| **Chơi chung** | |
| Phòng, đồng bộ, giọng nói, chơi đội | `moi_cung.js`, `moi_noi.js`, `moi_doi.js` |

`nguon/lam_mau/` là công cụ nặn mẫu thú, người và động tác. Chúng cần dữ liệu gốc MakeHuman và CMU mocap (rất nặng, không lưu ở đây), nên chỉ dùng để tham khảo khi muốn làm lại mẫu. Mẫu đã nặn xong nằm trong `mau/`.

## Tên biến hay gặp

`pl` người chơi, `cy` hướng nhìn và máy quay, `sv` tiến trình lưu, `S` mọi loài, `NEAR` thú quanh người, `NG` nhân vật đang vẽ, `GMN` góc nhìn thứ nhất, `DT` giao diện điện thoại, `KVL` công trình có va chạm, `CGN` phòng chơi chung, `tb` các nút đang bấm, `Q` độ nét.
