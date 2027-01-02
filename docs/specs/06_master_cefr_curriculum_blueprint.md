# Master CEFR Curriculum Blueprint (Pre-A1 $\rightarrow$ C2) — Easy Viet

Tài liệu quy hoạch tổng thể toàn bộ giáo trình Tiếng Việt cho người nước ngoài theo chuẩn **Khung năng lực tiếng Việt 6 bậc (Thông tư 17/2015/TT-BGDĐT)** tương thích **CEFR (A1–C2)**, bổ sung Module Nhập môn Ngữ âm (Pre-A1), Đời sống hiện đại và các bài kiểm tra chuyển bậc (Milestone Boss Nodes).

## 1. Phân kỳ phát hành (đã đồng bộ 2027-01-02)

Nguồn duy nhất của graph và chỉ tiêu từ vựng là CSV 07; matrix 04 giữ chỉ tiêu phiên/slide. 11 arc gồm 9 tuyến chủ đề, nhập môn và tổng kiểm tra. 50 node ban đầu được giữ nguyên ID, parent, layer, tier và phase. ADR-027 thêm `node_sg_l2_street_directions` vào v1.1, nâng tổng số lên 51. Các số là mục tiêu sản xuất, không phải số nội dung đã hoàn thành.

| Release | Node mới | Tổng node | Phiên mới | Mục từ mới | Mục từ tích lũy | Slide dự kiến mới |
|---|---:|---:|---:|---:|---:|---:|
| v1.0 | 19 | 19 | 170 | 1.360 | 1.360 | 1.020 |
| v1.1 | 17 | 36 | 163 | 1.297 | 2.657 | 978 |
| v2.0 | 15 | 51 | 250 | 1.934 | 4.591 | 1.500 |
| Tổng | 51 | 51 | 583 | 4.591 | 4.591 | 3.498 |

| Cấp | Phiên | Mục từ mới | Mục từ tích lũy |
|---|---:|---:|---:|
| Pre-A1 | 6 | 35 | 35 |
| A1 | 60 | 500 | 535 |
| A2 | 87 | 706 | 1.241 |
| B1 | 100 | 800 | 2.041 |
| B2 | 110 | 850 | 2.891 |
| C1 | 110 | 875 | 3.766 |
| C2 | 110 | 825 | 4.591 |

Mục tiêu tổng: 180 chủ điểm ngữ pháp, 1.000 mẫu câu, 600 hội thoại, 6.000–9.000 câu hỏi/bài luyện. 3.498 slide nằm trong khoảng 3.000–4.000. Mục tiêu được duyệt không phải định mức CEFR; 4.591 chưa phải catalog item duy nhất đã kiểm định. Chi tiết 51 node trong 13b; v1.0 index 13. Không thêm node chỉ để khớp số đếm cũ. Roadmap ASR, giọng vùng miền, AI Tutor, Slide Studio vẫn là roadmap, không xác nhận triển khai.

## 2. Lộ trình Sư phạm từ Pre-A1 đến C2

### Nhập môn — Pre-A1 (Phonetics & Typing Bootcamp)
- **Mục tiêu:** Trang bị nền tảng đọc mặt chữ, phân biệt thanh điệu và gõ tiếng Việt trước khi bước vào bản đồ giao tiếp.
- **Nội dung bắt buộc:** 29 chữ cái tiếng Việt, cặp tối thiểu 6 thanh điệu (*ma–má–mà–mả–mã–mạ*), quy tắc chính tả (*c/k/q, g/gh, ng/ngh*), và kỹ năng gõ dấu **Telex** cơ bản.

### Bậc 1 — A1 (Sơ cấp Sinh tồn & Đời sống Cơ bản)
- **Mục tiêu giao tiếp:** Chào hỏi đúng vai vế, gọi đồ ăn/thức uống, đếm số, hỏi giờ/ngày tháng, giao tiếp gia đình và đặt xe/chuyển khoản QR.
- **Trọng tâm ngữ âm:** Củng cố sáu thanh điệu bằng mẫu giọng Bắc được ghi nhãn qua biểu đồ cao độ SVG.
- **Trọng tâm ngữ pháp:** Đại từ nhân xưng cơ bản (*cô–cháu, anh–em, bạn–tôi*), từ chỉ loại (*ly, tô, cái*), cấu trúc câu khẳng định/nghi vấn đơn (*"Cho cháu một ly..."*).
- **Checkpoint:** Vượt qua **Boss Node A1** (tổng hợp nghe – ghép câu – gõ Telex) đạt $\ge 80\%$ ; việc mở khóa tuân graph cha–con hiện có, không đồng nghĩa đạt CEFR A1.

### Bậc 2 — A2 (Sơ cấp Giao tiếp Hàng ngày)
- **Mục tiêu giao tiếp:** Hỏi đường, thanh toán tiền mặt (tiền Polymer), mua sắm, mô tả kích cỡ và màu sắc, đặt phòng/xe, đọc hiểu tin nhắn và biển báo ngắn.
- **Trọng tâm ngữ âm:** Nguyên âm đôi (*iê, uô, ươ*) và các phụ âm đầu khó cho người nước ngoài (*kh, nh, ng/ngh, tr, đ*).
- **Trọng tâm ngữ pháp:** Phó từ chỉ thời gian (*đã, đang, sẽ*), so sánh (*hơn, nhất*), câu hỏi nguyên nhân (*tại sao*) và mục đích (*để*).
- **Checkpoint:** Vượt qua **Boss Node A2** đạt $\ge 80\%$.

### Bậc 3 — B1 (Trung cấp Độc lập)
- **Mục tiêu giao tiếp:** Hiểu và mô tả quy trình (pha cà phê phin, làm đèn lồng), mặc cả ngoài chợ, đi khám bệnh, thuê nhà dài hạn.
- **Trọng tâm ngữ âm:** Ngắt nghỉ nhịp câu tự nhiên, luyện *Shadowing* hội thoại tốc độ trung bình.
- **Trọng tâm ngữ pháp:** Câu điều kiện (*nếu... thì*), câu bị động (*được/bị*), liên từ lập luận (*tuy nhiên, vì vậy, mặc dù*), chuỗi động từ chỉ thao tác.

### Bậc 4 — B2 (Trung cấp Vững vàng & Vùng miền)
- **Mục tiêu giao tiếp:** Trò chuyện với người dân địa phương tại vùng nguyên liệu/làng nghề, hiểu câu chuyện lịch sử và văn hóa.
- **Trọng tâm ngữ âm:** Làm quen **phương ngữ Bắc – Trung – Nam** (biến âm và từ vựng địa phương).
- **Trọng tâm ngữ pháp:** Từ láy tượng hình/tượng thanh (*thoang thoảng, lung linh*), thành ngữ giao tiếp phổ biến, diễn đạt quan điểm cá nhân mạch lạc.
- **Checkpoint:** Vượt qua **Boss Node B1–B2** đạt $\ge 80\%$ ; không mặc định là cổng toàn cấp nếu graph chưa khai báo.

### Bậc 5 — C1 (Cao cấp Chuyên môn & Công sở)
- **Mục tiêu giao tiếp:** Làm việc trong môi trường công sở Việt Nam, thuyết trình, đàm phán hợp đồng, đọc hiểu tin tức kinh tế – xã hội.
- **Trọng tâm ngữ pháp & Sắc thái:** Phân biệt văn phong trang trọng (văn bản, họp hành) vs thân mật; sử dụng chính xác **tiểu từ tình thái cuối câu** (*nhé, nhỉ, ạ, cơ mà, đấy*) để điều chỉnh thái độ lịch sự.

### Bậc 6 — C2 (Cao cấp Tinh thông & Văn hóa Sâu)
- **Mục tiêu giao tiếp:** Tham gia tranh biện xã hội, hiểu chiều sâu ca dao tục ngữ, văn học, châm biếm nhẹ nhàng và chơi chữ.
- **Trọng tâm ngữ pháp & Sắc thái:** Thành ngữ Hán–Việt, tục ngữ, phân biệt sắc thái tinh tế giữa các nhóm từ đồng nghĩa (*tiết kiệm / tằn tiện / chắt chiu*).

## 3. Quy tắc Quản trị Dữ liệu Khi Sản xuất
1. **Định danh bất biến:** `node_id` và `vocab_id` không bao giờ đổi tên sau khi đã phát hành để bảo toàn lịch sử `UserNodeProgress` và thẻ `ts-fsrs`.
2. **Chống trùng lặp từ vựng (`introduced_in_node_id`):** Mỗi từ vựng chỉ được gắn vào duy nhất 1 Node khai sinh. Các Node cấp cao hơn tái sử dụng lại từ cũ để đọc, nghe, nói, viết phù hợp mục tiêu nhưng không tạo thẻ FSRS mới.
3. **Phân luồng sản xuất Asset (`asset_strategy`):**
   - `open_source_recolor`: Tải SVG nguồn mở (CC0/MIT) và đổi màu theo `05_design_style_guide.md`.
   - `custom_pipeline`: Tạo ảnh PNG theo Style Guide $\rightarrow$ `baidu/Unlimited-SVG` $\rightarrow$ Opus 5/5.5 gắn `<g id="hotspot_...">`.
   - `opus_direct_svg`: Để Opus viết trực tiếp SVG sạch cho nhân vật có biểu cảm động hoặc biểu đồ ngữ pháp.