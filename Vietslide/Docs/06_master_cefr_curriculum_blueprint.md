# Master CEFR Curriculum Blueprint (Pre-A1 $\rightarrow$ C2) — VietSlide

Tài liệu quy hoạch tổng thể toàn bộ giáo trình Tiếng Việt cho người nước ngoài theo chuẩn **Khung năng lực tiếng Việt 6 bậc (Thông tư 17/2015/TT-BGDĐT)** tương thích **CEFR (A1–C2)**, bổ sung Module Nhập môn Ngữ âm (Pre-A1), Đời sống hiện đại và các bài kiểm tra chuyển bậc (Milestone Boss Nodes).

## 1. Cấu trúc Phân kỳ Phát hành (Release Phases)

Toàn bộ **50 Nodes** từ Pre-A1 đến C2 được định danh cố định ngay từ đầu trong `07_Master_Curriculum_Nodes_A1_to_C2.csv` và gắn cờ `release_phase` để triển khai theo từng giai đoạn mà không phá vỡ dữ liệu cũ:

| Giai đoạn | Số Tuyến (Arcs) | Số Nodes | Cấp độ CEFR phủ | Vốn từ tích lũy | Trọng tâm tính năng |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`v1.0` (MVP)** | 3 Tuyến + Nhập môn | **20 Nodes** | Pre-A1 $\rightarrow$ B2 (mẫu) | ~360 từ cốt lõi | Nhập môn 6 thanh điệu & Telex, Bản đồ VN, Slide-as-Code, Google Auth, Mastery Gate 75–80%, Boss A1, Creem Quota, `ts-fsrs`, Pre-generated TTS. |
| **`v1.1` (Mở rộng)** | +2 Tuyến (tổng 5) | +14 Nodes (tổng 33) | Củng cố A2–B2 + Boss A2/B2 | ~1.600 từ | Thêm tuyến Miền Tây, Hạ Long, Đời sống (Grab/QR/Gia đình), Micro ASR chấm thanh điệu, giọng Miền Nam. |
| **`v2.0` (Toàn diện)** | +3 Tuyến (tổng 8) | +17 Nodes (tổng 50) | Chuyên sâu C1–C2 | ~4.500+ từ | Tuyến Công sở, Văn hóa–Thành ngữ, Thời sự–Pháp lý, AI Roleplay Tutor (LLM + Streaming TTS). |

## 2. Lộ trình Sư phạm từ Pre-A1 đến C2

### Nhập môn — Pre-A1 (Phonetics & Typing Bootcamp)
- **Mục tiêu:** Trang bị nền tảng đọc mặt chữ, phân biệt thanh điệu và gõ tiếng Việt trước khi bước vào bản đồ giao tiếp.
- **Nội dung bắt buộc:** 29 chữ cái tiếng Việt, cặp tối thiểu 6 thanh điệu (*ma–má–mà–mả–mã–mạ*), quy tắc chính tả (*c/k/q, g/gh, ng/ngh*), và kỹ năng gõ dấu **Telex** cơ bản.

### Bậc 1 — A1 (Sơ cấp Sinh tồn & Đời sống Cơ bản)
- **Mục tiêu giao tiếp:** Chào hỏi đúng vai vế, gọi đồ ăn/thức uống, đếm số, hỏi giờ/ngày tháng, giao tiếp gia đình và đặt xe/chuyển khoản QR.
- **Trọng tâm ngữ âm:** Củng cố 6 thanh điệu chuẩn Bắc qua biểu đồ cao độ SVG.
- **Trọng tâm ngữ pháp:** Đại từ nhân xưng cơ bản (*cô–cháu, anh–em, bạn–tôi*), từ chỉ loại (*ly, tô, cái*), cấu trúc câu khẳng định/nghi vấn đơn (*"Cho cháu một ly..."*).
- **Checkpoint:** Vượt qua **Boss Node A1** (tổng hợp nghe – ghép câu – gõ Telex) đạt $\ge 80\%$ để mở khóa hoàn toàn cấp độ A2.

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
- **Checkpoint:** Vượt qua **Boss Node B1–B2** đạt $\ge 80\%$ trước khi lên nhóm Cao cấp.

### Bậc 5 — C1 (Cao cấp Chuyên môn & Công sở)
- **Mục tiêu giao tiếp:** Làm việc trong môi trường công sở Việt Nam, thuyết trình, đàm phán hợp đồng, đọc hiểu tin tức kinh tế – xã hội.
- **Trọng tâm ngữ pháp & Sắc thái:** Phân biệt văn phong trang trọng (văn bản, họp hành) vs thân mật; sử dụng chính xác **tiểu từ tình thái cuối câu** (*nhé, nhỉ, ạ, cơ mà, đấy*) để điều chỉnh thái độ lịch sự.

### Bậc 6 — C2 (Cao cấp Tinh thông & Văn hóa Sâu)
- **Mục tiêu giao tiếp:** Tham gia tranh biện xã hội, hiểu chiều sâu ca dao tục ngữ, văn học, châm biếm nhẹ nhàng và chơi chữ.
- **Trọng tâm ngữ pháp & Sắc thái:** Thành ngữ Hán–Việt, tục ngữ, phân biệt sắc thái tinh tế giữa các nhóm từ đồng nghĩa (*tiết kiệm / tằn tiện / chắt chiu*).

## 3. Quy tắc Quản trị Dữ liệu Khi Sản xuất
1. **Định danh bất biến:** `node_id` và `vocab_id` không bao giờ đổi tên sau khi đã phát hành để bảo toàn lịch sử `UserNodeProgress` và thẻ `ts-fsrs`.
2. **Chống trùng lặp từ vựng (`introduced_in_node_id`):** Mỗi từ vựng chỉ được gắn vào duy nhất 1 Node khai sinh. Các Node cấp cao hơn tái sử dụng lại từ cũ ở dạng đọc hiểu nhưng không tạo thẻ FSRS mới.
3. **Phân luồng sản xuất Asset (`asset_strategy`):**
   - `open_source_recolor`: Tải SVG nguồn mở (CC0/MIT) và đổi màu theo `05_Design_Style_Guide.md`.
   - `custom_pipeline`: Tạo ảnh PNG theo Style Guide $\rightarrow$ `baidu/Unlimited-SVG` $\rightarrow$ Opus 5/5.5 gắn `<g id="hotspot_...">`.
   - `opus_direct_svg`: Để Opus viết trực tiếp SVG sạch cho nhân vật có biểu cảm động hoặc biểu đồ ngữ pháp.