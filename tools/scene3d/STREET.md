# Giai đoạn 17 · Góc phố Sài Gòn

Mở `index.html` để so sánh toàn cảnh và góc trước quán. Mục Thư viện có 35 mẫu, tìm được theo tên tiếng Việt hoặc mã collection. Ảnh thu nhỏ được căn riêng. Kích thước bao tính theo mm. Tên đường và số nhà là ví dụ hư cấu.

## Mở bản dựng

- Giải nén, giữ `street-library.blend` cạnh `saigon.blend`. Mở `saigon.blend` trong Blender 4.4.0. Trong Asset Browser của `street-library.blend`, chọn Current File để xem các collection có tiền tố `EV.Street.`. Liên kết collection theo tên khi dựng nơi khác. Các instance tên Preview trong cảnh thư viện đã thu phóng để duyệt hình.
- Đơn vị gốc là mét, Z hướng lên. Mặt đường tại Z = 0, mặt hè Z = 0,15. Đường chính từ X = −10 đến 10 và Y = −6 đến 0. Hẻm nối từ X = 3 đến 8, chạy tới Y = 7. Hè trước quán rộng 3 m, hè đối diện rộng 2 m.
- Camera `saigon` dùng khung 1600 × 1152. Camera `cafe` dùng 1440 × 960. Khi đổi camera thủ công trong Blender, chỉnh tỷ lệ khung tương ứng. Ảnh xuất tại khung 1. Các cử động thử có sẵn trên rig chưa được biên đạo thành hội thoại.
- Ba phông ở `Temporary facades` chỉ phục vụ kiểm tra tỉ lệ và đường nhìn. Có thể ẩn từng phông hoặc cả nhóm. Gắn mặt tiền thật ở `Front.shop`, `Front.cafe`, `Front.bakery`, lần lượt rộng 4, 4 và 3 m, sâu 4 m, hướng ra −Y. Giữ nền, vỉa hè, mốc gắn và hai rig khi thay phông. Chữ trên phông là lưới riêng, chưa gắn với đáp án bài học.

## Dùng tiếp

1. Xem `assets/source/world-v1/saigon.json` để đổi danh sách diễn viên, vật đặt trên hè và camera. Mỗi dòng walk gồm mã, X, Y, tùy chọn góc quay quanh Z bằng độ. Nhịp dây 10 m chạy dọc +X giữa hai cột. Vật trên hè dùng tâm chân. Ô lát dùng góc dưới trái trước khi quay. Vạch và nắp dùng tâm.
2. Tìm một mẫu từ gốc kho mã bằng `python -B tools/curriculum/scene_plan.py --brief EV.Street.bed`. Tên và khung bao theo mét có trong `inventory.json`. `placements.json` lưu cấu hình và các lần đặt phần đường, vỉa hè, hạ tầng. Bậc thềm và biển số gắn trong phông.
3. Giai đoạn 18 dùng sáu mốc `Tree.*` trong nhóm `Sockets`, tại mặt đất trồng trong bồn. Mốc được sinh theo thứ tự dòng walk. Kiểm tra tán với dây điện, đèn, mái hiên, vùng nhìn của hai camera. Điều chỉnh hoặc thay bồn nếu gốc cây lớn. Cây trồng tạm và hoa ban công chỉ đánh dấu khối.
4. Khi đặt bàn ghế thấp và xe đẩy ở giai đoạn 19, chừa đường đi và dốc qua đường. Dùng cao độ cục bộ so với mặt hè để thử lại tiếp xúc bàn tay, chân và mặt ghế. Hiện chỉ kiểm tra mốc, chưa mô phỏng va chạm tổng quát.
5. Mẫu đường phố này phục vụ dựng ngoại tuyến. Hai ảnh là bản duyệt tĩnh. Cần dàn cảnh theo phiên và xuất lớp riêng khi sản xuất bài học.

## Dựng lại

Dùng môi trường `tools/scene3d/requirements.lock` và phông DejaVu Sans Bold trên Linux tại `/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf`. Chữ đã chuyển thành lưới trong bản Blender. Từ gốc kho mã, chọn thư mục xuất mới.

```sh
.venv/bin/python -B tools/scene3d/street.py build/sg-draft --draft
.venv/bin/python -B tools/scene3d/street.py build/sg
.venv/bin/python -B tools/scene3d/street_review.py build/sg
.venv/bin/python -B -m unittest discover -s tools/scene3d -p 'test_street.py'
python -B -m unittest discover -s tools/curriculum -p 'test_*.py'
```

Thêm `--config <file.json>` để dùng bản sao cấu hình. Chế độ nháp bỏ qua bảng mẫu. Kiểm thử đối chiếu dữ liệu mặc định và các tệp ở `assets/reference/street-v1/`. Khi thay nguồn, duyệt ảnh và cập nhật trọn bộ tệp tham khảo trước khi chạy kiểm thử.

| Tác vụ | Tệp trong tools/scene3d |
|---|---|
| Mẫu đường, biển, đèn, bồn | street_parts.py |
| Chia ô, ghép góc, diễn viên và điểm gắn | street.py |
| Phông tháo lắp | street_flats.py |
| Bảng ảnh Blender | street_catalog.py |
| Trình xem ngoại tuyến | street_review.py và street_review.html |
