# Easy Viet World · Quy ước dựng gói tài sản

Mỗi họ trong `assets/source/world-v1/manifest.json` có một tệp nguồn JSON và một mô-đun Python. Chỉ sửa hai tệp của họ mình.

## Nguồn JSON

```json
"post_office": {"name":"Bưu điện","group":"Công trình","components":["wall","roof","sign"],"interactions":["enter","point"],"props":[],"words":["bưu điện"]}
```

- `props` chỉ chứa mã có trong `content/sources/13d_prop_briefs.json` và đúng nghĩa của mẫu. `words` là từ tiếng Việt gọi tên mẫu. Không bịa liên kết.
- `mount` mặc định là `floor`. Dùng `surface` cho vật đặt trên bàn, `wall` cho vật treo tường.

## Mô-đun Python

`MAKE = {"post_office": post_office}` với `def post_office(m, spec)`. `m` là `kit.Kit`: `box`, `cyl`, `rod`, `ball`, `lathe`, `ring`, `curve`, `mesh`, `taper`, `prism`, `hoop`, `wheel`, `label`, `sub`, `anchor`. Đọc `kit.py`, `shapes.py` và một mô-đun có sẵn như `house_rooms.py`, `sidewalk_goods.py` trước khi viết.

- Đơn vị mét, +Z lên trên, mặt trước nhìn về −Y. Gốc ở giữa chân mẫu, z = 0 là mặt đỡ. Mẫu treo tường có lưng ở y = 0.
- Kích thước thật. Nhân vật cao khoảng 1,6 m, tầng trệt 3,1 m, tầng trên 2,9 m. Mặt ngồi 0,25 đến 0,37 m, bàn ngồi 0,54 đến 0,62 m, quầy đứng khoảng 0,9 m.
- Vật cầm tay cần `m.anchor("grip", …)`. Ghế cần `m.anchor("seat", …)` ở giữa mặt ngồi, phía trước là −Y.
- Khối bo tròn dày dặn, màu lì, ít chi tiết vụn, nhìn rõ ở ảnh nhỏ. Dùng bảng màu trong `kit.py` và các mã màu đã có. Không để hai mặt trùng phẳng, lùi nhau ít nhất 2 mm.
- Mặt có chữ dùng `m.label(chữ, (x, y, z), cỡ, màu)`. Chữ dựng đứng, nhìn về −Y. Mẫu nằm phẳng thì đặt trong `with m.sub(pitch=…)`. Tiếng Việt phải đủ dấu và đúng chính tả.
- `"@HEX"` cho màu đổi được bằng `paint` khi đặt mẫu.
- Dựng tĩnh, tất định. Dùng `random.Random(số)` nếu cần ngẫu nhiên. Giữ mỗi mẫu dưới khoảng 25 nghìn mặt.

## Phong cách Việt Nam

Nhận ra Việt Nam kể cả khi bỏ chữ: nhà ống hẹp, mái ngói đỏ hay mái tôn, mái hiên di động, ban công hoa sắt, gạch bông, bồn nước inox, ghế nhựa thấp, xe máy dày. Không sao chép logo, tên thương hiệu, tiền thật hay mã QR quét được. Không dùng quốc kỳ, quốc huy sai tỉ lệ. Công trình tôn giáo và di tích giữ vẻ trang nghiêm.

## Kiểm tra

Chạy `library.py <họ> <thư mục nháp> --only <mã…> --tile 420 --columns 4` để xem `catalog.png`, sửa tới khi đẹp, rồi xuất bản cả họ vào `assets/reference/<họ>-v1`. Dọn bằng `ruff check` và `ruff format`.

## Cảnh bài học

Mỗi tệp `assets/source/world-v1/scenes/<scene_id>.json` dựng một bối cảnh trong giáo trình và một khung cho từng bài dùng nó:

```json
{"id":"scene_x","name":"Tên cảnh","base":{"size":[9,7],"at":[0,0],"color":"DCCBA8"},"backdrop":"A8C6C0","light":"indoor","lamps":[[0,-1,2.8,60]],
 "venues":{"pho":{"at":[0,1,0],"skip":[]}},
 "items":{"table":["indoor.desk",0,0,0,0]},
 "shots":[{"id":"node_x","camera":{"target":[0,0,1],"yaw":4,"pitch":10,"span":4.5,"size":[1440,1080]},"near":-2,"hide":[],
  "cast":[{"actor":"minh","pose":"talk","at":[-0.8,0,0],"yaw":60},{"actor":"vy","pose":"lap","seat":"chair_a"}]}]}
```

- Mã khung là mã bài. Người, chỗ đứng và vật trọng tâm theo `13c_scene_cast.json` và lời dặn trong `assets/source/studio-v1/backlot.json`. Người phụ ngoài bảng vai cần `"extra": true`.
- `light` là `day`, `indoor` hoặc `evening`. `yaw` 0 là nhìn về máy, dương là quay sang phải khung hình. Mỗi người có một trong `at`, `seat`, `on`. Tư thế nằm trong `posed.POSES`.
- `"prop": ["study.map", -1, 0]` đặt vật vào tay phải (−1) hoặc trái (1) và xoay theo độ.
- Ghế cho người ngồi cách mép bàn đủ 0,5 m để gối không chạm.
- `lesson_scene.py <thư mục> <scene_id> --inspect` phải báo `CAST … {}`. `ITEMS` chỉ được chứa các cặp cố ý chạm nhau.
