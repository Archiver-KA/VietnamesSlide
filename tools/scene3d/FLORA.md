# Giai đoạn 18 · Cây Việt Nam

Mở `index.html` ngoại tuyến, chọn Toàn cảnh hoặc Trước quán rồi bấm nút so sánh trước và sau khi trồng. Chọn Thư viện để tìm theo tên, mã, đặc điểm hay bối cảnh. Ví dụ, gõ `hoa giay`, chọn Đã trồng để xem biến thể hồng sen. Mỗi thẻ tự căn ảnh theo khung. So sánh kích thước bằng chiều cao ghi trên thẻ.

## Dùng lại trong Blender 4.4.0

Giữ ba tệp Blender cạnh nhau khi chuyển máy. Mở `saigon-green.blend` để xem phố và ẩn nhóm Flora nếu cần kiểm tra phông. Hai thư viện liên kết qua đường dẫn tương đối. Bản sao `street-library.blend` cùng nội dung với giai đoạn 17.

Mở `flora-library.blend`, chọn Asset Browser → Current File để duyệt các collection `EV.Flora.*`. Khi dựng cảnh khác, liên kết collection gốc theo tên và giữ tỉ lệ 1. Các instance `Preview.*` đã thu phóng để làm bảng ảnh. Đặt gốc collection ở tâm mặt đất trồng, trục Z hướng lên, đơn vị mét. Có thể đặt trầu bà vào chậu trên bàn hoặc dùng mai, đào cho cảnh Tết.

| Mốc | Mẫu trồng | Chiều cao từ mặt đất | Vị trí |
|---|---|---|---|
| Tree.4 | me_1 | 3,30 m | Trước cửa hàng |
| Tree.5 | giay_1 | 1,58 m | Bên phải quán cà phê |
| Tree.11 | tre_1 | 2,78 m | Trong hẻm |
| Tree.15 | phuong_1 | 3,85 m | Bên kia hẻm |
| Tree.20 | bang_1 | 3,35 m | Hè đối diện |
| Tree.24 | dua_2 | 6,48 m | Cạnh trạm xe buýt |

Hai góc máy giữ vị trí, hướng và khung hình giai đoạn 17. Chọn đúng độ phân giải khi đổi máy thủ công. Dùng 1600 × 1152 cho `saigon`, 1440 × 960 cho `cafe`. Mặt cắt gần của `cafe` đặt ở 37,6 m tính từ máy để tán bàng bên kia đường nằm ngoài ảnh. Nếu di chuyển máy, kiểm tra lại mặt cắt để giữ trọn nhân vật và đạo cụ.

## Sửa nguồn

- Chạy `python -B tools/curriculum/scene_plan.py --brief EV.Flora.me_1` để đọc riêng một mẫu. Dùng trường `bounds` theo mét khi kiểm tra khoảng trống. `inventory.json` và `plants.json` là kết quả xuất.
- Trong `assets/source/world-v1/flora.json`, mỗi loại có ba dòng theo thứ tự cố định. Mỗi dòng gồm tên biến thể, chiều cao theo mét, hệ số độ rộng và mật độ. Giữ nguyên thứ tự để giữ mã. `cue` mô tả dấu hiệu nhận biết chung của loài. Hoa và quả chỉ xuất hiện ở một số biến thể. Kích thước và màu sắc được chọn cho phim trường mô hình.
- `flora_species.py` quy định dáng cây và màu vật liệu. `flora_mesh.py` gom hình học theo bộ phận và hiệu chỉnh chiều cao. Mã loại và chỉ số biến thể quyết định hạt giống ngẫu nhiên.
- Trong `assets/source/world-v1/saigon-plants.json`, gán cho từng mốc một mã mẫu và góc quay quanh Z theo độ. Vị trí do `Sockets` của phố cung cấp. Khi đổi thứ tự các vật trên hè ở giai đoạn 17, đối chiếu lại mốc trước khi trồng.

## Dựng và kiểm tra

Từ gốc kho mã, dùng môi trường khóa tại `tools/scene3d/requirements.lock` và thư mục xuất mới. Bước trồng đọc bản phố đã duyệt ở `assets/reference/street-v1`. Có thể thêm `--plan <file.json> --draft` vào lệnh trồng để thử bố trí riêng.

```sh
.venv/bin/python -B tools/scene3d/flora.py build/green
.venv/bin/python -B tools/scene3d/flora_street.py build/green
.venv/bin/python -B tools/scene3d/street_review.py build/green --flora
```

Duyệt ảnh và cập nhật đồng bộ `assets/reference/flora-v1` trước khi chạy các kiểm thử bản tham khảo.

```sh
.venv/bin/python -B -m unittest discover -s tools/scene3d -p 'test_flora.py'
.venv/bin/python -B -m unittest discover -s tools/scene3d -p 'test_street.py'
python -B -m unittest discover -s tools/curriculum -p 'test_*.py'
```

Kiểm thử khung 1 đối chiếu hình học cây với cột, dây, đèn, biển, phông và hai nhân vật. Các tia nhìn lấy mẫu ở mặt Vy, Minh và biển quán, thêm biển hẻm và xe buýt ở toàn cảnh. Khi thay phông hoặc đổi diễn viên, cập nhật điểm kiểm tra và duyệt lại ảnh.

Giai đoạn 19 có thể đặt bàn ghế vỉa hè và xe bánh mì trên mặt hè cao 0,15 m. Chừa lối đi giữa bồn và cửa quán, giữ dốc qua đường thông thoáng. Kiểm tra tầm với, bàn chân và mặt ghế theo từng nhân vật. Hai ảnh hiện tại dùng để duyệt cảnh tĩnh. Việc biên đạo hội thoại và xuất lớp cho ứng dụng là bước riêng.
