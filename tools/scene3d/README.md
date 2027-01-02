# Studio 3D dùng chung cho Easy Viet và Buddy

[Giai đoạn 19 đến 22 · Easy Viet World](WORLD.md) có vỉa hè, nhà phố, phương tiện và phim trường Sài Gòn với 10 góc quay.

[Giai đoạn 18 · Cây Việt Nam](FLORA.md) có 33 mẫu và hai góc máy so sánh trước và sau khi trồng.

[Giai đoạn 17 · Góc phố Sài Gòn](STREET.md) có 35 module, ba ô mặt tiền thay được và sáu mốc gắn cây.

[Easy Viet Studio · Bàn giao phim trường](../curriculum/STUDIO.md) chỉ cách tra một phiên, tái sử dụng vật phẩm và xuất lô thử Blender.

[Giai đoạn 16 · Tư thế ngồi](SEATED.md) dựng hàng loạt 11 nhân vật với bốn động tác theo kích thước bàn ghế và vị trí đạo cụ.

[Giai đoạn 16 · Vy đặt tách trà](VISIT.md#vy-đặt-tách-trà) đối chiếu chuyển động hai khuỷu tay ở cùng góc máy.

[Giai đoạn 15 · Hẹn bên hồ](VISIT.md) ghép hai nhân vật, cử chỉ và hội thoại trong quán trà ven hồ.

[Giai đoạn 14 · Xưởng bối cảnh](BATCH.md) dựng ba cặp ngày và đêm từ cấu hình, có trình đối chiếu và xuất JSON.

[Giai đoạn 13 · Thư viện nội thất](ROOMS.md) gồm 24 mẫu Blender liên kết với hiệu sách và góc học của Buddy.

[Giai đoạn 12 · Lớp học mùa nắng](CLASSROOM.md) gồm cảnh 3D, atlas ba lớp, trình xem 2,5D và số đo trên Chromium.

[Giai đoạn 11 · Cử chỉ đời thường](INTERACTIONS.md) gồm năm cảnh tương tác và thư viện đạo cụ có điểm đặt cổ tay.

[Giai đoạn 10 · Hội thoại trong tiệm bánh](CONVERSATION.md) gồm cảnh trao khay và bản đối chiếu chuyển động khuôn mặt của 11 nhân vật.

[Giai đoạn 9 · Thư viện 11 nhân vật và Buddy](PORTRAITS.md) gồm sáu biểu cảm và ba chủ đề trang phục.

[Giai đoạn 8 · Vy trao khay bánh cho Minh](EXCHANGE.md) gồm cận cảnh khuôn mặt, hai tay đỡ khay và bản dựng Blender.

[Giai đoạn 7 · Chuyển động toàn thân](FULL_BODY.md) gồm bước đi, tư thế ngồi nâng cốc và kiểm tra tiếp xúc.

[Giai đoạn 5–6 · Thư viện 11 nhân vật, trang phục và cảnh tiệm bánh](CAST.md) dùng chung cấu trúc xương của cảnh quán.

[Giai đoạn 4 · Thư viện động tác, trao ly và khẩu hình](PERFORMANCE.md) gồm tệp Blender và cách thử với bản thu cục bộ.

[Giai đoạn 3 · Chuyển động và trình phát bài A1](MOTION.md) dùng lại nhân vật và ly cà phê của giai đoạn 2.

[Giai đoạn 2 · Quán vỉa hè Sài Gòn](CAFE.md) dùng lại studio, ánh sáng và thư viện Buddy.

Giai đoạn 1 theo [ADR-008](../../docs/adr/ADR-008-shared-3d-authoring.md). Cảnh góc học tập dùng để kiểm tra kích thước, ánh sáng và tách lớp. Chạy độc lập với ứng dụng và trình biên dịch SVG.

![Cảnh hiệu chuẩn từ ba lớp](../../assets/reference/study-v1.webp)

## Dựng lại

Chạy tại thư mục gốc repo. Dùng Python 3.11 và bản Blender Python 4.4.0 giống Buddy V7. Các gói chỉ phục vụ sản xuất ảnh, không đưa vào web hoặc mobile. Chạy trong tiến trình riêng vì công cụ đặt lại cảnh Blender.

```sh
uv venv --python 3.11 .venv
uv pip sync --python .venv/bin/python tools/scene3d/requirements.lock
.venv/bin/python -m unittest discover -s tools/scene3d
.venv/bin/python tools/scene3d/reference.py build/measurements
.venv/bin/python tools/scene3d/render.py build/study --scale 2 --samples 32
.venv/bin/python tools/scene3d/verify.py build/study
```

Chọn thư mục đích mới mỗi lần chạy. Để xem nhanh, dùng `--scale 1 --samples 4`. Cờ `--shot` nhận bản sao JSON của cảnh chuẩn với bố cục khác, giữ cùng phòng và một Buddy. Đường dẫn đích quyết định thư mục cho mỗi biến thể. Tên tệp trong mỗi thư mục cố định. Lệnh verify kiểm tra riêng cảnh chuẩn.

## Dữ liệu dùng chung

- [Buddy7.blend](../../assets/source/characters/buddy-v7/out/Buddy7.blend) chứa rig, biểu cảm, trang phục và các collection có tiền tố `V6.`. [V6.json](../../assets/source/characters/buddy-v7/out/V6.json) là danh mục gốc đi cùng bản V7. Đọc trực tiếp 49 mục và đối chiếu tên collection. Không chạy add-on, ghi đè nguồn hoặc dựng lại HTML.
- [studio.json](../../assets/source/studio-v1/studio.json) khóa SHA-256 của hai nguồn, camera, vật liệu, đèn và cấu hình rig. Khi đổi Buddy, kiểm tra lại tên nhóm, xương, action, kích thước và ảnh trước khi cập nhật hash. Phiên bản có thay đổi tỉ lệ cần lưu riêng để dựng lại cảnh cũ.
- [props.json](../../assets/source/studio-v1/props.json) khai báo hệ số đồng đều cho 22 mẫu đã dùng. Mỗi mã trỏ đến một collection. Các lần đặt dùng chung dữ liệu hình học. Buddy giữ hệ số gốc 1. Các ô trống trong `props.csv` là vật dụng chưa hiệu chuẩn cho Easy Viet.
- [study.json](../../assets/source/studio-v1/study.json) khai báo từng lần đặt với mã duy nhất, mã vật dụng, vị trí theo mét, góc quay quanh Z theo bội số 90° và một lớp. Mặc định là lớp tĩnh. Khi thêm vật mới, khai báo quy tắc trong props trước rồi đặt vào cảnh. Không nhân bản lưới hay đổi tỉ lệ từng trục.

### Hệ tọa độ và kích thước

Một đơn vị Blender bằng 1 m. Trục +X sang phải, +Z lên trên. Lưới phòng Buddy tăng hàng theo −Y, bước 0,30 m. Tọa độ liên tục của góc ô (c,r) trong Home là (−3,6 + 0,3c, 3,6 − 0,3r). Dùng ma trận gốc của phòng khi cần khôi phục bố trí Buddy. Vị trí trong ảnh mẫu độc lập với lưới.

Giữ gốc XY của collection. Với đồ đặt sàn, thảm hoặc mặt bàn, Z của `at` là cao độ đáy sau khi bù cận dưới hộp bao. Đồ gắn tường dùng pivot lắp đặt gốc. Điểm neo đo theo mét cục bộ trước khi thu phóng. Kiểm tra va chạm tại nơi sử dụng vì hộp bao có thể gồm cả lưng ghế, chân xiên và tay vịn.

| Vật | Chuẩn áp dụng cho mẫu |
|---|---|
| Ghế | Mặt ngồi cao 44,87 cm. Bề ngang tổng 66,86 cm theo dáng ghế Buddy. Điểm seat và approach dùng để căn tư thế. |
| Bàn học | Mặt trên cao 74,25 cm. Điểm surface dùng để đối chiếu cao độ. |
| Cốc | Cao 9,96 cm. Điểm grip ở thành cốc. |
| Bàn trà | Mặt trên cao 44,44 cm. Cốc và sách cùng lớp với bàn. |

`sit`, `hold` và `place` là gợi ý căn chỉnh cho người dựng. Mỗi nhân vật cần kiểm tra lại tiếp xúc tay, hông và chân theo rig. Mẫu chưa giải tư thế ngồi hoặc cầm tự động.

### Nhân vật

[people.json](../../assets/source/studio-v1/people.json) lưu mốc ảnh chính diện và góc ba phần tư của 11 mẫu người ở 6 mốc tuổi. Tên, tuổi và chiều cao là giá trị đề xuất cho sản xuất. Các điểm ảnh được ước lượng từ 12 hình tham chiếu theo thứ tự gửi, chỉ dùng để đối chiếu tạo hình. Hai ảnh đầu là Vy, các ảnh còn lại mỗi ảnh chứa hai góc nhìn. Gốc ảnh trên trái, Y tăng xuống dưới. Trường hips đánh dấu mức đáy quần của dáng chữ T.

Dùng `people.csv` đối chiếu số đầu trên chiều cao, khoảng cách hai mắt, bề ngang mặt, vai và độ cao đầu gối. Mỗi chiều dài chính diện được nhân với chiều cao mẫu chia cho khoảng cách từ đỉnh tóc tới đế chân. Góc ba phần tư so khoảng cách mắt với chiều cao đầu của chính góc đó. Đây là mốc tạo hình có tính cách điệu. Xem [bộ rig giai đoạn 5](CAST.md) để so với các tỉ lệ sau khi cách điệu.

Giữ một rig riêng cho linh vật, không áp tỉ lệ đầu của Buddy cho người. Tư thế mẫu dùng action Chờ ở khung 28, một bộ trang phục, bảy điểm xương và một ràng buộc ngẩng đầu 20° trên bản nhập. Khi duyệt, kiểm tra mắt, môi, kính, mũ và đế giày ở cả cận cảnh và kích thước bài học.

### Phong cách và camera

Dùng khối bo cạnh, màu nền vật liệu đồng nhất, bề mặt mờ. Mượn roughness 0,58, specular IOR level 0,32 và AgX của Buddy. Gỗ sáng, tường xanh lá nhạt, nền trung tính, vật dụng giữ chất liệu gốc. Ba đèn diện tích tạo sáng chính ấm, sáng bù lạnh và sáng viền. Camera trực giao lấy hướng từ Buddy, phương vị 45°, góc nhìn xuống khoảng 31,83°. Khung logic rộng 9,2 m. Tất cả lớp dùng một camera và một khung thời gian.

## Đầu ra và giới hạn

| Tệp | Mục đích |
|---|---|
| study.blend | Bản dựng đầy đủ có rig và collection để mở độc lập trong Blender 4.4. |
| static, active, front dạng PNG và WebP | Phòng kín nền, Buddy, bàn trà với sách và cốc. Render riêng phần khuất. Vật động dùng bóng tiếp xúc mô phỏng khi tách lớp, nên ánh sáng khi ghép có thể khác render nguyên cảnh. |
| atlas.png | RGBA 9:16, ba dải bằng nhau theo thứ tự trên. Không kèm chữ hoặc ảnh ghép trong atlas. |
| study.png | Ghép ba PNG rồi cắt phần dư để duyệt. |
| inspection.json | Thông số camera, nguồn, kích thước, mã kiểm tra ảnh, điểm neo 3D và tọa độ logic để đối chiếu. |

Ở 1× mỗi dải 864 × 512 chứa khung 800 × 450 tại (32,31). Ở 2× nhân đôi các kích thước và độ lệch. Khi cắt atlas, lấy nguyên từng dải và chồng tại (0,0) trước khi cắt khung logic. Vùng dư dành cho dịch chuyển nhỏ. Hai lớp trong suốt phải có lề tối thiểu 8% mỗi cạnh dải. Không dùng vùng dư để mở rộng mục tiêu chạm.

Ảnh mẫu trong tài liệu là bản WebP thu nhỏ để duyệt. Các ảnh đầu ra và dữ liệu kiểm tra chỉ phục vụ dựng hình. SceneManager tiếp tục quản lý phép chiếu tương tác theo tài liệu 17. Điểm neo chưa phải vùng bấm. Chưa có thay đổi cơ sở dữ liệu, tích hợp ứng dụng, kiểm chuẩn trên điện thoại hay cam kết tốc độ khung hình. Kiểm tra lại kết quả khi đổi hệ điều hành hoặc phần cứng render.
