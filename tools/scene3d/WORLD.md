# Giai đoạn 19 đến 22 · Easy Viet World

Mở `assets/reference/world-v1/index.html` để xem toàn cảnh, 10 góc quay và tra cứu thư viện. Giữ các thư mục trong `assets/reference` cạnh nhau.

| Giai đoạn | Nguồn trong `assets/source/world-v1` | Bản tham khảo |
|---|---|---|
| 19 · Vỉa hè | `furniture/`, `vehicles/carts.json`, `props/` | `sidewalk-v1`, 60 mẫu |
| 20 · Nhà phố | `architecture/` | `house-v1`, 62 mẫu và 7 cửa hàng |
| 21 · Phương tiện | `vehicles/motor.json` | `vehicle-v1`, 13 mẫu |
| 22 · Phim trường | `sets/saigon.json` | `saigon-set`, toàn cảnh và 10 góc quay |

## Tra một mẫu

```sh
python -B tools/scene3d/world.py --asset sidewalk.cart_banh_mi
python -B tools/curriculum/scene_plan.py --brief EV.House.sign_cafe
```

`vocabularyIds` chỉ chứa từ trùng khớp với danh mục. `lessonIds` gồm bài giới thiệu các từ đó và bài dùng đạo cụ tương ứng. `pendingWords` là từ chưa có trong danh mục, cần duyệt giáo trình trước khi dạy.

## Sửa phim trường

- `items` đặt từng vật theo `[mã, x, y, z, góc, màu]`, đơn vị mét và độ. Mặt trước của mẫu nhìn về −Y. Vỉa hè cao 0,15 m.
- `venues` đặt cả cửa hàng. Mỗi cửa hàng có ba lớp `shell`, `inside`, `front` để ẩn riêng khi quay trong nhà.
- Trong `shots`, mỗi người có đúng một chỗ: `at` khi đứng, `seat` khi ngồi, `on` khi lái xe. `hide` ẩn vật chắn máy. `near` ẩn mọi vật nằm trước mốc Y đó.
- `lessons` là bài đang dùng bối cảnh. `practice` là bài ở địa phương khác, chờ duyệt trước khi dùng góc này.

Kiểm tra va chạm trước khi kết xuất:

```sh
.venv/bin/python -B tools/scene3d/film_set.py build/check --inspect --only overview chao_hoi
```

## Dựng lại

```sh
.venv/bin/python -B tools/scene3d/sidewalk.py assets/reference/sidewalk-v1
.venv/bin/python -B tools/scene3d/vehicle.py assets/reference/vehicle-v1
.venv/bin/python -B tools/scene3d/house.py assets/reference/house-v1
.venv/bin/python -B tools/scene3d/film_set.py assets/reference/saigon-set
python -B tools/scene3d/world.py --sync
python -B tools/scene3d/world_review.py
```

## Giới hạn hiện tại

- Nhân vật là ảnh tĩnh. Chân chưa chạm bàn đạp xe đạp, xe đạp điện và gác chân xe số, còn cách 0,13 đến 0,24 m.
- Trẻ em ngồi ghế người lớn để chân cách đất 0,10 đến 0,21 m.
- Chuyển động, tách lớp hậu cảnh và các địa phương khác thuộc giai đoạn 23 đến 25.
