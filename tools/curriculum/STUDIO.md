# Easy Viet Studio · Bàn giao phim trường 3D

Mở `index.html` trong gói xuất để kiểm tra ngoại tuyến. Chọn nhân vật, xem dáng đứng hoặc ngồi, bấm **Xem bài học** để lọc đúng các phiên có mặt. Trong bài, chọn tên phim trường để thấy lịch dựng. Bấm tên đạo cụ để tra mẫu và quay lại các bài dùng chung. Ảnh đứng được căn riêng từng người. Dùng số đo khi so sánh chiều cao.

## Bắt đầu một tác vụ

Chạy từ gốc kho mã. Chỉ lấy một phiếu cần thiết. Có thể thay đối số bằng mã người, phim trường, bối cảnh, linh kiện Blender, đạo cụ hay bài/phiên. Nếu chỉ đưa mã bài, lệnh chọn phiên đầu.

```sh
python tools/curriculum/scene_plan.py --brief node_sg_l1_cafe_intro/P002
python tools/curriculum/scene_plan.py --brief scene_sg_sidewalk_cafe
python tools/curriculum/scene_plan.py --brief prop_chair
python tools/curriculum/scene_plan.py --brief chair
python tools/curriculum/scene_plan.py --brief vy
python tools/curriculum/scene_plan.py --brief cafe
python tools/curriculum/scene_plan.py --brief EV.Street.bed
python tools/curriculum/scene_plan.py --brief EV.Flora.me_1
python tools/curriculum/scene_plan.py --brief EV.Sidewalk.cart_banh_mi
```

Phiếu phiên cho biết diễn viên, vai, xưng hô, chiều cao tính bằng cm và vật trọng tâm. Danh sách giữ, cất, thêm so sánh **toàn bài** với bài trước trong lịch dựng. Cần lời thoại thì lọc `dialogue.csv` theo mã bài và phiên. Tránh đưa HTML nhúng ảnh, các tệp Blender hoặc toàn bộ giáo án vào ngữ cảnh.

| Việc | Nguồn cần sửa | Nơi kiểm tra |
|---|---|---|
| Đổi vai, cách xưng hô, trọng tâm | `content/sources/13c_scene_cast.json` | `SCENES.md`, `sessions.csv` |
| Đổi vật dạy học, yêu cầu điểm đặt | `content/sources/13d_prop_briefs.json` | `props.csv`, trường reference và motionStudy |
| Chọn phim trường, thứ tự cảnh và bộ khung | `assets/source/studio-v1/backlot.json` | `studio_plan/backlot.py`, `changes.csv` |
| Thay chiều cao, trang phục hoặc bàn ghế | `people.json`, `seated.json` trong `assets/source/studio-v1/` | `tools/scene3d/SEATED.md`, đo lại tiếp xúc |
| Dựng mẫu, bố trí và chiếu sáng | `tools/scene3d/room_parts.py`, `rooms.json`, `room-batch.json` | `tools/scene3d/ROOMS.md`, `BATCH.md` |
| Đổi giao diện | `packages/ui/src/theme.css` thuộc app. Điều khiển dùng chung ở `tools/studio/controls.css` | `tools/curriculum/studio_plan/` chứa shell, CSS, shared.js và từng mục cast, sets, lessons, props |
| Đổi cách đóng gói hoặc xuất lô thử | `studio_plan/review.py`, `studio_plan/starter.py` | `tools/curriculum/test_studio.py` |

## Phim trường dùng lại

10 phim trường là kế hoạch cho 48 bối cảnh của 51 bài. Ba phòng mẫu Blender đã có bản ngày và đêm gồm quán trà `lotus`, hiệu sách `pages`, gác nhỏ `attic`. Hình phòng trong Studio minh họa cách bố trí. Mỗi phim trường cần duyệt lại kiến trúc, phông, nhân vật và đạo cụ riêng.

- `studio.json` nối mã phim trường với phòng tham khảo, bộ khung, lịch dựng, linh kiện và chỉ mục ngược theo đạo cụ. `kit` liệt kê mẫu nên thử từ 24 collection có sẵn. Phần tử trong kit có thể phải đổi chất liệu hoặc kiểm tra kích thước.
- `changes.csv` nhóm bài theo phim trường, theo thứ tự bối cảnh trong `backlot.json` rồi theo thứ tự giáo án trong cùng bối cảnh. Khi đổi phim trường, danh sách đạo cụ đầu kỳ rỗng. Lịch này độc lập với thứ tự học.
- Mã như `prop_chair` là nhu cầu của bài. `chair` là linh kiện hình học. Đọc trường reference trước khi liên kết hai mã. Một vật đã có trong bộ khung chỉ cần gán vai phù hợp. Cất khỏi danh sách dạy học có thể chỉ cần tắt tương tác hoặc đổi góc. Giữ nguyên nguồn thư viện.
- Bộ đạo cụ có 90 mục. 10 mục có mẫu đối chiếu, 80 mục cần tra kho. Ưu tiên bản đồ có mặt trong 13 bài, sổ ghi chép và ảnh đối chiếu có mặt trong 12 bài. Cho phép thay nội dung bề mặt, tách chữ, giá và dữ liệu từng bài khỏi lưới.

## Lô đầu tiên

1. Chọn `cafe`. Dựng thử quán Sài Gòn và bài ôn A1 trên cùng bối cảnh. Khi chuyển sang gọi cà phê, giữ bàn, ghế và thực đơn, cất thẻ thanh, thêm cà phê sữa đá và đá viên. Đánh dấu chân bàn, lối phục vụ và điểm tựa tay. Giữ một bản gốc cho phần dùng lại.
2. Dùng môi trường Blender Python trong `tools/scene3d/requirements.lock`. Chọn đường dẫn mới cho cấu hình và thư mục kết quả. Lệnh sau tạo ba lượt thử độc lập với Minh, Hạnh và Vy tại cùng mốc ngày của `lotus` để kiểm tra tỉ lệ.

```sh
mkdir -p build
python tools/curriculum/scene_plan.py --brief node_sg_l1_cafe_intro/P002 --starter build/p002.json
.venv/bin/python tools/scene3d/room_batch.py build/p002 --config build/p002.json --draft
.venv/bin/python tools/scene3d/room_batch.py build/p002 --config build/p002.json
```

3. Cấu hình khởi điểm giữ nguyên phòng mẫu. Dùng bản sao để thiết kế phông phố và thay đồ. Trong mỗi set, bỏ mã ở `remove`, thêm ở `add` theo thứ tự vật đỡ trước, vật đặt sau. Đặt `on` theo mã vật đỡ, `at` bằng mét và `yaw` bằng độ. Thêm `night` vào `lights` của lượt cần so sánh ánh sáng. Chạy lại trong thư mục khác.
4. Giữ `library.blend` cạnh tệp cảnh. Liên kết collection, chỉnh vật liệu từng bản sao. Khi thêm mẫu mới, đo khung bao, điểm gốc, mặt đỡ và vị trí cầm trước khi đưa vào kho. Chạy lại kiểm tra của các phòng đang sử dụng mẫu. Với ghế, lấy cao độ mặt ngồi thay vì chiều cao cả lưng ghế.
5. Kiểm tra tay, khuỷu, đế giày, mặt ghế và vùng nhìn ở từng khung có tiếp xúc. Với cảnh nhiều người xem `tools/scene3d/VISIT.md`. Lô thử một người chưa giải quyết tương tác nhóm, tự đặt vật theo giáo án hay kiểm soát toàn bộ va chạm.
6. Khóa camera trực giao cho ba lớp `static`, `active`, `front`. Giữ vùng khuất cho thị sai. Đối chiếu ảnh ghép, atlas RGBA 1728 × 3072 và ba WebP cùng gốc 1728 × 1024. Lưu cấu hình và `shot.json` cùng bản dựng. Kiểm tra dung lượng trên thiết bị trước khi phát hành.

## Tạo lại và kiểm tra

```sh
python -B -m unittest discover -s tools/curriculum -p 'test_*.py'
python -B tools/curriculum/scene_plan.py --out build/studio-review
pnpm check:content
.venv/bin/python -m unittest discover -s tools/scene3d -p 'test_room*.py'
```

Khi thay ảnh đứng, dựng lại theo `tools/scene3d/CAST.md` rồi chạy `.venv/bin/python tools/scene3d/standing.py build/cast assets/reference/cast-v1/standing`. Khi thay chủ đề hoặc ảnh ngồi, tạo lại bảng đo bằng `.venv/bin/python tools/scene3d/seated_review.py assets/reference/seated-v1`. Xuất lại Studio vào thư mục mới. Kiểm tra lọc tuổi, phóng to, chuyển ngày đêm và đi từ nhân vật qua bài đến đạo cụ trên điện thoại và máy tính.

Bản xuất phục vụ biên tập ngoại tuyến. Giữ tách biệt với JSON bài đã duyệt, từ vựng, giọng đọc và ứng dụng học viên. Theo quy trình 29 trước khi thay bài đã duyệt.
