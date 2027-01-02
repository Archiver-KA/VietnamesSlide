# Easy Viet — Giáo án 51 bài và phân vai 3D

**Bản dựng 3D đang biên tập.** Giữ mục tiêu, vốn từ, thứ tự học và cách tính điểm của giáo trình đã duyệt. Câu mồi là ví dụ dàn cảnh, không thêm vào bài kiểm tra. Tên trong cột phân vai là người diễn. Tên riêng trong tình huống đóng vai có thể khác tên người diễn. Lời dẫn nằm ngoài hình.

Đối chiếu [phân vai và ngoại lệ theo phiên](13c_scene_cast.json), [đạo cụ](13d_prop_briefs.json) và [hướng dẫn xuất bản thảo](../../tools/curriculum/SCENES.md). Ma trận 04 và bảng dưới lấy dữ liệu dàn cảnh từ 13c–13d. Chỉ tiêu và quan hệ bài học vẫn theo 04, 07 và chuẩn năng lực 26. Duyệt riêng bản chuyển thể trước khi dùng trong ứng dụng.

| Cấp / phiên bản | Node | Phiên học | Mục từ mới | Slide kế hoạch |
|---|---:|---:|---:|---:|
| PRE_A1 | 2 | 6 | 35 | 36 |
| A1 | 8 | 60 | 500 | 360 |
| A2 | 12 | 87 | 706 | 522 |
| B1 | 8 | 100 | 800 | 600 |
| B2 | 8 | 110 | 850 | 660 |
| C1 | 9 | 110 | 875 | 660 |
| C2 | 4 | 110 | 825 | 660 |
| **Tổng** | **51** | **583** | **4.591** | **3.498** |

| Cấp / phiên bản | Node | Phiên học | Mục từ mới | Slide kế hoạch |
|---|---:|---:|---:|---:|
| v1.0 | 19 | 170 | 1360 | 1020 |
| v1.1 | 17 | 163 | 1297 | 978 |
| v2.0 | 15 | 250 | 1934 | 1500 |

**Kho từ/IPA nháp Bắc và Nam đủ 4.591 mục, audio hoãn:** [27_vocabulary_catalog.csv](27_vocabulary_catalog.csv) · [quy tắc, tiến độ và kiểm định](../../docs/specs/27_vocabulary_catalog_spec.md). Chỉ mục đã được soạn không đồng nghĩa với item đã nghiệm thu; không seed bản nháp.

## Quy trình và chuẩn biên soạn

- Một phiên 15–25 phút (mẫu 20 phút): 4 phút ôn cũ, 3 phút bối cảnh, 4 phút từ mới, 3 phút cấu trúc, 4 phút thực hành, 2 phút tổng kết. Phiên kiểm tra không giới thiệu từ mới. Pre-A1 ưu tiên âm/chữ; các phiên học chính trung bình khoảng 6–10 mục mới, điều chỉnh theo tải nhận thức và lịch FSRS.
- Sáu slide dự kiến mỗi phiên: ôn truy xuất (SentenceBuilder hoặc ToneVisualizer theo mục tiêu); IntroScene (ngữ cảnh và câu mẫu); IntroScene (từ/cụm trong văn cảnh); ToneVisualizer **hoặc** PronounMap **hoặc** SentenceBuilder (mục tiêu phù hợp); SentenceBuilder (ứng dụng có ràng buộc); tổng kết bằng hoạt động SentenceBuilder/ToneVisualizer phù hợp (chỉ phiên cuối node dùng SummaryScore). Không ép ToneVisualizer/PronounMap vào chủ đề không phù hợp; hoạt động tự nói/viết hoặc nghe dài chưa chấm được bằng 5 loại slide là yêu cầu sư phạm cần giáo viên hoặc quy trình đánh giá ngoài renderer, không giả lập điểm hay tính năng mới. Telex tự luyện ngoài renderer nếu chưa hỗ trợ nhập tự do.
- Slide không chấm điểm có maxPoints=0; điểm tối đa node do tổng maxPoints của slide chấm điểm xác định. Chỉ kết quả hợp lệ qua Learning Engine cập nhật tiến độ. SummaryScore không tự cộng điểm, không tính điểm từ việc mở scene. Lịch ôn do ts-fsrs, không hard-code mốc ngày. Từ đã có ID chỉ tham chiếu, không tạo thẻ trùng. Video/audio phải có xuất xứ, giọng/vùng, đồng bộ nội dung; không chế tác đường cao độ giả. Không nhân bản văn bản Việt theo locale.
- Kết quả đầu ra node quan sát được qua nhiệm vụ; điểm qua node lấy từ CSV/MapNode, không thay thế chuẩn CEFR. Đánh giá nói/viết tách riêng theo task completion, comprehensibility, accuracy, range/flexibility; B1+ thêm liên kết, lập luận, register. Không xuất bản tuyên bố CEFR khi chưa có bằng chứng bốn kỹ năng và hiệu chuẩn.
- 4 ngôn ngữ hỗ trợ: JA (đối chiếu trật tự SOV/SVO, âm tiết, kính ngữ, Hán–Nhật); KO (SOV/SVO, thanh điệu, xưng hô, Hán–Hàn); ZH (Quan thoại: thanh điệu không tương đương trực tiếp, chữ Quốc ngữ, Hán–Việt/cặp dễ nhầm); EN (thanh điệu khác trọng âm, âm đầu/cuối, từ chỉ loại, xưng hô, thời điểm/thể). Gợi ý là giả thuyết biên soạn, không quy kết quốc tịch. Biên dịch JA/KO/ZH/EN toàn bộ chuỗi nội dung trước khi phát hành; không thay đổi nguồn tiếng Việt. Lưu bằng chứng đối chiếu và duyệt bản dịch.
- Mỗi node chia thành bốn khối chủ đề; phiên lặp trong một khối chuyển từ tiếp nhận đến tự truy xuất, biến đổi và chuyển giao; không lặp cùng câu hỏi. Nếu chỉ có 1–3 phiên (nhập môn/checkpoint), kết hợp nhiều khối trong một phiên. ID phiên trong tài liệu là mã kế hoạch `node_id/Pnnn`, không phải ID DB, không có quyền mở khóa riêng. Mỗi phiên có thể được chia thành nhiều lần học thực tế nhưng không tạo node/quota mới.
- Từ mẫu dưới đây là ví dụ định hướng, bao gồm cả từ tái sử dụng; không phải catalog hay cấp độ cứng. Trước sản xuất, phân bổ mục từ theo nghĩa và dạng sử dụng, so trùng với VocabItem đã có, giữ ID đã xuất bản, xác định duy nhất introducedInNodeId; chưa có catalog 4.591 mục từ hoàn chỉnh. Mỗi phiên xác định số lượng mục mới theo quota còn lại của node; ưu tiên từ hữu dụng và đối chiếu ngữ cảnh.
- Cấp độ gắn với nhiệm vụ chứ không gắn cứng với tầng bản đồ. 3 checkpoint hiện có được giữ nguyên, không thêm checkpoint/graph path. C1/C2 cần đánh giá độc lập ngoài checkpoint khi đủ dữ liệu. Các chủ đề chuyên ngành/pháp lý/sức khỏe chỉ là bài học ngôn ngữ dựa trên nguồn kiểm chứng hoặc tư liệu hư cấu được ghi nhãn, không là tư vấn.

### Mở rộng chủ đề
1. Chọn arc hoặc chủ đề, cấp và outcome quan sát được theo 26; xác định phần kiến thức được tái sử dụng và điều tăng độ khó. Không tự cấp ID mới cho từ đã có.
2. Tạo danh mục node/phiên ở bản quy hoạch; đối chiếu graph, quyền, phase và điều kiện tiên quyết trước duyệt. Thêm node sau khi có quyết định phiên bản; không sửa ID/cha/arc đã phát hành. Bổ sung ma trận content/assets từ cùng ID.
3. Mỗi mục từ có từ/cụm, nghĩa, loại, biến thể, IPA/thanh điệu đã kiểm, audio và ngữ cảnh; liên kết tái sử dụng theo ID hiện có. Cấu trúc có chức năng và ví dụ; quan hệ từ chỉ khai báo loại khi có căn cứ. Các trường này là yêu cầu biên soạn, không tạo kho DB hay API mới trong đợt này.
4. Tạo slide trên các type đã có; mỗi bài có outcome, dữ liệu câu hỏi, đáp án, phản hồi, bản dịch bốn locale, nguồn audio/asset và bài chuyển giao. Tạo ma trận truy vết từ outcome đến minh chứng, QA và duyệt trước publish.
5. Giữ chỉ tiêu toàn chương trình 180 chủ điểm ngữ pháp, 1.000 mẫu câu, 600 hội thoại, 6.000–9.000 bài tập; 3.498 slide là kế hoạch nằm trong khoảng 3.000–4.000. Đây là chỉ tiêu sản xuất chưa phải số lượng nội dung hoàn tất. Mọi mở rộng bổ sung phải tính lại chỉ tiêu toàn cục, không đếm trùng.

## Danh mục chi tiết

### 01. Sài Gòn: Chào hỏi quán vỉa hè

- **ID:** `node_sg_l1_cafe_intro` · **Arc:** `arc_coffee_journey` · **Parent:** Không · **Layer:** 1 · **Cấp:** A1 · **Release:** v1.0 · **Tier:** FREE · **Ngưỡng node:** 75%.
- **Quy mô:** 8 phiên, 48 slide, 68 mục từ mới. Giáo trình chính.
- **Outcome:** Chào và hỏi thăm người bán phù hợp quan hệ, đáp lời và kết thúc cuộc trao đổi.
- **Ngữ pháp/đích chức năng:** Đại từ cô-cháu; câu cầu khiến đơn. **Ngữ âm:** 6 thanh điệu cơ bản.
- **Từ/cụm mẫu:** chào; cảm ơn; xin lỗi; tạm biệt; khỏe; vui; cô; cháu.
- **Câu hoặc hội thoại mồi:** Minh — “Cháu chào cô ạ. Cháu là Minh.” · Hạnh — “Chào cháu. Cháu ngồi đây nhé.”
- **Kiểm tra:** Người bán đáp lại lời chào; nhận diện ai đang nói với ai. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Chọn xưng hô theo tuổi tương đối; đổi vai nhân viên/khách.
- **Node con hiện có:** `node_sg_l2_order_coffee`, `node_sg_l2_pay_bill`.
- **Dàn cảnh 3D:** `scene_sg_sidewalk_cafe` · Quán cà phê vỉa hè Sài Gòn. Hạnh kéo ghế mời khách, Minh dừng bên bàn. Đạo cụ dự kiến gồm Ghế, Bàn, Biển địa điểm, Thực đơn.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Chào cô/chị/anh | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – cháu | Ghế | 8 |
| P002 | Chào cô/chị/anh | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · Vy · cô – cháu | Ghế | 9 |
| P003 | Hỏi thăm và giới thiệu | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – cháu | Bàn | 8 |
| P004 | Hỏi thăm và giới thiệu | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – cháu | Bàn | 9 |
| P005 | Xin nhờ giúp đỡ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – cháu | Ghế | 8 |
| P006 | Xin nhờ giúp đỡ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – cháu | Ghế | 9 |
| P007 | Cảm ơn, xin lỗi và tạm biệt | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – cháu | Biển địa điểm | 8 |
| P008 | Cảm ơn, xin lỗi và tạm biệt | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – cháu | Biển địa điểm | 9 |

### 02. Gọi cà phê & Từ chỉ loại

- **ID:** `node_sg_l2_order_coffee` · **Arc:** `arc_coffee_journey` · **Parent:** `node_sg_l1_cafe_intro` · **Layer:** 2 · **Cấp:** A1 · **Release:** v1.0 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 9 phiên, 54 slide, 76 mục từ mới. Giáo trình chính.
- **Outcome:** Gọi đúng đồ uống, số lượng và tùy chọn, xác nhận mang đi hay uống tại chỗ.
- **Ngữ pháp/đích chức năng:** Số đếm + từ chỉ loại (ly/cốc). **Ngữ âm:** Thanh ngã (~) & thanh sắc (/).
- **Từ/cụm mẫu:** cà phê; sữa; đá; ly; cốc; đường; ít; mang đi.
- **Câu hoặc hội thoại mồi:** Minh — “Cô ơi, cho cháu một ly cà phê sữa đá, ít đá ạ.” · Hạnh — “Một ly ít đá. Cháu uống ở đây hay mang đi?”
- **Kiểm tra:** Nghe đơn hàng rồi chọn đồ uống, lượng đường và đá. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Đổi đồ uống sang trà, đổi số lượng và hỏi lại.
- **Node con hiện có:** `node_sg_l3_phin_brew`.
- **Dàn cảnh 3D:** `scene_coffee_closeup` · Cùng quán, chuyển sang thực đơn trên bàn. Hạnh nhắc lại đơn trước khi thêm đá. Đạo cụ dự kiến gồm Thực đơn, Ly cà phê sữa đá, Đá viên, Bàn, Ghế.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Tên đồ uống | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – cháu | Thực đơn | 8 |
| P002 | Tên đồ uống | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – cháu | Thực đơn | 8 |
| P003 | Tên đồ uống | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · cô – cháu | Thực đơn | 9 |
| P004 | Đơn vị đếm ly/cốc | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – cháu | Ly cà phê sữa đá | 8 |
| P005 | Đơn vị đếm ly/cốc | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – cháu | Ly cà phê sữa đá | 9 |
| P006 | Đường, đá và khẩu vị | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – cháu | Đá viên | 8 |
| P007 | Đường, đá và khẩu vị | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – cháu | Đá viên | 9 |
| P008 | Gọi món và xác nhận đơn | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – cháu | Thực đơn | 8 |
| P009 | Gọi món và xác nhận đơn | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – cháu | Thực đơn | 9 |

### 03. Tính tiền & Tiền Polymer

- **ID:** `node_sg_l2_pay_bill` · **Arc:** `arc_coffee_journey` · **Parent:** `node_sg_l1_cafe_intro` · **Layer:** 2 · **Cấp:** A2 · **Release:** v1.0 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 7 phiên, 42 slide, 58 mục từ mới. Giáo trình chính.
- **Outcome:** Hỏi giá, xác nhận số tiền thanh toán và tiền trả lại.
- **Ngữ pháp/đích chức năng:** Hỏi giá (bao nhiêu); tiền thối. **Ngữ âm:** Phân biệt nghìn / ngàn.
- **Từ/cụm mẫu:** bao nhiêu; nghìn; ngàn; đồng; hóa đơn; tiền thối; trả lại; thanh toán.
- **Câu hoặc hội thoại mồi:** Minh — “Em đưa cô năm mươi nghìn đồng.” · Hạnh — “Hai món ba mươi nghìn. Cô thối lại em hai mươi nghìn nhé.”
- **Kiểm tra:** Đối chiếu giá nghe được với hóa đơn mẫu. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Đổi số tiền, kiểm tra số tiền trả lại; nghìn/ngàn là biến thể.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_cafe_counter` · Quầy tính tiền của quán. Đặt tiền nhận và tiền thối ở hai bên hóa đơn. Đạo cụ dự kiến gồm Hóa đơn, Tiền mẫu 50 nghìn, Tiền mẫu 20 nghìn, Quầy giao dịch.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Đọc giá tiền | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – em | Hóa đơn | 8 |
| P002 | Đọc giá tiền | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – em | Tiền mẫu 50 nghìn | 8 |
| P003 | Tiền mặt và mệnh giá | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – em | Tiền mẫu 50 nghìn | 8 |
| P004 | Tiền mặt và mệnh giá | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – em | Tiền mẫu 20 nghìn | 9 |
| P005 | Hóa đơn và tiền thối | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Hóa đơn | 8 |
| P006 | Hóa đơn và tiền thối | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – em | Hóa đơn | 8 |
| P007 | Thanh toán, xác nhận sai lệch | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – em | Tiền mẫu 20 nghìn | 9 |

### 04. Nghệ thuật pha cà phê phin

- **ID:** `node_sg_l3_phin_brew` · **Arc:** `arc_coffee_journey` · **Parent:** `node_sg_l2_order_coffee` · **Layer:** 3 · **Cấp:** B1 · **Release:** v1.0 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 13 phiên, 78 slide, 104 mục từ mới. Giáo trình chính.
- **Outcome:** Mô tả quy trình pha phin theo đúng trình tự và giải thích một lựa chọn.
- **Ngữ pháp/đích chức năng:** Chuỗi động từ chỉ trình tự (rồi, sau đó). **Ngữ âm:** Nguyên âm đôi uô / ươ.
- **Từ/cụm mẫu:** phin; bột; đổ; rót; nhỏ giọt; khuấy; chờ; đậm.
- **Câu hoặc hội thoại mồi:** Hạnh — “Cháu đặt phin lên ly rồi mới rót nước nhé.” · Minh — “Dạ, cháu rót một ít trước để ủ cà phê, đúng không cô?”
- **Kiểm tra:** Xếp trình tự và giải thích vì sao chờ. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Mô tả quy trình pha một đồ uống khác bằng từ cũ.
- **Node con hiện có:** `node_tn_l4_coffee_farm`.
- **Dàn cảnh 3D:** `scene_phin_brewing` · Bàn pha chế sau quầy. Hạnh nhấc nắp phin để Minh nhìn rõ lớp cà phê. Đạo cụ dự kiến gồm Phin cà phê, Ấm nước, Hũ sữa đặc, Cân, Bàn, Mẫu hạt cà phê.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Dụng cụ và nguyên liệu | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – cháu | Phin cà phê | 8 |
| P002 | Dụng cụ và nguyên liệu | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – cháu | Phin cà phê | 8 |
| P003 | Dụng cụ và nguyên liệu | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · cô – cháu | Phin cà phê | 8 |
| P004 | Dụng cụ và nguyên liệu | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Hạnh · Minh · cô – cháu | Phin cà phê | 8 |
| P005 | Động tác chuẩn bị | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – cháu | Cân | 8 |
| P006 | Động tác chuẩn bị | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – cháu | Cân | 8 |
| P007 | Động tác chuẩn bị | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · cô – cháu | Cân | 8 |
| P008 | Trình tự pha | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – cháu | Ấm nước | 8 |
| P009 | Trình tự pha | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – cháu | Ấm nước | 8 |
| P010 | Trình tự pha | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · cô – cháu | Ấm nước | 8 |
| P011 | Điều chỉnh hương vị và giải thích | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – cháu | Hũ sữa đặc | 8 |
| P012 | Điều chỉnh hương vị và giải thích | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – cháu | Hũ sữa đặc | 8 |
| P013 | Điều chỉnh hương vị và giải thích | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · cô – cháu | Hũ sữa đặc | 8 |

### 05. Tây Nguyên: Gặp nông dân trồng cà phê

- **ID:** `node_tn_l4_coffee_farm` · **Arc:** `arc_coffee_journey` · **Parent:** `node_sg_l3_phin_brew` · **Layer:** 4 · **Cấp:** B2 · **Release:** v1.0 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 16 phiên, 96 slide, 125 mục từ mới. Giáo trình chính.
- **Outcome:** Tóm tắt lời kể của người trồng cà phê và nêu nhận xét về thu hoạch.
- **Ngữ pháp/đích chức năng:** Từ láy miêu tả; câu tường thuật. **Ngữ âm:** Ngữ điệu & từ địa phương Tây Nguyên.
- **Từ/cụm mẫu:** rẫy; thu hoạch; độ ẩm; hạt chín; năng suất; mùa vụ; thoang thoảng; phơi.
- **Câu hoặc hội thoại mồi:** Minh — “Bác ơi, sao mình không hái hết một lượt ạ?” · Phúc — “Cháu nhìn chùm này xem, vẫn còn quả xanh bên cạnh quả chín.”
- **Kiểm tra:** Nghe lời kể và phân biệt nguyên nhân với hệ quả. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** So sánh hai mô hình sản xuất bằng dữ kiện trong bài.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_taynguyen_farm` · Vườn cà phê Tây Nguyên. Phúc tách hai mẫu quả ở cùng một cành để Minh so sánh. Đạo cụ dự kiến gồm Cây cà phê, Giỏ thu hoạch, Mẫu hạt cà phê, Cân, Sổ ghi chép.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Cảnh quan và mùa vụ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Phúc · bác – cháu | Cây cà phê | 7 |
| P002 | Cảnh quan và mùa vụ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Phúc · bác – cháu | Cây cà phê | 8 |
| P003 | Cảnh quan và mùa vụ | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Phúc · bác – cháu | Cây cà phê | 8 |
| P004 | Cảnh quan và mùa vụ | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Minh · Phúc · bác – cháu | Cây cà phê | 8 |
| P005 | Trồng, chăm sóc và thu hoạch | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Phúc · bác – cháu | Giỏ thu hoạch | 8 |
| P006 | Trồng, chăm sóc và thu hoạch | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Phúc · bác – cháu | Giỏ thu hoạch | 7 |
| P007 | Trồng, chăm sóc và thu hoạch | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Phúc · bác – cháu | Giỏ thu hoạch | 8 |
| P008 | Trồng, chăm sóc và thu hoạch | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Minh · Phúc · bác – cháu | Giỏ thu hoạch | 8 |
| P009 | Lời kể người làm nghề | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Phúc · bác – cháu | Mẫu hạt cà phê | 8 |
| P010 | Lời kể người làm nghề | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Phúc · bác – cháu | Mẫu hạt cà phê | 8 |
| P011 | Lời kể người làm nghề | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Phúc · bác – cháu | Mẫu hạt cà phê | 7 |
| P012 | Lời kể người làm nghề | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Minh · Phúc · bác – cháu | Mẫu hạt cà phê | 8 |
| P013 | So sánh điều kiện sản xuất | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Phúc · bác – cháu | Cân | 8 |
| P014 | So sánh điều kiện sản xuất | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Phúc · bác – cháu | Cân | 8 |
| P015 | So sánh điều kiện sản xuất | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Phúc · bác – cháu | Cân | 8 |
| P016 | So sánh điều kiện sản xuất | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Minh · Phúc · bác – cháu | Cân | 8 |

### 06. Hà Nội: Làm quen phố cổ

- **ID:** `node_hn_l1_old_quarter` · **Arc:** `arc_hanoi_pho` · **Parent:** Không · **Layer:** 1 · **Cấp:** A1 · **Release:** v1.0 · **Tier:** FREE · **Ngưỡng node:** 75%.
- **Quy mô:** 8 phiên, 48 slide, 68 mục từ mới. Giáo trình chính.
- **Outcome:** Giới thiệu tên, nơi ở và quốc tịch trong cuộc làm quen ngắn.
- **Ngữ pháp/đích chức năng:** Giới thiệu tên, quốc tịch (là). **Ngữ âm:** 29 chữ cái & phụ âm đầu kh/nh.
- **Từ/cụm mẫu:** tên; quốc tịch; người; Việt Nam; đến từ; sống; ở đâu; phố.
- **Câu hoặc hội thoại mồi:** Minh — “Tôi là Minh. Bạn sống ở Hà Nội à?” · Sơn — “Ừ, tôi là Sơn. Bạn mới đến đây à?”
- **Kiểm tra:** Khớp hồ sơ nhân vật với lời giới thiệu. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Thay quốc tịch và địa điểm bằng thông tin của mình.
- **Node con hiện có:** `node_hn_l2_order_pho`, `node_hn_l2_direction`.
- **Dàn cảnh 3D:** `scene_hn_old_quarter` · Ngã phố cổ Hà Nội. Hai người làm quen bên biển phố, xích lô đỗ phía sau. Đạo cụ dự kiến gồm Biển địa điểm, Xích lô, Bản đồ.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Chào hỏi người lạ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · tôi – bạn | Biển địa điểm | 8 |
| P002 | Chào hỏi người lạ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · tôi – bạn | Biển địa điểm | 9 |
| P003 | Tên và quốc tịch | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · tôi – bạn | Xích lô | 8 |
| P004 | Tên và quốc tịch | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · tôi – bạn | Xích lô | 9 |
| P005 | Nơi ở và nơi đến | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · tôi – bạn | Bản đồ | 8 |
| P006 | Nơi ở và nơi đến | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · tôi – bạn | Bản đồ | 9 |
| P007 | Hỏi lại thông tin cá nhân | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · tôi – bạn | Biển địa điểm | 8 |
| P008 | Hỏi lại thông tin cá nhân | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · tôi – bạn | Biển địa điểm | 9 |

### 07. Gọi tô phở bò chuẩn vị

- **ID:** `node_hn_l2_order_pho` · **Arc:** `arc_hanoi_pho` · **Parent:** `node_hn_l1_old_quarter` · **Layer:** 2 · **Cấp:** A1 · **Release:** v1.0 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 9 phiên, 54 slide, 76 mục từ mới. Giáo trình chính.
- **Outcome:** Gọi phở đúng loại, đơn vị và yêu cầu gia vị.
- **Ngữ pháp/đích chức năng:** Từ chỉ loại (bát/tô); chọn gia vị. **Ngữ âm:** Thanh hỏi (?) vs thanh ngã (~).
- **Từ/cụm mẫu:** phở; bò; tái; chín; bát; tô; hành; quẩy.
- **Câu hoặc hội thoại mồi:** Minh — “Chị ơi, cho em một tô phở bò chín, không hành ạ.” · Vy — “Một tô bò chín, không hành nhé.”
- **Kiểm tra:** Đối chiếu yêu cầu với thực đơn minh họa. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Gọi món khác bằng mẫu cũ, không mặc định bát/tô chỉ một vùng.
- **Node con hiện có:** `node_hn_l3_local_market`.
- **Dàn cảnh 3D:** `scene_pho_stall` · Quán phở Hà Nội. Vy đối chiếu lời gọi món với tô phở, để đũa và chanh bên cạnh. Đạo cụ dự kiến gồm Thực đơn, Tô phở, Đôi đũa, Chanh, Bàn, Ghế.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Nhận diện thực đơn | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · chị – em | Thực đơn | 8 |
| P002 | Nhận diện thực đơn | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · chị – em | Thực đơn | 8 |
| P003 | Nhận diện thực đơn | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Vy · chị – em | Thực đơn | 9 |
| P004 | Bát/tô và loại phở | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · chị – em | Tô phở | 8 |
| P005 | Bát/tô và loại phở | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · chị – em | Tô phở | 9 |
| P006 | Gia vị, thêm/bớt | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · chị – em | Chanh | 8 |
| P007 | Gia vị, thêm/bớt | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · chị – em | Chanh | 9 |
| P008 | Xác nhận món ăn | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · chị – em | Đôi đũa | 8 |
| P009 | Xác nhận món ăn | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · chị – em | Đôi đũa | 9 |

### 08. Hỏi đường quanh Hồ Gươm

- **ID:** `node_hn_l2_direction` · **Arc:** `arc_hanoi_pho` · **Parent:** `node_hn_l1_old_quarter` · **Layer:** 2 · **Cấp:** A2 · **Release:** v1.0 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 7 phiên, 42 slide, 57 mục từ mới. Giáo trình chính.
- **Outcome:** Hỏi đường và làm theo chỉ dẫn ngắn có mốc địa điểm.
- **Ngữ pháp/đích chức năng:** Giới từ vị trí & chỉ hướng. **Ngữ âm:** Phụ âm tr / ch.
- **Từ/cụm mẫu:** ngã tư; rẽ; trái; phải; thẳng; đối diện; gần; xa.
- **Câu hoặc hội thoại mồi:** Minh — “Anh cho em hỏi, đến đèn đỏ thì rẽ bên nào ạ?” · Sơn — “Em rẽ phải, rồi đi thẳng đến hồ.”
- **Kiểm tra:** Chọn tuyến đường trên sơ đồ theo lời chỉ dẫn. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Đổi đích đến; tự nói lại hướng đi.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_hoan_kiem_map` · Bên Hồ Gươm. Sơn xoay bản đồ cùng hướng với đường trước mặt Minh. Đạo cụ dự kiến gồm Bản đồ, La bàn, Đèn giao thông.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Địa điểm thường gặp | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · anh – em khi hỏi đường | Bản đồ | 8 |
| P002 | Địa điểm thường gặp | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · anh – em khi hỏi đường | Bản đồ | 8 |
| P003 | Vị trí tương đối | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · anh – em khi hỏi đường | La bàn | 8 |
| P004 | Vị trí tương đối | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · anh – em khi hỏi đường | La bàn | 8 |
| P005 | Rẽ và đi thẳng | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · anh – em khi hỏi đường | Đèn giao thông | 8 |
| P006 | Rẽ và đi thẳng | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · anh – em khi hỏi đường | Đèn giao thông | 8 |
| P007 | Xác nhận chỉ đường | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · anh – em khi hỏi đường | Bản đồ | 9 |

### 09. Đi chợ truyền thống & Mặc cả

- **ID:** `node_hn_l3_local_market` · **Arc:** `arc_hanoi_pho` · **Parent:** `node_hn_l2_order_pho` · **Layer:** 3 · **Cấp:** B1 · **Release:** v1.0 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 12 phiên, 72 slide, 96 mục từ mới. Giáo trình chính.
- **Outcome:** So sánh hàng hóa, hỏi giá và thỏa thuận lịch sự.
- **Ngữ pháp/đích chức năng:** So sánh hơn/nhất; câu đề nghị. **Ngữ âm:** Shadowing hội thoại chợ.
- **Từ/cụm mẫu:** cân; tươi; bó; mớ; đắt; rẻ; bớt; mặc cả.
- **Câu hoặc hội thoại mồi:** Minh — “Cô ơi, rau này bán theo mớ hay theo cân ạ?” · Hạnh — “Theo mớ cháu ạ. Cháu lấy mấy mớ?”
- **Kiểm tra:** So sánh hai lời chào giá và chọn phương án có lý do. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Đổi mặt hàng; từ chối mua lịch sự nếu không phù hợp.
- **Node con hiện có:** `node_hn_l4_craft_village`.
- **Dàn cảnh 3D:** `scene_hn_market` · Sạp chợ Hà Nội. Hạnh đặt rau bán theo mớ cạnh giỏ hàng bán theo cân. Đạo cụ dự kiến gồm Rau thơm, Cân, Giỏ thịt, Tiền mẫu 20 nghìn, Giỏ thu hoạch.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Hàng hóa và lượng | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – cháu | Rau thơm | 8 |
| P002 | Hàng hóa và lượng | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – cháu | Rau thơm | 8 |
| P003 | Hàng hóa và lượng | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · cô – cháu | Rau thơm | 8 |
| P004 | Chất lượng, lựa chọn | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – cháu | Giỏ thịt | 8 |
| P005 | Chất lượng, lựa chọn | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – cháu | Giỏ thịt | 8 |
| P006 | Chất lượng, lựa chọn | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · cô – cháu | Giỏ thịt | 8 |
| P007 | So sánh và trả giá | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – cháu | Cân | 8 |
| P008 | So sánh và trả giá | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – cháu | Cân | 8 |
| P009 | So sánh và trả giá | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · cô – cháu | Cân | 8 |
| P010 | Kết thúc thỏa thuận | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – cháu | Tiền mẫu 20 nghìn | 8 |
| P011 | Kết thúc thỏa thuận | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – cháu | Tiền mẫu 20 nghìn | 8 |
| P012 | Kết thúc thỏa thuận | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · cô – cháu | Tiền mẫu 20 nghìn | 8 |

### 10. Làng nghề bánh phở truyền thống

- **ID:** `node_hn_l4_craft_village` · **Arc:** `arc_hanoi_pho` · **Parent:** `node_hn_l3_local_market` · **Layer:** 4 · **Cấp:** B2 · **Release:** v1.0 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 16 phiên, 96 slide, 125 mục từ mới. Giáo trình chính.
- **Outcome:** Giải thích quy trình làm bánh phở và vai trò kỹ thuật làng nghề.
- **Ngữ pháp/đích chức năng:** Câu bị động (được/bị) trong quy trình. **Ngữ âm:** Từ láy & thuật ngữ nghề thủ công.
- **Từ/cụm mẫu:** tráng; gạo tẻ; ngâm; xay; hấp; bí quyết; truyền nghề; thủ công.
- **Câu hoặc hội thoại mồi:** Liên — “Bác ngâm gạo trước khi xay.” · Minh — “Nếu bột đặc quá thì bánh có bị dày không ạ?”
- **Kiểm tra:** Sắp chuỗi công đoạn và giải thích lỗi sản phẩm. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** So sánh với pha phin; dùng được/bị phù hợp nghĩa.
- **Node con hiện có:** `node_sp_l2_sapa_highland`.
- **Dàn cảnh 3D:** `scene_craft_village` · Xưởng bánh phở. Liên hướng dẫn Minh đối chiếu khay gạo, cối xay và nồi tráng. Đạo cụ dự kiến gồm Cối xay gạo, Nồi tráng bánh, Bánh phở, Cân.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Nguyên liệu và dụng cụ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Liên · Minh · bác – cháu | Cối xay gạo | 7 |
| P002 | Nguyên liệu và dụng cụ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Liên · Minh · bác – cháu | Cối xay gạo | 8 |
| P003 | Nguyên liệu và dụng cụ | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Liên · Minh · bác – cháu | Cối xay gạo | 8 |
| P004 | Nguyên liệu và dụng cụ | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Liên · Minh · bác – cháu | Cối xay gạo | 8 |
| P005 | Các công đoạn | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Liên · Minh · bác – cháu | Nồi tráng bánh | 8 |
| P006 | Các công đoạn | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Liên · Minh · bác – cháu | Nồi tráng bánh | 7 |
| P007 | Các công đoạn | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Liên · Minh · bác – cháu | Nồi tráng bánh | 8 |
| P008 | Các công đoạn | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Liên · Minh · bác – cháu | Nồi tráng bánh | 8 |
| P009 | Điều kiện chất lượng | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Liên · Minh · bác – cháu | Bánh phở | 8 |
| P010 | Điều kiện chất lượng | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Liên · Minh · bác – cháu | Bánh phở | 8 |
| P011 | Điều kiện chất lượng | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Liên · Minh · bác – cháu | Bánh phở | 7 |
| P012 | Điều kiện chất lượng | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Liên · Minh · bác – cháu | Bánh phở | 8 |
| P013 | Truyền nghề và thay đổi sản xuất | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Liên · Minh · bác – cháu | Cối xay gạo | 8 |
| P014 | Truyền nghề và thay đổi sản xuất | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Liên · Minh · bác – cháu | Cối xay gạo | 8 |
| P015 | Truyền nghề và thay đổi sản xuất | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Liên · Minh · bác – cháu | Cối xay gạo | 8 |
| P016 | Truyền nghề và thay đổi sản xuất | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Liên · Minh · bác – cháu | Cối xay gạo | 8 |

### 11. Đà Nẵng - Hội An: Chào hỏi du lịch

- **ID:** `node_ha_l1_ancient_town` · **Arc:** `arc_heritage_central` · **Parent:** Không · **Layer:** 1 · **Cấp:** A1 · **Release:** v1.0 · **Tier:** FREE · **Ngưỡng node:** 75%.
- **Quy mô:** 8 phiên, 48 slide, 68 mục từ mới. Giáo trình chính.
- **Outcome:** Chào hỏi, hỏi thăm và diễn đạt cảm nhận ngắn khi tham quan.
- **Ngữ pháp/đích chức năng:** Hỏi thăm sức khỏe; câu cảm thán (quá). **Ngữ âm:** Thanh điệu trong câu cảm thán.
- **Từ/cụm mẫu:** đẹp; khỏe; tham quan; chụp ảnh; vui vẻ; phố cổ; đèn; quá.
- **Câu hoặc hội thoại mồi:** Minh — “Chị ơi, em chụp ảnh ở đây được không ạ?” · Vy — “Được em ạ. Đứng bên này sẽ thấy cả dãy đèn lồng.”
- **Kiểm tra:** Chọn cách xin phép thích hợp theo tình huống. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Chào và xin phép ở một địa điểm khác.
- **Node con hiện có:** `node_ha_l2_tailor_shop`, `node_ha_l2_food_caolau`.
- **Dàn cảnh 3D:** `scene_hoian_river` · Bến sông Hội An. Vy chỉ lối đi bộ, Minh xin phép trước khi giơ máy ảnh. Đạo cụ dự kiến gồm Ghe, Đèn lồng, Bản đồ, Máy ảnh, Biển địa điểm.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Chào trong dịch vụ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Ghe | 8 |
| P002 | Chào trong dịch vụ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Ghe | 9 |
| P003 | Hỏi thăm | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Bản đồ | 8 |
| P004 | Hỏi thăm | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Bản đồ | 9 |
| P005 | Cảm thán và sở thích | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Đèn lồng | 8 |
| P006 | Cảm thán và sở thích | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Đèn lồng | 9 |
| P007 | Xin chụp ảnh hoặc giúp đỡ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Máy ảnh | 8 |
| P008 | Xin chụp ảnh hoặc giúp đỡ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Máy ảnh | 9 |

### 12. Đo và may áo dài lấy liền

- **ID:** `node_ha_l2_tailor_shop` · **Arc:** `arc_heritage_central` · **Parent:** `node_ha_l1_ancient_town` · **Layer:** 2 · **Cấp:** A2 · **Release:** v1.0 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 8 phiên, 48 slide, 66 mục từ mới. Giáo trình chính.
- **Outcome:** Mô tả màu, số đo và yêu cầu may mặc, hẹn thời gian nhận.
- **Ngữ pháp/đích chức năng:** Tính từ màu sắc, kích cỡ; phó từ sẽ. **Ngữ âm:** Nguyên âm đôi iê / yê.
- **Từ/cụm mẫu:** áo dài; vải; đo; rộng; chật; dài; ngắn; thử.
- **Câu hoặc hội thoại mồi:** Minh — “Chị sửa tay áo ngắn hơn một chút được không ạ?” · Vy — “Được, em thử lại để chị đo nhé.”
- **Kiểm tra:** Chọn sản phẩm theo yêu cầu nghe được. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Mô tả yêu cầu sửa một loại quần áo khác.
- **Node con hiện có:** `node_ha_l3_lantern_making`.
- **Dàn cảnh 3D:** `scene_tailor_shop` · Tiệm may phố Hội. Vy đặt hai mẫu vải cạnh áo dài và đánh dấu chiều dài tay áo. Đạo cụ dự kiến gồm Mẫu vải, Áo dài, Thước dây, Lịch, Hóa đơn.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Màu sắc và kiểu dáng | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Mẫu vải | 8 |
| P002 | Màu sắc và kiểu dáng | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Mẫu vải | 8 |
| P003 | Kích cỡ và số đo | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Thước dây | 8 |
| P004 | Kích cỡ và số đo | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Thước dây | 9 |
| P005 | Thử, chỉnh sửa | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Áo dài | 8 |
| P006 | Thử, chỉnh sửa | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Áo dài | 8 |
| P007 | Hẹn nhận và xác nhận | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Lịch | 8 |
| P008 | Hẹn nhận và xác nhận | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Lịch | 9 |

### 13. Ẩm thực phố Hội: Cao lầu & Mì Quảng

- **ID:** `node_ha_l2_food_caolau` · **Arc:** `arc_heritage_central` · **Parent:** `node_ha_l1_ancient_town` · **Layer:** 2 · **Cấp:** A2 · **Release:** v1.0 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 7 phiên, 42 slide, 57 mục từ mới. Giáo trình chính.
- **Outcome:** Mô tả khẩu vị, hỏi thành phần và chọn món phù hợp.
- **Ngữ pháp/đích chức năng:** Diễn đạt sở thích (thích/không thích). **Ngữ âm:** Âm cuối p / t / c.
- **Từ/cụm mẫu:** cao lầu; mì Quảng; giòn; mềm; cay; mặn; nước chan; đặc sản.
- **Câu hoặc hội thoại mồi:** Minh — “Chị ơi, tô nào là cao lầu ạ?” · Vy — “Tô ít nước bên này. Em có muốn thêm rau không?”
- **Kiểm tra:** Đọc thực đơn và chọn món theo yêu cầu giả định. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Chuyển mẫu sang món miền Bắc hoặc miền Nam.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_hoian_eatery` · Quán ăn phố Hội. Vy chỉ vào hai tô mẫu, để phần rau và bánh tráng riêng. Đạo cụ dự kiến gồm Tô cao lầu, Bánh tráng, Thực đơn, Rau thơm, Bàn, Đôi đũa.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Tên món và thành phần | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Tô cao lầu | 8 |
| P002 | Tên món và thành phần | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Tô cao lầu | 8 |
| P003 | Mùi vị và kết cấu | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Bánh tráng | 8 |
| P004 | Mùi vị và kết cấu | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Bánh tráng | 8 |
| P005 | Sở thích và không thích | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Thực đơn | 8 |
| P006 | Sở thích và không thích | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Thực đơn | 8 |
| P007 | Yêu cầu thay đổi món | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Rau thơm | 9 |

### 14. Làm đèn lồng thủ công

- **ID:** `node_ha_l3_lantern_making` · **Arc:** `arc_heritage_central` · **Parent:** `node_ha_l2_tailor_shop` · **Layer:** 3 · **Cấp:** B1 · **Release:** v1.0 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 11 phiên, 66 slide, 88 mục từ mới. Giáo trình chính.
- **Outcome:** Thuyết minh các bước làm đèn lồng và nêu điều kiện cần.
- **Ngữ pháp/đích chức năng:** Câu điều kiện (nếu... thì). **Ngữ âm:** Nhịp ngắt câu mô tả.
- **Từ/cụm mẫu:** nan tre; khung; lụa; dán; kéo căng; buộc; thắp sáng; lễ hội.
- **Câu hoặc hội thoại mồi:** Minh — “Cô ơi, cháu bọc lụa luôn nhé?” · Hạnh — “Khoan đã, cháu chỉnh khung cho cân rồi hãy bọc.”
- **Kiểm tra:** Giải thích thứ tự thao tác và chọn điều kiện cần. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Ứng dụng mẫu điều kiện cho quy trình thủ công khác.
- **Node con hiện có:** `node_ha_l4_cham_heritage`.
- **Dàn cảnh 3D:** `scene_lantern_workshop` · Xưởng đèn lồng. Hạnh xoay khung tre, Minh so mép lụa với nan dọc. Đạo cụ dự kiến gồm Khung tre, Lụa, Đèn lồng, Bàn.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Vật liệu và dụng cụ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – cháu | Khung tre | 8 |
| P002 | Vật liệu và dụng cụ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – cháu | Khung tre | 8 |
| P003 | Vật liệu và dụng cụ | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · cô – cháu | Khung tre | 8 |
| P004 | Khung và bọc vải | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – cháu | Lụa | 8 |
| P005 | Khung và bọc vải | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – cháu | Lụa | 8 |
| P006 | Khung và bọc vải | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · cô – cháu | Lụa | 8 |
| P007 | Các bước hoàn thiện | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – cháu | Đèn lồng | 8 |
| P008 | Các bước hoàn thiện | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – cháu | Đèn lồng | 8 |
| P009 | Các bước hoàn thiện | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · cô – cháu | Đèn lồng | 8 |
| P010 | Lỗi thường gặp và cách tránh | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – cháu | Khung tre | 8 |
| P011 | Lỗi thường gặp và cách tránh | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – cháu | Khung tre | 8 |

### 15. Thánh địa Mỹ Sơn & Di sản miền Trung

- **ID:** `node_ha_l4_cham_heritage` · **Arc:** `arc_heritage_central` · **Parent:** `node_ha_l3_lantern_making` · **Layer:** 4 · **Cấp:** B2 · **Release:** v1.0 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 15 phiên, 90 slide, 117 mục từ mới. Giáo trình chính.
- **Outcome:** Tóm tắt đoạn thuyết minh và phân biệt dữ kiện, nhận định về di sản.
- **Ngữ pháp/đích chức năng:** Mệnh đề quan hệ & mốc thời gian. **Ngữ âm:** Nghe hiểu thuyết minh du lịch.
- **Từ/cụm mẫu:** di sản; kiến trúc; tháp; di tích; trùng tu; bảo tồn; niên đại; chứng tích.
- **Câu hoặc hội thoại mồi:** Sơn — “Trên sơ đồ học tập, điểm A nằm cạnh cụm tháp.” · Minh — “Vậy em có thể dùng ký hiệu đó để mô tả đường đi, nhưng phải kiểm tra biển tại chỗ.”
- **Kiểm tra:** Phân loại thông tin được nêu và ý kiến người hướng dẫn. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Trình bày nhận xét có căn cứ về di sản khác; không tự thêm lịch sử.
- **Node con hiện có:** `node_sp_l1_hue_royal`.
- **Dàn cảnh 3D:** `scene_my_son` · Bàn thông tin Mỹ Sơn. Sơn tách ảnh tư liệu khỏi mô hình và tuyến tham quan giả định. Đạo cụ dự kiến gồm Mô hình tháp Chăm, Trục thời gian, Bản đồ, Máy ảnh.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Từ ngữ kiến trúc | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · hướng dẫn viên – khách | Mô hình tháp Chăm | 7 |
| P002 | Từ ngữ kiến trúc | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · hướng dẫn viên – khách | Mô hình tháp Chăm | 8 |
| P003 | Từ ngữ kiến trúc | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Sơn · Minh · hướng dẫn viên – khách | Mô hình tháp Chăm | 8 |
| P004 | Từ ngữ kiến trúc | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Sơn · Minh · hướng dẫn viên – khách | Mô hình tháp Chăm | 8 |
| P005 | Mốc thời gian | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · hướng dẫn viên – khách | Trục thời gian | 8 |
| P006 | Mốc thời gian | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · hướng dẫn viên – khách | Trục thời gian | 7 |
| P007 | Mốc thời gian | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Sơn · Minh · hướng dẫn viên – khách | Trục thời gian | 8 |
| P008 | Mốc thời gian | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Sơn · Minh · hướng dẫn viên – khách | Trục thời gian | 8 |
| P009 | Di sản và bảo tồn | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · hướng dẫn viên – khách | Bản đồ | 8 |
| P010 | Di sản và bảo tồn | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · hướng dẫn viên – khách | Bản đồ | 8 |
| P011 | Di sản và bảo tồn | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Sơn · Minh · hướng dẫn viên – khách | Bản đồ | 7 |
| P012 | Di sản và bảo tồn | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Sơn · Minh · hướng dẫn viên – khách | Bản đồ | 8 |
| P013 | Thảo luận trách nhiệm du khách | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · hướng dẫn viên – khách | Máy ảnh | 8 |
| P014 | Thảo luận trách nhiệm du khách | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · hướng dẫn viên – khách | Máy ảnh | 8 |
| P015 | Thảo luận trách nhiệm du khách | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Sơn · Minh · hướng dẫn viên – khách | Máy ảnh | 8 |

### 16. Cần Thơ: Chào hỏi trên chợ nổi

- **ID:** `node_mt_l1_floating_market` · **Arc:** `arc_mekong_delta` · **Parent:** Không · **Layer:** 1 · **Cấp:** A2 · **Release:** v1.1 · **Tier:** FREE · **Ngưỡng node:** 75%.
- **Quy mô:** 8 phiên, 48 slide, 66 mục từ mới. Giáo trình chính.
- **Outcome:** Chào hỏi và trao đổi ngắn tại chợ nổi với nhận thức về xưng hô địa phương.
- **Ngữ pháp/đích chức năng:** Xưng hô miền Tây (tía, má, anh hai). **Ngữ âm:** Làm quen giọng Miền Nam (d/gi/v).
- **Từ/cụm mẫu:** chợ nổi; ghe; xuồng; tía; má; anh hai; bán; mua.
- **Câu hoặc hội thoại mồi:** Minh — “Con chào cô. Ghe cô bán gì vậy ạ?” · Hạnh — “Cô bán xoài. Con nhìn lên cây bẹo kìa.”
- **Kiểm tra:** Nghe đối thoại giọng Nam và chọn người/vật được nhắc. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Đổi người đối thoại, không dùng tía/má cho mọi người.
- **Node con hiện có:** `node_mt_l2_tropical_fruits`, `node_mt_l2_boat_ride`.
- **Dàn cảnh 3D:** `scene_mekong_market` · Chợ nổi Cần Thơ. Minh ngồi trên ghe, Hạnh chỉ trái cây treo trên cây bẹo. Đạo cụ dự kiến gồm Ghe, Cây bẹo, Giỏ trái cây, Xoài.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Khung cảnh chợ nổi | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – con | Ghe | 8 |
| P002 | Khung cảnh chợ nổi | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – con | Ghe | 8 |
| P003 | Xưng hô và lời chào | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – con | Cây bẹo | 8 |
| P004 | Xưng hô và lời chào | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – con | Cây bẹo | 9 |
| P005 | Hỏi hàng hóa | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – con | Giỏ trái cây | 8 |
| P006 | Hỏi hàng hóa | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – con | Giỏ trái cây | 8 |
| P007 | Hẹn mua và đáp lời | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – con | Ghe | 8 |
| P008 | Hẹn mua và đáp lời | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – con | Ghe | 9 |

### 17. Trái cây miệt vườn & Cân đo

- **ID:** `node_mt_l2_tropical_fruits` · **Arc:** `arc_mekong_delta` · **Parent:** `node_mt_l1_floating_market` · **Layer:** 2 · **Cấp:** A2 · **Release:** v1.1 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 9 phiên, 54 slide, 74 mục từ mới. Giáo trình chính.
- **Outcome:** Hỏi, cân và mua trái cây bằng đơn vị phù hợp.
- **Ngữ pháp/đích chức năng:** Đơn vị đo lường (ký, chục, nải). **Ngữ âm:** Từ vựng trái cây phương ngữ Nam.
- **Từ/cụm mẫu:** nải; chục; ký; xoài; sầu riêng; chôm chôm; chín; xanh.
- **Câu hoặc hội thoại mồi:** Minh — “Cô cân cho con một ký xoài chín nhé.” · Hạnh — “Ừ, con chọn trái rồi cô cân cho.”
- **Kiểm tra:** Chọn số lượng và đơn vị theo đơn hàng. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Đổi loại trái cây và đối chiếu ký/kilôgam.
- **Node con hiện có:** `node_mt_l3_coconut_candy`.
- **Dàn cảnh 3D:** `scene_mekong_market` · Ghe trái cây của Hạnh. Tách trái bán theo ký và theo nải trước khi cân. Đạo cụ dự kiến gồm Giỏ trái cây, Cân, Xoài, Ghe.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Tên trái cây | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – con | Giỏ trái cây | 8 |
| P002 | Tên trái cây | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – con | Giỏ trái cây | 8 |
| P003 | Tên trái cây | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · cô – con | Giỏ trái cây | 8 |
| P004 | Đơn vị ký/chục/nải | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – con | Cân | 8 |
| P005 | Đơn vị ký/chục/nải | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – con | Cân | 9 |
| P006 | Mức chín và chất lượng | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – con | Xoài | 8 |
| P007 | Mức chín và chất lượng | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – con | Xoài | 8 |
| P008 | Cân, tính tiền và xác nhận | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · cô – con | Cân | 8 |
| P009 | Cân, tính tiền và xác nhận | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – con | Cân | 9 |

### 18. Thuê xuồng ba lá & Hỏi giá

- **ID:** `node_mt_l2_boat_ride` · **Arc:** `arc_mekong_delta` · **Parent:** `node_mt_l1_floating_market` · **Layer:** 2 · **Cấp:** A2 · **Release:** v1.1 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 8 phiên, 48 slide, 66 mục từ mới. Giáo trình chính.
- **Outcome:** Hỏi giá, thời gian và xác nhận dịch vụ đi xuồng.
- **Ngữ pháp/đích chức năng:** Phó từ thời gian (đã/đang/sắp). **Ngữ âm:** Nhận diện biến thể hỏi/ngã ở nhiều giọng Nam, không yêu cầu đối lập giống giọng Bắc.
- **Từ/cụm mẫu:** thuê; chuyến; bến; xuất phát; lượt; cập bến; sắp; trở về.
- **Câu hoặc hội thoại mồi:** Minh — “Anh đón tụi em ở bến nào vậy?” · Sơn — “Bến cạnh chợ. Tám giờ anh đón nhé.”
- **Kiểm tra:** Đọc lịch và nghe xác nhận chuyến. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Đặt phương tiện khác theo thông tin mới.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_mekong_boat` · Bến xuồng miền Tây. Hai người xác nhận điểm hẹn trên sơ đồ trước khi lên xuồng. Đạo cụ dự kiến gồm Xuồng ba lá, Bản đồ, Đồng hồ, Lịch, Mái chèo.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Loại phương tiện | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Sơn · anh – em | Xuồng ba lá | 8 |
| P002 | Loại phương tiện | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Sơn · anh – em | Xuồng ba lá | 8 |
| P003 | Điểm đón và đích đến | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Sơn · anh – em | Bản đồ | 8 |
| P004 | Điểm đón và đích đến | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Sơn · anh – em | Bản đồ | 9 |
| P005 | Thời gian và giá | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Sơn · anh – em | Đồng hồ | 8 |
| P006 | Thời gian và giá | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Sơn · anh – em | Đồng hồ | 8 |
| P007 | Chốt lịch, hỏi lại | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Sơn · anh – em | Lịch | 8 |
| P008 | Chốt lịch, hỏi lại | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Sơn · anh – em | Lịch | 9 |

### 19. Lò kẹo dừa Bến Tre

- **ID:** `node_mt_l3_coconut_candy` · **Arc:** `arc_mekong_delta` · **Parent:** `node_mt_l2_tropical_fruits` · **Layer:** 3 · **Cấp:** B1 · **Release:** v1.1 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 12 phiên, 72 slide, 96 mục từ mới. Giáo trình chính.
- **Outcome:** Kể quy trình làm kẹo dừa bằng quan hệ nguyên nhân–kết quả.
- **Ngữ pháp/đích chức năng:** Liên từ nguyên nhân-kết quả (vì/nên). **Ngữ âm:** Shadowing hội thoại tốc độ vừa.
- **Từ/cụm mẫu:** nước cốt dừa; mạch nha; sên; cô đặc; khuôn; cắt; gói; dẻo.
- **Câu hoặc hội thoại mồi:** Minh — “Cô ơi, phần trắng này gọi là gì ạ?” · Hạnh — “Ở đây cô gọi là cơm dừa. Cháu nhìn mẫu đã nạo bên cạnh nhé.”
- **Kiểm tra:** Nối nguyên nhân với hệ quả theo đoạn kể. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Nêu lý do một bước trong quy trình làm phở.
- **Node con hiện có:** `node_mt_l4_flood_season`.
- **Dàn cảnh 3D:** `scene_coconut_workshop` · Lò kẹo Bến Tre. Minh hỏi, Hạnh chỉ lần lượt miếng cơm dừa, dừa nạo và ca nước cốt. Đạo cụ dự kiến gồm Mẫu dừa, Chảo sên kẹo, Hộp kẹo, Cân.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Nguyên liệu | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – cháu | Mẫu dừa | 8 |
| P002 | Nguyên liệu | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – cháu | Mẫu dừa | 8 |
| P003 | Nguyên liệu | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · cô – cháu | Mẫu dừa | 8 |
| P004 | Chế biến và cô đặc | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – cháu | Chảo sên kẹo | 8 |
| P005 | Chế biến và cô đặc | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – cháu | Chảo sên kẹo | 8 |
| P006 | Chế biến và cô đặc | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · cô – cháu | Chảo sên kẹo | 8 |
| P007 | Cắt, gói | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – cháu | Chảo sên kẹo | 8 |
| P008 | Cắt, gói | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – cháu | Chảo sên kẹo | 8 |
| P009 | Cắt, gói | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · cô – cháu | Hộp kẹo | 8 |
| P010 | Chất lượng và giải thích | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – cháu | Hộp kẹo | 8 |
| P011 | Chất lượng và giải thích | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – cháu | Hộp kẹo | 8 |
| P012 | Chất lượng và giải thích | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · cô – cháu | Hộp kẹo | 8 |

### 20. Mùa nước nổi & Đời sống sông nước

- **ID:** `node_mt_l4_flood_season` · **Arc:** `arc_mekong_delta` · **Parent:** `node_mt_l3_coconut_candy` · **Layer:** 4 · **Cấp:** B2 · **Release:** v1.1 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 16 phiên, 96 slide, 125 mục từ mới. Giáo trình chính.
- **Outcome:** Trình bày hai mặt của mùa nước nổi dựa trên lời kể.
- **Ngữ pháp/đích chức năng:** Câu phức nhượng bộ (mặc dù... nhưng). **Ngữ âm:** Nghe hiểu giọng nông dân Nam Bộ.
- **Từ/cụm mẫu:** mực nước; ngập; phù sa; sinh kế; thích ứng; mùa vụ; thuận lợi; bất tiện.
- **Câu hoặc hội thoại mồi:** Hạnh — “Sáng nay sân nhà cô ngập mà trước nhà dì Út vẫn khô.” · Minh — “Cháu sẽ ghi rõ từng địa điểm để người đọc khỏi hiểu là cả xóm đều ngập.”
- **Kiểm tra:** Nghe hai ý kiến và ghi rõ điểm giống/khác. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Lập luận cân bằng về một biến đổi theo mùa.
- **Node con hiện có:** `node_sp_l3_phuquoc_eco`.
- **Dàn cảnh 3D:** `scene_flood_story` · Hiên nhà mùa nước nổi. Hạnh kể theo hai ảnh chụp cùng ngày ở hai vị trí khác nhau. Đạo cụ dự kiến gồm Thước mực nước, Ghe, Ảnh đối chiếu.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Cảnh quan mùa nước | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – cháu | Thước mực nước | 7 |
| P002 | Cảnh quan mùa nước | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – cháu | Thước mực nước | 8 |
| P003 | Cảnh quan mùa nước | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · cô – cháu | Thước mực nước | 8 |
| P004 | Cảnh quan mùa nước | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Hạnh · Minh · cô – cháu | Thước mực nước | 8 |
| P005 | Sinh hoạt và sinh kế | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – cháu | Ghe | 8 |
| P006 | Sinh hoạt và sinh kế | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – cháu | Ghe | 7 |
| P007 | Sinh hoạt và sinh kế | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · cô – cháu | Ghe | 8 |
| P008 | Sinh hoạt và sinh kế | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Hạnh · Minh · cô – cháu | Ghe | 8 |
| P009 | Khó khăn và thích ứng | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – cháu | Thước mực nước | 8 |
| P010 | Khó khăn và thích ứng | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – cháu | Thước mực nước | 8 |
| P011 | Khó khăn và thích ứng | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · cô – cháu | Thước mực nước | 7 |
| P012 | Khó khăn và thích ứng | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Hạnh · Minh · cô – cháu | Thước mực nước | 8 |
| P013 | Đối chiếu trải nghiệm | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · cô – cháu | Ảnh đối chiếu | 8 |
| P014 | Đối chiếu trải nghiệm | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · cô – cháu | Ảnh đối chiếu | 8 |
| P015 | Đối chiếu trải nghiệm | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · cô – cháu | Ảnh đối chiếu | 8 |
| P016 | Đối chiếu trải nghiệm | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Hạnh · Minh · cô – cháu | Ảnh đối chiếu | 8 |

### 21. Hải Phòng - Hạ Long: Đặt vé tàu

- **ID:** `node_hl_l1_harbor_checkin` · **Arc:** `arc_halong_bay` · **Parent:** Không · **Layer:** 1 · **Cấp:** A2 · **Release:** v1.1 · **Tier:** FREE · **Ngưỡng node:** 75%.
- **Quy mô:** 8 phiên, 48 slide, 66 mục từ mới. Giáo trình chính.
- **Outcome:** Đặt vé tàu và xác nhận giờ, số người, điểm khởi hành.
- **Ngữ pháp/đích chức năng:** Số giờ, ngày tháng, đặt chỗ. **Ngữ âm:** Phát âm chuẩn phụ âm l / n.
- **Từ/cụm mẫu:** vé; tàu; khởi hành; hành khách; đặt chỗ; giờ; bến cảng; quầy vé.
- **Câu hoặc hội thoại mồi:** Minh — “Tôi mua một vé một chiều đi Hạ Long.” · Vy — “Anh đi chuyến mấy giờ ạ?”
- **Kiểm tra:** Chọn chuyến đúng lịch từ thông báo. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Thay ngày, số người và xác nhận thông tin.
- **Node con hiện có:** `node_hl_l2_seafood_market`, `node_hl_l2_kayaking_safety`.
- **Dàn cảnh 3D:** `scene_halong_ticket` · Quầy vé tàu Hải Phòng. Vy đưa vé mẫu để Minh đối chiếu với bảng giờ. Đạo cụ dự kiến gồm Vé hoặc số thứ tự, Đồng hồ, Bảng giá, Bản đồ.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Bến tàu và loại vé | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · nhân viên gọi khách là anh | Vé hoặc số thứ tự | 8 |
| P002 | Bến tàu và loại vé | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · nhân viên gọi khách là anh | Vé hoặc số thứ tự | 8 |
| P003 | Ngày giờ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · nhân viên gọi khách là anh | Đồng hồ | 8 |
| P004 | Ngày giờ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · nhân viên gọi khách là anh | Đồng hồ | 9 |
| P005 | Số khách và giá | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · nhân viên gọi khách là anh | Bảng giá | 8 |
| P006 | Số khách và giá | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · nhân viên gọi khách là anh | Bảng giá | 8 |
| P007 | Xác nhận đặt chỗ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · nhân viên gọi khách là anh | Vé hoặc số thứ tự | 8 |
| P008 | Xác nhận đặt chỗ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · nhân viên gọi khách là anh | Vé hoặc số thứ tự | 9 |

### 22. Chọn hải sản tươi sống

- **ID:** `node_hl_l2_seafood_market` · **Arc:** `arc_halong_bay` · **Parent:** `node_hl_l1_harbor_checkin` · **Layer:** 2 · **Cấp:** A2 · **Release:** v1.1 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 8 phiên, 48 slide, 66 mục từ mới. Giáo trình chính.
- **Outcome:** Hỏi loại hải sản, lượng ước chừng và giá theo đơn vị.
- **Ngữ pháp/đích chức năng:** Từ chỉ số lượng ước lượng (khoảng/tầm). **Ngữ âm:** Thanh điệu tổ hợp số đếm.
- **Từ/cụm mẫu:** hải sản; tôm; cua; mực; khoảng; tầm; hấp; nướng.
- **Câu hoặc hội thoại mồi:** Minh — “Chị ơi, ghẹ xanh bao nhiêu một ký?” · Vy — “Em xem giá trên bảng nhé. Chị cân cho em xem trước.”
- **Kiểm tra:** Nghe lựa chọn lượng/giá và đọc bảng giá. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Đặt mua với ngân sách giả định và xác nhận.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_seafood_market` · Chợ hải sản Hạ Long. Vy nhấc giỏ lên cân, Minh đọc giá theo ký. Đạo cụ dự kiến gồm Giỏ hải sản, Cân, Bảng giá, Tiền mẫu 50 nghìn.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Tên hải sản | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · chị – em | Giỏ hải sản | 8 |
| P002 | Tên hải sản | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · chị – em | Giỏ hải sản | 8 |
| P003 | Cân và khoảng lượng | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · chị – em | Cân | 8 |
| P004 | Cân và khoảng lượng | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · chị – em | Cân | 9 |
| P005 | Tươi sống và chế biến | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · chị – em | Giỏ hải sản | 8 |
| P006 | Tươi sống và chế biến | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · chị – em | Giỏ hải sản | 8 |
| P007 | So sánh giá | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · chị – em | Bảng giá | 8 |
| P008 | So sánh giá | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · chị – em | Bảng giá | 9 |

### 23. Chèo kayak & Quy tắc an toàn

- **ID:** `node_hl_l2_kayaking_safety` · **Arc:** `arc_halong_bay` · **Parent:** `node_hl_l1_harbor_checkin` · **Layer:** 2 · **Cấp:** B1 · **Release:** v1.1 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 12 phiên, 72 slide, 96 mục từ mới. Giáo trình chính.
- **Outcome:** Hiểu và diễn đạt lại chỉ dẫn an toàn đơn giản trên biển báo mẫu.
- **Ngữ pháp/đích chức năng:** Động từ khuyết thiếu (cần/phải/nên). **Ngữ âm:** Đọc hiểu biển báo hướng dẫn.
- **Từ/cụm mẫu:** áo phao; mái chèo; biển báo; hướng dẫn; khu vực; cấm; cần; phải.
- **Câu hoặc hội thoại mồi:** Vy — “Em đọc lại yêu cầu trên biển ở bến nhé.” · Minh — “Dạ, trên biển ghi phải mặc áo phao trước khi xuống thuyền.”
- **Kiểm tra:** Chọn quy tắc đúng theo biển báo bài học. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Diễn đạt lại quy định địa điểm khác; không thay hướng dẫn thực tế.
- **Node con hiện có:** `node_hl_l3_pearl_farm`.
- **Dàn cảnh 3D:** `scene_kayak_dock` · Bến tập kayak. Đặt biển nội quy cạnh giá áo phao và mái chèo, chỉ diễn tập trên bờ. Đạo cụ dự kiến gồm Biển hướng dẫn, Áo phao, Mái chèo, Xuồng ba lá.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Đọc biển báo | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Biển hướng dẫn | 8 |
| P002 | Đọc biển báo | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Biển hướng dẫn | 8 |
| P003 | Đọc biển báo | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · chị – em | Biển hướng dẫn | 8 |
| P004 | Cần/phải/nên | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Áo phao | 8 |
| P005 | Cần/phải/nên | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Áo phao | 8 |
| P006 | Cần/phải/nên | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · chị – em | Áo phao | 8 |
| P007 | Hỏi lại hướng dẫn | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Mái chèo | 8 |
| P008 | Hỏi lại hướng dẫn | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Mái chèo | 8 |
| P009 | Hỏi lại hướng dẫn | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · chị – em | Mái chèo | 8 |
| P010 | Tóm tắt quy tắc có sẵn | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Biển hướng dẫn | 8 |
| P011 | Tóm tắt quy tắc có sẵn | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Biển hướng dẫn | 8 |
| P012 | Tóm tắt quy tắc có sẵn | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · chị – em | Biển hướng dẫn | 8 |

### 24. Làng chài & Nuôi cấy ngọc trai

- **ID:** `node_hl_l3_pearl_farm` · **Arc:** `arc_halong_bay` · **Parent:** `node_hl_l2_kayaking_safety` · **Layer:** 3 · **Cấp:** B1 · **Release:** v1.1 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 13 phiên, 78 slide, 104 mục từ mới. Giáo trình chính.
- **Outcome:** Hiểu lời thuyết minh quy trình và kể trải nghiệm đi tham quan.
- **Ngữ pháp/đích chức năng:** Cấu trúc trải nghiệm (đã từng/chưa từng). **Ngữ âm:** Nghe hiểu thuyết minh quy trình.
- **Từ/cụm mẫu:** ngọc trai; con trai; nuôi cấy; lớp ngọc; thu hoạch; phân loại; đã từng; trải nghiệm.
- **Câu hoặc hội thoại mồi:** Vy — “Em từng xem viên ngọc này dưới đèn chưa?” · Minh — “Em mới xem ngoài trời. Chị cho em nhìn lại dưới đèn được không?”
- **Kiểm tra:** Xếp công đoạn theo bài nghe và hỏi về trải nghiệm. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Kể một lần tham quan làng nghề khác.
- **Node con hiện có:** `node_hl_l4_karst_geology`.
- **Dàn cảnh 3D:** `scene_pearl_display` · Tủ trưng bày ngọc trai. Vy điều chỉnh đèn để so hai mẫu dưới cùng nguồn sáng. Đạo cụ dự kiến gồm Mẫu vỏ trai, Thẻ quy trình, Mẫu ngọc trai, Ảnh đối chiếu.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Từ ngữ nuôi cấy | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Mẫu vỏ trai | 8 |
| P002 | Từ ngữ nuôi cấy | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Mẫu vỏ trai | 8 |
| P003 | Từ ngữ nuôi cấy | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · chị – em | Mẫu vỏ trai | 8 |
| P004 | Từ ngữ nuôi cấy | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Vy · Minh · chị – em | Mẫu vỏ trai | 8 |
| P005 | Trình tự sản xuất | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Thẻ quy trình | 8 |
| P006 | Trình tự sản xuất | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Thẻ quy trình | 8 |
| P007 | Trình tự sản xuất | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · chị – em | Thẻ quy trình | 8 |
| P008 | Đã từng/chưa từng | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Mẫu ngọc trai | 8 |
| P009 | Đã từng/chưa từng | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Mẫu ngọc trai | 8 |
| P010 | Đã từng/chưa từng | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · chị – em | Mẫu ngọc trai | 8 |
| P011 | Kể trải nghiệm và hỏi lại | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Mẫu ngọc trai | 8 |
| P012 | Kể trải nghiệm và hỏi lại | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Mẫu ngọc trai | 8 |
| P013 | Kể trải nghiệm và hỏi lại | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · chị – em | Mẫu ngọc trai | 8 |

### 25. Truyền thuyết & Địa chất Vịnh Hạ Long

- **ID:** `node_hl_l4_karst_geology` · **Arc:** `arc_halong_bay` · **Parent:** `node_hl_l3_pearl_farm` · **Layer:** 4 · **Cấp:** B2 · **Release:** v1.1 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 16 phiên, 96 slide, 124 mục từ mới. Giáo trình chính.
- **Outcome:** Phân biệt truyền thuyết với giải thích dựa trên thông tin bài học.
- **Ngữ pháp/đích chức năng:** Câu trần thuật lịch sử & truyền thuyết. **Ngữ âm:** Từ vựng mô tả thiên nhiên hùng vĩ.
- **Từ/cụm mẫu:** đá vôi; hang động; vịnh; xói mòn; địa hình; truyền thuyết; giả thuyết; cảnh quan.
- **Câu hoặc hội thoại mồi:** Vy — “Em đang dựa vào hình nào để giải thích địa tầng?” · Minh — “Em dùng mặt cắt. Ảnh chỉ cho thấy phần nhìn được từ mặt nước.”
- **Kiểm tra:** Phân loại dữ kiện, truyền thuyết và suy luận. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Tóm tắt cả hai cách kể mà không đánh đồng.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_karst_gallery` · Phòng trưng bày vịnh Hạ Long. Đặt ảnh cảnh quan, thẻ truyền thuyết và mặt cắt ở ba vị trí. Đạo cụ dự kiến gồm Ảnh đối chiếu, Thẻ tư liệu, Mô hình địa tầng, Bản đồ.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Địa hình và cảnh quan | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Ảnh đối chiếu | 7 |
| P002 | Địa hình và cảnh quan | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Ảnh đối chiếu | 8 |
| P003 | Địa hình và cảnh quan | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · chị – em | Ảnh đối chiếu | 8 |
| P004 | Địa hình và cảnh quan | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Vy · Minh · chị – em | Ảnh đối chiếu | 8 |
| P005 | Truyền thuyết | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Thẻ tư liệu | 7 |
| P006 | Truyền thuyết | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Thẻ tư liệu | 8 |
| P007 | Truyền thuyết | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · chị – em | Thẻ tư liệu | 8 |
| P008 | Truyền thuyết | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Vy · Minh · chị – em | Thẻ tư liệu | 8 |
| P009 | Mô tả thông tin địa chất | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Mô hình địa tầng | 7 |
| P010 | Mô tả thông tin địa chất | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Mô hình địa tầng | 8 |
| P011 | Mô tả thông tin địa chất | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · chị – em | Mô hình địa tầng | 8 |
| P012 | Mô tả thông tin địa chất | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Vy · Minh · chị – em | Mô hình địa tầng | 8 |
| P013 | So sánh cách lý giải | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · chị – em | Mô hình địa tầng | 7 |
| P014 | So sánh cách lý giải | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · chị – em | Mô hình địa tầng | 8 |
| P015 | So sánh cách lý giải | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · chị – em | Mô hình địa tầng | 8 |
| P016 | So sánh cách lý giải | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Vy · Minh · chị – em | Mô hình địa tầng | 8 |

### 26. Đời sống đô thị: Đi khám bệnh & Nhà thuốc

- **ID:** `node_sg_l2_clinic_visit` · **Arc:** `arc_urban_living` · **Parent:** Không · **Layer:** 1 · **Cấp:** B1 · **Release:** v1.1 · **Tier:** FREE · **Ngưỡng node:** 75%.
- **Quy mô:** 13 phiên, 78 slide, 104 mục từ mới. Giáo trình chính.
- **Outcome:** Mô tả triệu chứng, thời điểm và yêu cầu được giải thích bằng ngôn ngữ đơn giản.
- **Ngữ pháp/đích chức năng:** Diễn đạt triệu chứng (bị đau, sốt). **Ngữ âm:** Phát âm rõ ràng khi mô tả bệnh.
- **Từ/cụm mẫu:** đau; sốt; ho; chóng mặt; triệu chứng; khám; nhà thuốc; dị ứng.
- **Câu hoặc hội thoại mồi:** Minh — “Chị ơi, em đăng ký khám ở đâu ạ?” · Vy — “Em đến quầy bên trái, lấy số rồi điền phiếu nhé.”
- **Kiểm tra:** Nghe câu hỏi và chọn thông tin người bệnh đã cung cấp. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Đóng vai hỏi lại thông tin; không đưa chẩn đoán hay liều thuốc.
- **Node con hiện có:** `node_sg_l3_rent_apartment`.
- **Dàn cảnh 3D:** `scene_clinic` · Phòng khám mô phỏng. Minh theo biển chỉ dẫn từ quầy tiếp nhận tới phòng khám và quầy thuốc. Đạo cụ dự kiến gồm Biển hướng dẫn, Phiếu mẫu, Sơ đồ cơ thể, Vé hoặc số thứ tự.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Bộ phận cơ thể | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · nhân viên – khách đến khám | Biển hướng dẫn | 8 |
| P002 | Bộ phận cơ thể | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · nhân viên – khách đến khám | Phiếu mẫu | 8 |
| P003 | Bộ phận cơ thể | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Vy · nhân viên – khách đến khám | Phiếu mẫu | 8 |
| P004 | Bộ phận cơ thể | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Minh · Vy · nhân viên – khách đến khám | Sơ đồ cơ thể | 8 |
| P005 | Triệu chứng và thời điểm | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Sơn · nhân viên – khách đến khám | Sơ đồ cơ thể | 8 |
| P006 | Triệu chứng và thời điểm | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Sơn · nhân viên – khách đến khám | Sơ đồ cơ thể | 8 |
| P007 | Triệu chứng và thời điểm | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Sơn · nhân viên – khách đến khám | Sơ đồ cơ thể | 8 |
| P008 | Đăng ký khám | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · nhân viên – khách đến khám | Vé hoặc số thứ tự | 8 |
| P009 | Đăng ký khám | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · nhân viên – khách đến khám | Phiếu mẫu | 8 |
| P010 | Đăng ký khám | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Vy · nhân viên – khách đến khám | Phiếu mẫu | 8 |
| P011 | Hỏi lại thông tin được cung cấp | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · nhân viên – khách đến khám | Phiếu mẫu | 8 |
| P012 | Hỏi lại thông tin được cung cấp | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · nhân viên – khách đến khám | Phiếu mẫu | 8 |
| P013 | Hỏi lại thông tin được cung cấp | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · nhân viên – khách đến khám | Phiếu mẫu | 8 |

### 27. Thuê căn hộ & Đọc điều khoản cơ bản

- **ID:** `node_sg_l3_rent_apartment` · **Arc:** `arc_urban_living` · **Parent:** `node_sg_l2_clinic_visit` · **Layer:** 3 · **Cấp:** B1 · **Release:** v1.1 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 14 phiên, 84 slide, 112 mục từ mới. Giáo trình chính.
- **Outcome:** Trao đổi điều kiện thuê và tóm tắt một hợp đồng mẫu giản lược.
- **Ngữ pháp/đích chức năng:** Câu điều kiện & đàm phán tiền cọc. **Ngữ âm:** Từ vựng hợp đồng & tiện ích.
- **Từ/cụm mẫu:** căn hộ; tiền cọc; hợp đồng; tiện ích; kỳ hạn; chủ nhà; gia hạn; bàn giao.
- **Câu hoặc hội thoại mồi:** Minh — “Nếu em trả nhà sớm thì tiền cọc được tính thế nào ạ?” · Hạnh — “Mình xem lại điều khoản báo trước trên bản mẫu nhé.”
- **Kiểm tra:** Tìm thông tin trong hợp đồng hư cấu và hỏi lại. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** So sánh hai mẫu thuê, không suy diễn pháp luật hiện hành.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_rental` · Bàn xem nhà. Người thuê đối chiếu tin đăng, sơ đồ căn hộ và hợp đồng mẫu. Đạo cụ dự kiến gồm Sơ đồ căn hộ, Điện thoại, Lịch, Bảng giá, Hóa đơn, Sổ ghi chép, Ảnh đối chiếu, Hợp đồng mẫu.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Loại nhà và tiện ích | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · chị – em | Sơ đồ căn hộ | 8 |
| P002 | Loại nhà và tiện ích | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · chị – em | Điện thoại | 8 |
| P003 | Loại nhà và tiện ích | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · chị – em | Lịch | 8 |
| P004 | Loại nhà và tiện ích | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Minh · Hạnh · chị – em | Bảng giá | 8 |
| P005 | Giá, cọc và thời hạn | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · chị – em | Hóa đơn | 8 |
| P006 | Giá, cọc và thời hạn | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · chị – em | Hóa đơn | 8 |
| P007 | Giá, cọc và thời hạn | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · chị – em | Sổ ghi chép | 8 |
| P008 | Điều kiện giả định | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · chị – em | Ảnh đối chiếu | 8 |
| P009 | Điều kiện giả định | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · chị – em | Sơ đồ căn hộ | 8 |
| P010 | Điều kiện giả định | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · chị – em | Sổ ghi chép | 8 |
| P011 | Điều kiện giả định | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Minh · Hạnh · chị – em | Sơ đồ căn hộ | 8 |
| P012 | Hỏi và xác nhận điều khoản | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · chị – em | Sơ đồ căn hộ | 8 |
| P013 | Hỏi và xác nhận điều khoản | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · chị – em | Ảnh đối chiếu | 8 |
| P014 | Hỏi và xác nhận điều khoản | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · chị – em | Điện thoại | 8 |

### 28. Công sở TP.HCM: Văn hóa giao tiếp & Kính ngữ

- **ID:** `node_biz_l1_office_etiquette` · **Arc:** `arc_business_vietnam` · **Parent:** Không · **Layer:** 1 · **Cấp:** B2 · **Release:** v2.0 · **Tier:** FREE · **Ngưỡng node:** 75%.
- **Quy mô:** 15 phiên, 90 slide, 117 mục từ mới. Giáo trình chính.
- **Outcome:** Điều chỉnh lời nói theo quan hệ công sở và mức trang trọng.
- **Ngữ pháp/đích chức năng:** Tiểu từ tình thái (ạ, nhé, nha, ừ) theo quan hệ. **Ngữ âm:** Ngữ điệu lịch sự trong cuộc họp.
- **Từ/cụm mẫu:** đồng nghiệp; quản lý; bộ phận; trao đổi; đề nghị; phiền; ạ; nhé.
- **Câu hoặc hội thoại mồi:** Minh — “Mình nhờ bạn xem lại hai con số này được không?” · Vy — “Được, bạn đánh dấu hai ô đó giúp mình nhé.”
- **Kiểm tra:** Chọn cách nói phù hợp quan hệ và tình huống. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Viết lại lời nhờ cho đồng nghiệp và quản lý.
- **Node con hiện có:** `node_biz_l2_tech_meeting`.
- **Dàn cảnh 3D:** `scene_office` · Văn phòng thiết kế TP.HCM. Minh xem thẻ tên và lịch chung khi đổi người đối thoại. Đạo cụ dự kiến gồm Thẻ tên, Bàn học, Lịch, Màn hình, Điện thoại.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Vai trò và quan hệ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · mình – bạn | Thẻ tên | 7 |
| P002 | Vai trò và quan hệ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Sơn · anh – em | Thẻ tên | 8 |
| P003 | Vai trò và quan hệ | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Vy · mình – bạn | Thẻ tên | 8 |
| P004 | Vai trò và quan hệ | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Minh · Vy · mình – bạn | Thẻ tên | 8 |
| P005 | Lời nhờ và đề nghị | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · mình – bạn | Bàn học | 8 |
| P006 | Lời nhờ và đề nghị | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Sơn · anh – em | Bàn học | 7 |
| P007 | Lời nhờ và đề nghị | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Vy · mình – bạn | Bàn học | 8 |
| P008 | Lời nhờ và đề nghị | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Minh · Hạnh · chị – em | Bàn học | 8 |
| P009 | Phản hồi, từ chối lịch sự | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · chị – em | Lịch | 8 |
| P010 | Phản hồi, từ chối lịch sự | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Sơn · anh – em | Lịch | 8 |
| P011 | Phản hồi, từ chối lịch sự | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Sơn · anh – em | Lịch | 7 |
| P012 | Phản hồi, từ chối lịch sự | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Minh · Vy · mình – bạn | Lịch | 8 |
| P013 | Tin nhắn và giao tiếp họp | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Sơn · anh – em | Màn hình | 8 |
| P014 | Tin nhắn và giao tiếp họp | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Sơn · anh – em | Màn hình | 8 |
| P015 | Tin nhắn và giao tiếp họp | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Sơn · anh – em | Màn hình | 8 |

### 29. Họp dự án & Trình bày tiến độ

- **ID:** `node_biz_l2_tech_meeting` · **Arc:** `arc_business_vietnam` · **Parent:** `node_biz_l1_office_etiquette` · **Layer:** 2 · **Cấp:** C1 · **Release:** v2.0 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 12 phiên, 72 slide, 96 mục từ mới. Giáo trình chính.
- **Outcome:** Báo cáo tiến độ, nêu trở ngại và phản hồi câu hỏi trong họp dự án.
- **Ngữ pháp/đích chức năng:** Cấu trúc báo cáo & phản hồi khéo léo. **Ngữ âm:** Tốc độ nói tự nhiên nơi công sở.
- **Từ/cụm mẫu:** tiến độ; hạng mục; đầu việc; phụ thuộc; trì hoãn; phương án; bàn giao; thống nhất.
- **Câu hoặc hội thoại mồi:** Hạnh — “Việc nào đang làm chậm đợt bàn giao?” · Minh — “Nhóm em còn chờ kết quả kiểm thử. Em sẽ cập nhật bảng trước giờ họp.”
- **Kiểm tra:** Tóm tắt biên bản giả định và nêu việc tiếp theo. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Báo cáo tiến độ mới bằng giọng trang trọng.
- **Node con hiện có:** `node_biz_l3_negotiation`.
- **Dàn cảnh 3D:** `scene_tech_meeting` · Phòng họp dự án. Người quản lý và thành viên cập nhật trạng thái trên cùng một bảng việc. Đạo cụ dự kiến gồm Bảng tiến độ, Màn hình, Sổ ghi chép, Bàn học, Ghế.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Mục tiêu và tiến độ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · chị – em | Bảng tiến độ | 8 |
| P002 | Mục tiêu và tiến độ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · chị – em | Bảng tiến độ | 8 |
| P003 | Mục tiêu và tiến độ | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · chị – em | Bảng tiến độ | 8 |
| P004 | Trở ngại và nguyên nhân | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · chị – em | Màn hình | 8 |
| P005 | Trở ngại và nguyên nhân | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · chị – em | Màn hình | 8 |
| P006 | Trở ngại và nguyên nhân | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · chị – em | Màn hình | 8 |
| P007 | Đề xuất và phân công | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Vy · chị – em | Bảng tiến độ | 8 |
| P008 | Đề xuất và phân công | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · chị – em | Bảng tiến độ | 8 |
| P009 | Đề xuất và phân công | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · chị – em | Bảng tiến độ | 8 |
| P010 | Tóm tắt quyết định | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · chị – em | Sổ ghi chép | 8 |
| P011 | Tóm tắt quyết định | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · chị – em | Sổ ghi chép | 8 |
| P012 | Tóm tắt quyết định | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · chị – em | Sổ ghi chép | 8 |

### 30. Đàm phán đối tác & Ký kết

- **ID:** `node_biz_l3_negotiation` · **Arc:** `arc_business_vietnam` · **Parent:** `node_biz_l2_tech_meeting` · **Layer:** 3 · **Cấp:** C1 · **Release:** v2.0 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 13 phiên, 78 slide, 103 mục từ mới. Giáo trình chính.
- **Outcome:** Trình bày lợi ích, điều kiện và phương án nhượng bộ trong đàm phán giả định.
- **Ngữ pháp/đích chức năng:** Câu điều kiện nâng cao & nhượng bộ. **Ngữ âm:** Nhịp và trọng tâm thông tin khi thương lượng.
- **Từ/cụm mẫu:** đàm phán; đối tác; điều kiện; nhượng bộ; ràng buộc; cam kết; phương án; thỏa thuận.
- **Câu hoặc hội thoại mồi:** Hạnh — “Nếu chúng tôi nhận hàng thành hai đợt, quý công ty có thể giữ giá cũ không?” · Sơn — “Chúng tôi có thể giữ giá nếu hai bên chốt lịch giao ngay hôm nay.”
- **Kiểm tra:** Đối chiếu hai đề xuất và diễn giải điều kiện. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Đổi điều khoản giả định, giữ lời phản hồi lịch sự.
- **Node con hiện có:** `node_biz_l4_startup_pitch`.
- **Dàn cảnh 3D:** `scene_negotiation` · Bàn đàm phán. Thẻ bên mua và bên bán theo vai từng phiên, hai bản điều khoản đặt song song. Đạo cụ dự kiến gồm Hợp đồng mẫu, Bảng giá, Sổ ghi chép, Bàn.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Lợi ích và ràng buộc | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Sơn · chúng tôi – quý công ty | Hợp đồng mẫu | 7 |
| P002 | Lợi ích và ràng buộc | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Sơn · chúng tôi – quý công ty | Hợp đồng mẫu | 8 |
| P003 | Lợi ích và ràng buộc | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Sơn · Hạnh · chúng tôi – quý công ty | Hợp đồng mẫu | 8 |
| P004 | Lợi ích và ràng buộc | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Hạnh · Sơn · chúng tôi – quý công ty | Hợp đồng mẫu | 8 |
| P005 | Điều kiện và đánh đổi | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Sơn · chúng tôi – quý công ty | Bảng giá | 8 |
| P006 | Điều kiện và đánh đổi | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Hạnh · chúng tôi – quý công ty | Bảng giá | 8 |
| P007 | Điều kiện và đánh đổi | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Sơn · Hạnh · chúng tôi – quý công ty | Bảng giá | 8 |
| P008 | Nhượng bộ và phản hồi | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Hạnh · chúng tôi – quý công ty | Sổ ghi chép | 8 |
| P009 | Nhượng bộ và phản hồi | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Sơn · chúng tôi – quý công ty | Sổ ghi chép | 8 |
| P010 | Nhượng bộ và phản hồi | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Sơn · chúng tôi – quý công ty | Sổ ghi chép | 8 |
| P011 | Chốt điểm thống nhất | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Sơn · chúng tôi – quý công ty | Hợp đồng mẫu | 8 |
| P012 | Chốt điểm thống nhất | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Hạnh · chúng tôi – quý công ty | Hợp đồng mẫu | 8 |
| P013 | Chốt điểm thống nhất | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Sơn · chúng tôi – quý công ty | Hợp đồng mẫu | 8 |

### 31. Thuyết trình gọi vốn & Hệ sinh thái Việt Nam

- **ID:** `node_biz_l4_startup_pitch` · **Arc:** `arc_business_vietnam` · **Parent:** `node_biz_l3_negotiation` · **Layer:** 4 · **Cấp:** C1 · **Release:** v2.0 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 13 phiên, 78 slide, 103 mục từ mới. Giáo trình chính.
- **Outcome:** Trình bày một đề xuất kinh doanh giả định có lập luận và trả lời phản biện.
- **Ngữ pháp/đích chức năng:** Lập luận số liệu & cấu trúc song song. **Ngữ âm:** Phản xạ hỏi đáp (Q&A) chuyên sâu.
- **Từ/cụm mẫu:** giải pháp; khách hàng; thị trường; doanh thu; giả định; lợi thế; rủi ro; dự báo.
- **Câu hoặc hội thoại mồi:** Minh — “Tôi ghi nhận lượt đăng ký tăng. Chị thấy dữ liệu này đủ để kết luận khách hàng sẽ trả phí chưa?” · Hạnh — “Chưa đủ. Cần đối chiếu thêm số người thực sự thanh toán và quay lại.”
- **Kiểm tra:** Phân biệt số liệu giả định và kết luận, soạn câu trả lời. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Trình bày một dự án khác; không đưa khuyến nghị đầu tư.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_pitch` · Phòng trình bày dự án thư viện. Tách số liệu giả định, dự báo và câu hỏi phản biện trên màn hình. Đạo cụ dự kiến gồm Màn hình, Biểu đồ, Sổ ghi chép, Bàn học.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Vấn đề và giải pháp | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · tôi – anh hoặc chị theo vai | Màn hình | 7 |
| P002 | Vấn đề và giải pháp | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · tôi – anh hoặc chị theo vai | Màn hình | 8 |
| P003 | Vấn đề và giải pháp | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · tôi – anh hoặc chị theo vai | Màn hình | 8 |
| P004 | Vấn đề và giải pháp | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Minh · Hạnh · tôi – anh hoặc chị theo vai | Màn hình | 8 |
| P005 | Mô hình và số liệu mẫu | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · tôi – anh hoặc chị theo vai | Biểu đồ | 8 |
| P006 | Mô hình và số liệu mẫu | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · tôi – anh hoặc chị theo vai | Biểu đồ | 8 |
| P007 | Mô hình và số liệu mẫu | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · tôi – anh hoặc chị theo vai | Biểu đồ | 8 |
| P008 | Lợi thế và rủi ro | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · tôi – anh hoặc chị theo vai | Biểu đồ | 8 |
| P009 | Lợi thế và rủi ro | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · tôi – anh hoặc chị theo vai | Biểu đồ | 8 |
| P010 | Lợi thế và rủi ro | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · tôi – anh hoặc chị theo vai | Biểu đồ | 8 |
| P011 | Hỏi đáp và kết luận | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Hạnh · tôi – anh hoặc chị theo vai | Sổ ghi chép | 8 |
| P012 | Hỏi đáp và kết luận | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · tôi – anh hoặc chị theo vai | Sổ ghi chép | 8 |
| P013 | Hỏi đáp và kết luận | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Hạnh · tôi – anh hoặc chị theo vai | Sổ ghi chép | 8 |

### 32. Tết Nguyên Đán & Phong tục gia đình

- **ID:** `node_cul_l1_tet_holiday` · **Arc:** `arc_culture_literature` · **Parent:** Không · **Layer:** 1 · **Cấp:** B2 · **Release:** v2.0 · **Tier:** FREE · **Ngưỡng node:** 75%.
- **Quy mô:** 15 phiên, 90 slide, 117 mục từ mới. Giáo trình chính.
- **Outcome:** Giải thích lời chúc và cách lựa chọn xưng hô trong bối cảnh Tết cụ thể.
- **Ngữ pháp/đích chức năng:** Lời chúc Tết & câu đối cơ bản. **Ngữ âm:** Nhận diện từ Hán-Việt thông dụng.
- **Từ/cụm mẫu:** Tết; giao thừa; lì xì; sum họp; chúc; năm mới; phong tục; trang trọng.
- **Câu hoặc hội thoại mồi:** Minh — “Mình hẹn nhau vào Tết nào nhỉ?” · Vy — “Mình xem lại lịch nhé, thiệp này ghi Tết âm lịch.”
- **Kiểm tra:** Chọn lời chúc phù hợp người nhận và giải thích. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Viết lời chúc khác cho bạn hoặc đồng nghiệp.
- **Node con hiện có:** `node_cul_l2_proverbs_idioms`.
- **Dàn cảnh 3D:** `scene_tet_home` · Phòng khách ngày Tết. Mỗi phiên là một tình huống gia đình riêng, đổi người theo thế hệ. Đạo cụ dự kiến gồm Lịch, Thiệp chúc Tết, Ảnh gia đình, Mâm ngũ quả, Ảnh đối chiếu.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Tết và lịch sinh hoạt | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · mình – bạn | Lịch | 7 |
| P002 | Tết và lịch sinh hoạt | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Nhi · Vy · chị – em | Lịch | 8 |
| P003 | Tết và lịch sinh hoạt | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Nhi · Liên · bà – cháu | Lịch | 8 |
| P004 | Tết và lịch sinh hoạt | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Khôi · Hạnh · cô – cháu | Lịch | 8 |
| P005 | Lời chúc | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · mình – bạn | Thiệp chúc Tết | 8 |
| P006 | Lời chúc | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Nhi · Hạnh · Mi · mẹ – con · Thoại phụ tùy chọn Mi — “Mẹ ơi, con chúc bà nhé?” Hạnh — “Ừ, con chúc bà mạnh khỏe nhé.” | Thiệp chúc Tết | 7 |
| P007 | Lời chúc | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Khôi · Vy · chị – em | Thiệp chúc Tết | 8 |
| P008 | Lời chúc | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Nhi · Hạnh · Bin · cô – em · Thoại phụ tùy chọn Bin — “Cháu chào cô ạ!” Hạnh — “Cô chào cháu. Chúc cháu hay ăn chóng lớn nhé!” | Thiệp chúc Tết | 8 |
| P009 | Quan hệ gia đình | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Khôi · Hạnh · bác – cháu | Ảnh gia đình | 8 |
| P010 | Quan hệ gia đình | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Hạnh · dì – con | Ảnh gia đình | 8 |
| P011 | Quan hệ gia đình | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Phúc · Liên · tớ – cậu, hai bạn lớn tuổi | Mâm ngũ quả | 7 |
| P012 | Quan hệ gia đình | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Nhi · Nam · tớ – cậu | Ảnh gia đình | 8 |
| P013 | So sánh phong tục có điều kiện | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · đồng nghiệp | Mâm ngũ quả | 8 |
| P014 | So sánh phong tục có điều kiện | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Hạnh · hai người quen | Mâm ngũ quả | 8 |
| P015 | So sánh phong tục có điều kiện | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Vy · bạn bè | Mâm ngũ quả | 8 |

### 33. Thành ngữ 4 chữ trong giao tiếp hàng ngày

- **ID:** `node_cul_l2_proverbs_idioms` · **Arc:** `arc_culture_literature` · **Parent:** `node_cul_l1_tet_holiday` · **Layer:** 2 · **Cấp:** C1 · **Release:** v2.0 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 12 phiên, 72 slide, 96 mục từ mới. Giáo trình chính.
- **Outcome:** Giải thích ý nghĩa và chọn thành ngữ phù hợp ngữ cảnh.
- **Ngữ pháp/đích chức năng:** Nghĩa đen vs nghĩa bóng của thành ngữ. **Ngữ âm:** Nhịp điệu 2/2 trong thành ngữ.
- **Từ/cụm mẫu:** nước đến chân mới nhảy; có công mài sắt có ngày nên kim; nghĩa bóng; hàm ý; thành ngữ; tục ngữ; ngữ cảnh; kinh nghiệm.
- **Câu hoặc hội thoại mồi:** Vy — “Câu “nước đến chân mới nhảy” có hợp với cảnh sân ngập không?” · Minh — “Nếu chỉ tả nước dâng, mình sẽ dùng nghĩa đen. Thành ngữ này còn có ý phê bình.”
- **Kiểm tra:** Ghép tình huống với nghĩa và diễn giải bằng lời của mình. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** So sánh với một cách nói tương tự tiếng mẹ đẻ, nêu khác biệt.
- **Node con hiện có:** `node_cul_l3_folk_songs`.
- **Dàn cảnh 3D:** `scene_idiom_desk` · Bàn biên tập. Hai người ghép tranh tình huống với dải chữ rồi thử đổi ngữ cảnh. Đạo cụ dự kiến gồm Ảnh đối chiếu, Thẻ chữ, Thẻ tư liệu, Sổ ghi chép, Sách.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Nghĩa đen và nghĩa bóng | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · mình – bạn | Ảnh đối chiếu | 8 |
| P002 | Nghĩa đen và nghĩa bóng | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · mình – bạn | Ảnh đối chiếu | 8 |
| P003 | Nghĩa đen và nghĩa bóng | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · mình – bạn | Ảnh đối chiếu | 8 |
| P004 | Cụm cố định | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · mình – bạn | Thẻ chữ | 8 |
| P005 | Cụm cố định | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · mình – bạn | Thẻ chữ | 8 |
| P006 | Cụm cố định | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · mình – bạn | Thẻ chữ | 8 |
| P007 | Sắc thái và ngữ cảnh | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · mình – bạn | Thẻ tư liệu | 8 |
| P008 | Sắc thái và ngữ cảnh | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · mình – bạn | Thẻ tư liệu | 8 |
| P009 | Sắc thái và ngữ cảnh | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · mình – bạn | Thẻ tư liệu | 8 |
| P010 | Diễn đạt lại và đối chiếu | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · mình – bạn | Sổ ghi chép | 8 |
| P011 | Diễn đạt lại và đối chiếu | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · mình – bạn | Sổ ghi chép | 8 |
| P012 | Diễn đạt lại và đối chiếu | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · mình – bạn | Sổ ghi chép | 8 |

### 34. Ca dao tục ngữ & Thể thơ Lục bát

- **ID:** `node_cul_l3_folk_songs` · **Arc:** `arc_culture_literature` · **Parent:** `node_cul_l2_proverbs_idioms` · **Layer:** 3 · **Cấp:** C2 · **Release:** v2.0 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 26 phiên, 156 slide, 195 mục từ mới. Giáo trình chính.
- **Outcome:** Phân tích một đoạn ca dao được phép sử dụng và giải thích tác dụng nhịp, hình ảnh.
- **Ngữ pháp/đích chức năng:** Cấu trúc ẩn dụ trong ca dao. **Ngữ âm:** Thanh bằng / thanh trắc (Luật thơ).
- **Từ/cụm mẫu:** lục bát; vần; nhịp; bằng; trắc; hình ảnh; ẩn dụ; diễn cảm.
- **Câu hoặc hội thoại mồi:** Khôi — “Em đếm đủ sáu tiếng rồi. Có nhất thiết phải ngắt thành ba nhịp đều nhau không ạ?” · Liên — “Em thử đọc theo hai cách rồi xem chỗ ngắt nào làm nổi bật hình ảnh hơn.”
- **Kiểm tra:** Xác định nhịp và giải thích hai cách hiểu có dẫn chứng. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** So sánh bản diễn giải với đoạn thơ tự soạn; không phát nhạc.
- **Node con hiện có:** `node_cul_l4_kieu_literature`.
- **Dàn cảnh 3D:** `scene_verse_studio` · Góc đọc thơ. Khôi xếp từng tiếng trên thẻ, Liên gõ nhịp theo bản tự soạn. Đạo cụ dự kiến gồm Sách, Thẻ chữ, Ảnh đối chiếu, Sổ ghi chép, Bàn học, Ghế.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Nhịp lục bát | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Khôi · Liên · người đọc – người hướng dẫn | Sách | 7 |
| P002 | Nhịp lục bát | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Khôi · Liên · người đọc – người hướng dẫn | Sách | 8 |
| P003 | Nhịp lục bát | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Khôi · Liên · người đọc – người hướng dẫn | Sách | 7 |
| P004 | Nhịp lục bát | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Khôi · Liên · người đọc – người hướng dẫn | Sách | 8 |
| P005 | Nhịp lục bát | Tăng độ khó — Tăng tốc độ, giảm gợi ý hoặc tăng độ dài đúng cấp; so sánh lựa chọn. | Khôi · Liên · người đọc – người hướng dẫn | Sách | 7 |
| P006 | Nhịp lục bát | Tích hợp — Dùng kiến thức đã học để hoàn thành nhiệm vụ mới; ghi lỗi cần ôn. | Khôi · Liên · người đọc – người hướng dẫn | Sách | 8 |
| P007 | Nhịp lục bát | Củng cố — Truy xuất từ khó sau khoảng cách; kiểm tra chuyển giao bằng ngữ cảnh khác. | Khôi · Liên · người đọc – người hướng dẫn | Sách | 7 |
| P008 | Thanh bằng/trắc | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Khôi · Liên · người đọc – người hướng dẫn | Thẻ chữ | 8 |
| P009 | Thanh bằng/trắc | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Khôi · Liên · người đọc – người hướng dẫn | Thẻ chữ | 7 |
| P010 | Thanh bằng/trắc | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Khôi · Liên · người đọc – người hướng dẫn | Thẻ chữ | 8 |
| P011 | Thanh bằng/trắc | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Khôi · Liên · người đọc – người hướng dẫn | Thẻ chữ | 7 |
| P012 | Thanh bằng/trắc | Tăng độ khó — Tăng tốc độ, giảm gợi ý hoặc tăng độ dài đúng cấp; so sánh lựa chọn. | Khôi · Liên · người đọc – người hướng dẫn | Thẻ chữ | 8 |
| P013 | Thanh bằng/trắc | Tích hợp — Dùng kiến thức đã học để hoàn thành nhiệm vụ mới; ghi lỗi cần ôn. | Khôi · Liên · người đọc – người hướng dẫn | Thẻ chữ | 7 |
| P014 | Hình ảnh và ẩn dụ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Khôi · Liên · người đọc – người hướng dẫn | Ảnh đối chiếu | 8 |
| P015 | Hình ảnh và ẩn dụ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Khôi · Liên · người đọc – người hướng dẫn | Ảnh đối chiếu | 7 |
| P016 | Hình ảnh và ẩn dụ | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Khôi · Liên · người đọc – người hướng dẫn | Ảnh đối chiếu | 8 |
| P017 | Hình ảnh và ẩn dụ | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Khôi · Liên · người đọc – người hướng dẫn | Ảnh đối chiếu | 7 |
| P018 | Hình ảnh và ẩn dụ | Tăng độ khó — Tăng tốc độ, giảm gợi ý hoặc tăng độ dài đúng cấp; so sánh lựa chọn. | Khôi · Liên · người đọc – người hướng dẫn | Ảnh đối chiếu | 8 |
| P019 | Hình ảnh và ẩn dụ | Tích hợp — Dùng kiến thức đã học để hoàn thành nhiệm vụ mới; ghi lỗi cần ôn. | Khôi · Liên · người đọc – người hướng dẫn | Ảnh đối chiếu | 7 |
| P020 | Hình ảnh và ẩn dụ | Củng cố — Truy xuất từ khó sau khoảng cách; kiểm tra chuyển giao bằng ngữ cảnh khác. | Khôi · Liên · người đọc – người hướng dẫn | Ảnh đối chiếu | 8 |
| P021 | Diễn giải theo bối cảnh | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Khôi · Liên · người đọc – người hướng dẫn | Sổ ghi chép | 7 |
| P022 | Diễn giải theo bối cảnh | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Khôi · Liên · người đọc – người hướng dẫn | Sổ ghi chép | 8 |
| P023 | Diễn giải theo bối cảnh | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Khôi · Liên · người đọc – người hướng dẫn | Sổ ghi chép | 7 |
| P024 | Diễn giải theo bối cảnh | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Khôi · Liên · người đọc – người hướng dẫn | Sổ ghi chép | 8 |
| P025 | Diễn giải theo bối cảnh | Tăng độ khó — Tăng tốc độ, giảm gợi ý hoặc tăng độ dài đúng cấp; so sánh lựa chọn. | Khôi · Liên · người đọc – người hướng dẫn | Sổ ghi chép | 7 |
| P026 | Diễn giải theo bối cảnh | Tích hợp — Dùng kiến thức đã học để hoàn thành nhiệm vụ mới; ghi lỗi cần ôn. | Khôi · Liên · người đọc – người hướng dẫn | Sổ ghi chép | 8 |

### 35. Văn học cổ điển & Nghệ thuật chơi chữ

- **ID:** `node_cul_l4_kieu_literature` · **Arc:** `arc_culture_literature` · **Parent:** `node_cul_l3_folk_songs` · **Layer:** 4 · **Cấp:** C2 · **Release:** v2.0 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 27 phiên, 162 slide, 203 mục từ mới. Giáo trình chính.
- **Outcome:** Phân tích ngôn ngữ văn học cổ điển và diễn giải từ cổ theo ngữ cảnh.
- **Ngữ pháp/đích chức năng:** Từ cổ & biện pháp tu từ chơi chữ. **Ngữ âm:** Đọc diễn cảm văn bản văn học.
- **Từ/cụm mẫu:** từ cổ; điển tích; tu từ; chơi chữ; hàm súc; diễn giải; mạch văn; sắc thái.
- **Câu hoặc hội thoại mồi:** Khôi — “Nếu thay từ cổ này bằng một từ quen thuộc, ý câu có thay đổi không ạ?” · Phúc — “Em hãy so cả sắc thái lẫn nhịp câu trước khi chọn cách viết lại.”
- **Kiểm tra:** Chú giải một đoạn tự soạn hoặc văn bản công cộng đã kiểm nguồn. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Viết lại câu theo hai phong cách và giải thích lựa chọn.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_literature` · Phòng đọc. Phúc và Khôi đặt bản tự soạn bên cạnh bản diễn giải hiện đại. Đạo cụ dự kiến gồm Sách, Thẻ chữ, Sổ ghi chép, Bàn học, Ghế.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Từ cổ và Hán–Việt | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Khôi · Phúc · người đọc – người hướng dẫn | Sách | 7 |
| P002 | Từ cổ và Hán–Việt | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Khôi · Phúc · người đọc – người hướng dẫn | Sách | 8 |
| P003 | Từ cổ và Hán–Việt | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Khôi · Phúc · người đọc – người hướng dẫn | Sách | 7 |
| P004 | Từ cổ và Hán–Việt | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Khôi · Phúc · người đọc – người hướng dẫn | Sách | 8 |
| P005 | Từ cổ và Hán–Việt | Tăng độ khó — Tăng tốc độ, giảm gợi ý hoặc tăng độ dài đúng cấp; so sánh lựa chọn. | Khôi · Phúc · người đọc – người hướng dẫn | Sách | 7 |
| P006 | Từ cổ và Hán–Việt | Tích hợp — Dùng kiến thức đã học để hoàn thành nhiệm vụ mới; ghi lỗi cần ôn. | Khôi · Phúc · người đọc – người hướng dẫn | Sách | 8 |
| P007 | Từ cổ và Hán–Việt | Củng cố — Truy xuất từ khó sau khoảng cách; kiểm tra chuyển giao bằng ngữ cảnh khác. | Khôi · Phúc · người đọc – người hướng dẫn | Sách | 7 |
| P008 | Biện pháp tu từ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Khôi · Phúc · người đọc – người hướng dẫn | Thẻ chữ | 8 |
| P009 | Biện pháp tu từ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Khôi · Phúc · người đọc – người hướng dẫn | Thẻ chữ | 7 |
| P010 | Biện pháp tu từ | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Khôi · Phúc · người đọc – người hướng dẫn | Thẻ chữ | 8 |
| P011 | Biện pháp tu từ | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Khôi · Phúc · người đọc – người hướng dẫn | Thẻ chữ | 7 |
| P012 | Biện pháp tu từ | Tăng độ khó — Tăng tốc độ, giảm gợi ý hoặc tăng độ dài đúng cấp; so sánh lựa chọn. | Khôi · Phúc · người đọc – người hướng dẫn | Thẻ chữ | 8 |
| P013 | Biện pháp tu từ | Tích hợp — Dùng kiến thức đã học để hoàn thành nhiệm vụ mới; ghi lỗi cần ôn. | Khôi · Phúc · người đọc – người hướng dẫn | Thẻ chữ | 7 |
| P014 | Biện pháp tu từ | Củng cố — Truy xuất từ khó sau khoảng cách; kiểm tra chuyển giao bằng ngữ cảnh khác. | Khôi · Phúc · người đọc – người hướng dẫn | Thẻ chữ | 8 |
| P015 | Nhiều tầng nghĩa | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Khôi · Phúc · người đọc – người hướng dẫn | Sổ ghi chép | 7 |
| P016 | Nhiều tầng nghĩa | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Khôi · Phúc · người đọc – người hướng dẫn | Sổ ghi chép | 8 |
| P017 | Nhiều tầng nghĩa | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Khôi · Phúc · người đọc – người hướng dẫn | Sổ ghi chép | 7 |
| P018 | Nhiều tầng nghĩa | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Khôi · Phúc · người đọc – người hướng dẫn | Sổ ghi chép | 8 |
| P019 | Nhiều tầng nghĩa | Tăng độ khó — Tăng tốc độ, giảm gợi ý hoặc tăng độ dài đúng cấp; so sánh lựa chọn. | Khôi · Phúc · người đọc – người hướng dẫn | Sổ ghi chép | 7 |
| P020 | Nhiều tầng nghĩa | Tích hợp — Dùng kiến thức đã học để hoàn thành nhiệm vụ mới; ghi lỗi cần ôn. | Khôi · Phúc · người đọc – người hướng dẫn | Sổ ghi chép | 8 |
| P021 | Nhiều tầng nghĩa | Củng cố — Truy xuất từ khó sau khoảng cách; kiểm tra chuyển giao bằng ngữ cảnh khác. | Khôi · Phúc · người đọc – người hướng dẫn | Sổ ghi chép | 7 |
| P022 | Viết lại theo phong cách hiện đại | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Khôi · Phúc · người đọc – người hướng dẫn | Sách | 8 |
| P023 | Viết lại theo phong cách hiện đại | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Khôi · Phúc · người đọc – người hướng dẫn | Sách | 7 |
| P024 | Viết lại theo phong cách hiện đại | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Khôi · Phúc · người đọc – người hướng dẫn | Sách | 8 |
| P025 | Viết lại theo phong cách hiện đại | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Khôi · Phúc · người đọc – người hướng dẫn | Sách | 7 |
| P026 | Viết lại theo phong cách hiện đại | Tăng độ khó — Tăng tốc độ, giảm gợi ý hoặc tăng độ dài đúng cấp; so sánh lựa chọn. | Khôi · Phúc · người đọc – người hướng dẫn | Sách | 8 |
| P027 | Viết lại theo phong cách hiện đại | Tích hợp — Dùng kiến thức đã học để hoàn thành nhiệm vụ mới; ghi lỗi cần ôn. | Khôi · Phúc · người đọc – người hướng dẫn | Sách | 8 |

### 36. Đọc hiểu báo chí & Thời sự Việt Nam

- **ID:** `node_soc_l1_news_reading` · **Arc:** `arc_society_debate` · **Parent:** Không · **Layer:** 1 · **Cấp:** C1 · **Release:** v2.0 · **Tier:** FREE · **Ngưỡng node:** 75%.
- **Quy mô:** 12 phiên, 72 slide, 96 mục từ mới. Giáo trình chính.
- **Outcome:** Tóm tắt bản tin mẫu, phân biệt sự kiện, số liệu và nhận định.
- **Ngữ pháp/đích chức năng:** Văn phong báo chí & thuật ngữ kinh tế. **Ngữ âm:** Phân biệt từ đồng âm khác nghĩa.
- **Từ/cụm mẫu:** bản tin; nguồn; dẫn chứng; thống kê; nhận định; công bố; ghi nhận; diễn biến.
- **Câu hoặc hội thoại mồi:** Hạnh — “Tít báo viết thư viện đã đổi giờ. Phiếu nguồn nói gì?” · Minh — “Phiếu chỉ nói thử nghiệm trong bốn tuần. Em sẽ giữ giới hạn đó trong bản tóm tắt.”
- **Kiểm tra:** Gắn nhãn dữ kiện/ý kiến và tóm tắt ý chính. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** So sánh hai bản tin hư cấu về cùng sự kiện.
- **Node con hiện có:** `node_soc_l2_environment`.
- **Dàn cảnh 3D:** `scene_newsroom` · Tòa soạn mô phỏng. Hạnh đặt bản tin cạnh phiếu nguồn của thư viện để Minh đối chiếu. Đạo cụ dự kiến gồm Tờ báo mô phỏng, Thẻ chữ, Biểu đồ, Sổ ghi chép, Bàn học.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Tiêu đề và nguồn | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · biên tập viên – người học | Tờ báo mô phỏng | 8 |
| P002 | Tiêu đề và nguồn | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · biên tập viên – người học | Tờ báo mô phỏng | 8 |
| P003 | Tiêu đề và nguồn | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · biên tập viên – người học | Tờ báo mô phỏng | 8 |
| P004 | Từ ngữ báo chí | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · biên tập viên – người học | Thẻ chữ | 8 |
| P005 | Từ ngữ báo chí | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · biên tập viên – người học | Thẻ chữ | 8 |
| P006 | Từ ngữ báo chí | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · biên tập viên – người học | Thẻ chữ | 8 |
| P007 | Số liệu và trích dẫn | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · biên tập viên – người học | Biểu đồ | 8 |
| P008 | Số liệu và trích dẫn | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · biên tập viên – người học | Biểu đồ | 8 |
| P009 | Số liệu và trích dẫn | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · biên tập viên – người học | Biểu đồ | 8 |
| P010 | Tóm tắt trung lập | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · biên tập viên – người học | Sổ ghi chép | 8 |
| P011 | Tóm tắt trung lập | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · biên tập viên – người học | Sổ ghi chép | 8 |
| P012 | Tóm tắt trung lập | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · biên tập viên – người học | Sổ ghi chép | 8 |

### 37. Đô thị hóa & Môi trường xanh

- **ID:** `node_soc_l2_environment` · **Arc:** `arc_society_debate` · **Parent:** `node_soc_l1_news_reading` · **Layer:** 2 · **Cấp:** C1 · **Release:** v2.0 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 13 phiên, 78 slide, 103 mục từ mới. Giáo trình chính.
- **Outcome:** Trình bày và đánh giá lập luận về đô thị hóa, môi trường từ nguồn mẫu.
- **Ngữ pháp/đích chức năng:** Câu phức nguyên nhân – hệ quả đa tầng. **Ngữ âm:** Trình bày quan điểm có dẫn chứng.
- **Từ/cụm mẫu:** đô thị hóa; phát thải; hạ tầng; tái chế; tác động; đánh đổi; hệ quả; bằng chứng.
- **Câu hoặc hội thoại mồi:** Sơn — “Vùng màu xanh trên sơ đồ đã là công viên chưa?” · Minh — “Đó mới là đề xuất. Muốn nói về hiện trạng, mình cần thêm bằng chứng.”
- **Kiểm tra:** Vẽ quan hệ nguyên nhân–hệ quả theo văn bản và nêu giới hạn. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** So sánh giải pháp khác theo bằng chứng được cung cấp.
- **Node con hiện có:** `node_soc_l3_legal_rights`.
- **Dàn cảnh 3D:** `scene_urban_plan` · Bàn góp ý quy hoạch. So bản đồ đề xuất với ảnh hiện trạng trước khi đặt ký hiệu. Đạo cụ dự kiến gồm Bản đồ, Biểu đồ, Cây xanh, Sổ ghi chép, Ảnh đối chiếu.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Vấn đề và khái niệm | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · điều phối viên – người học | Bản đồ | 7 |
| P002 | Vấn đề và khái niệm | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · điều phối viên – người học | Bản đồ | 8 |
| P003 | Vấn đề và khái niệm | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Sơn · Minh · điều phối viên – người học | Bản đồ | 8 |
| P004 | Vấn đề và khái niệm | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Sơn · Minh · điều phối viên – người học | Bản đồ | 8 |
| P005 | Nguyên nhân nhiều tầng | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · điều phối viên – người học | Biểu đồ | 8 |
| P006 | Nguyên nhân nhiều tầng | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · điều phối viên – người học | Biểu đồ | 8 |
| P007 | Nguyên nhân nhiều tầng | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Sơn · Minh · điều phối viên – người học | Biểu đồ | 8 |
| P008 | Hệ quả và giải pháp | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · điều phối viên – người học | Cây xanh | 8 |
| P009 | Hệ quả và giải pháp | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · điều phối viên – người học | Cây xanh | 8 |
| P010 | Hệ quả và giải pháp | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Sơn · Minh · điều phối viên – người học | Cây xanh | 8 |
| P011 | Phản biện có chứng cứ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · điều phối viên – người học | Sổ ghi chép | 8 |
| P012 | Phản biện có chứng cứ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · điều phối viên – người học | Sổ ghi chép | 8 |
| P013 | Phản biện có chứng cứ | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Sơn · Minh · điều phối viên – người học | Sổ ghi chép | 8 |

### 38. Thủ tục hành chính, Visa & Pháp luật cơ bản

- **ID:** `node_soc_l3_legal_rights` · **Arc:** `arc_society_debate` · **Parent:** `node_soc_l2_environment` · **Layer:** 3 · **Cấp:** C2 · **Release:** v2.0 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 27 phiên, 162 slide, 202 mục từ mới. Giáo trình chính.
- **Outcome:** Đọc văn bản hành chính mẫu và phân biệt yêu cầu, quyền, nghĩa vụ với điều kiện.
- **Ngữ pháp/đích chức năng:** Văn phong hành chính công vụ. **Ngữ âm:** Đọc hiểu văn bản quy phạm đơn giản.
- **Từ/cụm mẫu:** thủ tục; hồ sơ; quyền; nghĩa vụ; điều khoản; thẩm quyền; hiệu lực; quy định.
- **Câu hoặc hội thoại mồi:** Hạnh — “Em đang dựa vào điều khoản nào để kết luận hồ sơ này thiếu giấy tờ?” · Minh — “Em cần đọc cả phần ngoại lệ trước khi kết luận.”
- **Kiểm tra:** Trích ý đúng từ mẫu và phân biệt điều kiện ngoại lệ. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Viết câu hỏi làm rõ, không xem bài học là tư vấn pháp lý.
- **Node con hiện có:** `node_soc_l4_public_debate`.
- **Dàn cảnh 3D:** `scene_paperwork` · Quầy hướng dẫn hồ sơ giả định. Tách phiếu mẫu khỏi bản trích quy định dùng trong bài. Đạo cụ dự kiến gồm Phiếu mẫu, Bìa hồ sơ, Hợp đồng mẫu, Vé hoặc số thứ tự.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Thể thức và thuật ngữ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · người hướng dẫn – người đọc | Phiếu mẫu | 7 |
| P002 | Thể thức và thuật ngữ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · người hướng dẫn – người đọc | Phiếu mẫu | 7 |
| P003 | Thể thức và thuật ngữ | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · người hướng dẫn – người đọc | Phiếu mẫu | 8 |
| P004 | Thể thức và thuật ngữ | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Hạnh · Minh · người hướng dẫn – người đọc | Phiếu mẫu | 7 |
| P005 | Thể thức và thuật ngữ | Tăng độ khó — Tăng tốc độ, giảm gợi ý hoặc tăng độ dài đúng cấp; so sánh lựa chọn. | Hạnh · Minh · người hướng dẫn – người đọc | Phiếu mẫu | 8 |
| P006 | Thể thức và thuật ngữ | Tích hợp — Dùng kiến thức đã học để hoàn thành nhiệm vụ mới; ghi lỗi cần ôn. | Hạnh · Minh · người hướng dẫn – người đọc | Phiếu mẫu | 7 |
| P007 | Thể thức và thuật ngữ | Củng cố — Truy xuất từ khó sau khoảng cách; kiểm tra chuyển giao bằng ngữ cảnh khác. | Hạnh · Minh · người hướng dẫn – người đọc | Phiếu mẫu | 8 |
| P008 | Yêu cầu hồ sơ mẫu | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · người hướng dẫn – người đọc | Bìa hồ sơ | 7 |
| P009 | Yêu cầu hồ sơ mẫu | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · người hướng dẫn – người đọc | Bìa hồ sơ | 8 |
| P010 | Yêu cầu hồ sơ mẫu | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · người hướng dẫn – người đọc | Bìa hồ sơ | 7 |
| P011 | Yêu cầu hồ sơ mẫu | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Hạnh · Minh · người hướng dẫn – người đọc | Bìa hồ sơ | 8 |
| P012 | Yêu cầu hồ sơ mẫu | Tăng độ khó — Tăng tốc độ, giảm gợi ý hoặc tăng độ dài đúng cấp; so sánh lựa chọn. | Hạnh · Minh · người hướng dẫn – người đọc | Bìa hồ sơ | 7 |
| P013 | Yêu cầu hồ sơ mẫu | Tích hợp — Dùng kiến thức đã học để hoàn thành nhiệm vụ mới; ghi lỗi cần ôn. | Hạnh · Minh · người hướng dẫn – người đọc | Bìa hồ sơ | 8 |
| P014 | Yêu cầu hồ sơ mẫu | Củng cố — Truy xuất từ khó sau khoảng cách; kiểm tra chuyển giao bằng ngữ cảnh khác. | Hạnh · Minh · người hướng dẫn – người đọc | Bìa hồ sơ | 7 |
| P015 | Điều kiện/ngoại lệ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · người hướng dẫn – người đọc | Hợp đồng mẫu | 8 |
| P016 | Điều kiện/ngoại lệ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · người hướng dẫn – người đọc | Hợp đồng mẫu | 7 |
| P017 | Điều kiện/ngoại lệ | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · người hướng dẫn – người đọc | Hợp đồng mẫu | 8 |
| P018 | Điều kiện/ngoại lệ | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Hạnh · Minh · người hướng dẫn – người đọc | Hợp đồng mẫu | 7 |
| P019 | Điều kiện/ngoại lệ | Tăng độ khó — Tăng tốc độ, giảm gợi ý hoặc tăng độ dài đúng cấp; so sánh lựa chọn. | Hạnh · Minh · người hướng dẫn – người đọc | Hợp đồng mẫu | 8 |
| P020 | Điều kiện/ngoại lệ | Tích hợp — Dùng kiến thức đã học để hoàn thành nhiệm vụ mới; ghi lỗi cần ôn. | Hạnh · Minh · người hướng dẫn – người đọc | Hợp đồng mẫu | 7 |
| P021 | Điều kiện/ngoại lệ | Củng cố — Truy xuất từ khó sau khoảng cách; kiểm tra chuyển giao bằng ngữ cảnh khác. | Hạnh · Minh · người hướng dẫn – người đọc | Hợp đồng mẫu | 8 |
| P022 | Diễn giải và hỏi làm rõ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · người hướng dẫn – người đọc | Phiếu mẫu | 7 |
| P023 | Diễn giải và hỏi làm rõ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · người hướng dẫn – người đọc | Phiếu mẫu | 8 |
| P024 | Diễn giải và hỏi làm rõ | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · người hướng dẫn – người đọc | Phiếu mẫu | 7 |
| P025 | Diễn giải và hỏi làm rõ | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Hạnh · Minh · người hướng dẫn – người đọc | Phiếu mẫu | 8 |
| P026 | Diễn giải và hỏi làm rõ | Tăng độ khó — Tăng tốc độ, giảm gợi ý hoặc tăng độ dài đúng cấp; so sánh lựa chọn. | Hạnh · Minh · người hướng dẫn – người đọc | Phiếu mẫu | 7 |
| P027 | Diễn giải và hỏi làm rõ | Tích hợp — Dùng kiến thức đã học để hoàn thành nhiệm vụ mới; ghi lỗi cần ôn. | Hạnh · Minh · người hướng dẫn – người đọc | Phiếu mẫu | 8 |

### 39. Tranh biện xã hội & Sắc thái từ đồng nghĩa

- **ID:** `node_soc_l4_public_debate` · **Arc:** `arc_society_debate` · **Parent:** `node_soc_l3_legal_rights` · **Layer:** 4 · **Cấp:** C2 · **Release:** v2.0 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 30 phiên, 180 slide, 225 mục từ mới. Giáo trình chính.
- **Outcome:** Tổng hợp nhiều quan điểm, phản biện và lựa chọn từ chính xác theo sắc thái.
- **Ngữ pháp/đích chức năng:** Phản biện lịch sự & hàm ý ngôn từ. **Ngữ âm:** Độ rõ, nhịp, ngữ điệu và sắc thái phù hợp bối cảnh.
- **Từ/cụm mẫu:** lập trường; luận điểm; phản chứng; giả định; ngụ ý; tiết kiệm; tằn tiện; dè sẻn.
- **Câu hoặc hội thoại mồi:** Vy — “Tôi đề nghị mở phòng đọc buổi tối để người đi làm có thể đến.” · Minh — “Tôi đồng ý với mục tiêu. Ta đã hỏi người trực thư viện về lịch làm việc chưa?”
- **Kiểm tra:** Phân tích hai luận điểm và tạo phản hồi có lý lẽ. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Tổng hợp hai văn bản trái chiều, kiểm soát mức trực tiếp.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_debate` · Diễn đàn lớp học. Vy và Minh đối diện, Sơn điều phối bằng thẻ lượt nói. Đạo cụ dự kiến gồm Micro, Biểu đồ, Thẻ chữ, Sổ ghi chép, Bàn học.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Lập trường và giả định | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Micro | 7 |
| P002 | Lập trường và giả định | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Micro | 8 |
| P003 | Lập trường và giả định | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Micro | 7 |
| P004 | Lập trường và giả định | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Micro | 8 |
| P005 | Lập trường và giả định | Tăng độ khó — Tăng tốc độ, giảm gợi ý hoặc tăng độ dài đúng cấp; so sánh lựa chọn. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Micro | 7 |
| P006 | Lập trường và giả định | Tích hợp — Dùng kiến thức đã học để hoàn thành nhiệm vụ mới; ghi lỗi cần ôn. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Micro | 8 |
| P007 | Lập trường và giả định | Củng cố — Truy xuất từ khó sau khoảng cách; kiểm tra chuyển giao bằng ngữ cảnh khác. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Micro | 7 |
| P008 | Lập trường và giả định | Phản hồi — Sửa lỗi gây sai nghĩa, làm lại nhiệm vụ khác tương đương. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Micro | 8 |
| P009 | Chứng cứ và phản chứng | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Biểu đồ | 7 |
| P010 | Chứng cứ và phản chứng | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Biểu đồ | 8 |
| P011 | Chứng cứ và phản chứng | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Biểu đồ | 7 |
| P012 | Chứng cứ và phản chứng | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Biểu đồ | 8 |
| P013 | Chứng cứ và phản chứng | Tăng độ khó — Tăng tốc độ, giảm gợi ý hoặc tăng độ dài đúng cấp; so sánh lựa chọn. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Biểu đồ | 7 |
| P014 | Chứng cứ và phản chứng | Tích hợp — Dùng kiến thức đã học để hoàn thành nhiệm vụ mới; ghi lỗi cần ôn. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Biểu đồ | 8 |
| P015 | Chứng cứ và phản chứng | Củng cố — Truy xuất từ khó sau khoảng cách; kiểm tra chuyển giao bằng ngữ cảnh khác. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Biểu đồ | 7 |
| P016 | Từ gần nghĩa, hàm ý | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Thẻ chữ | 8 |
| P017 | Từ gần nghĩa, hàm ý | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Thẻ chữ | 7 |
| P018 | Từ gần nghĩa, hàm ý | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Thẻ chữ | 8 |
| P019 | Từ gần nghĩa, hàm ý | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Thẻ chữ | 7 |
| P020 | Từ gần nghĩa, hàm ý | Tăng độ khó — Tăng tốc độ, giảm gợi ý hoặc tăng độ dài đúng cấp; so sánh lựa chọn. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Thẻ chữ | 8 |
| P021 | Từ gần nghĩa, hàm ý | Tích hợp — Dùng kiến thức đã học để hoàn thành nhiệm vụ mới; ghi lỗi cần ôn. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Thẻ chữ | 7 |
| P022 | Từ gần nghĩa, hàm ý | Củng cố — Truy xuất từ khó sau khoảng cách; kiểm tra chuyển giao bằng ngữ cảnh khác. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Thẻ chữ | 8 |
| P023 | Từ gần nghĩa, hàm ý | Phản hồi — Sửa lỗi gây sai nghĩa, làm lại nhiệm vụ khác tương đương. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Thẻ chữ | 7 |
| P024 | Tổng hợp và phản hồi | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Sổ ghi chép | 8 |
| P025 | Tổng hợp và phản hồi | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Sổ ghi chép | 7 |
| P026 | Tổng hợp và phản hồi | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Sổ ghi chép | 8 |
| P027 | Tổng hợp và phản hồi | Chuyển giao — Giải quyết biến thể chưa gặp; tự tạo câu và kiểm tra hiểu. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Sổ ghi chép | 7 |
| P028 | Tổng hợp và phản hồi | Tăng độ khó — Tăng tốc độ, giảm gợi ý hoặc tăng độ dài đúng cấp; so sánh lựa chọn. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Sổ ghi chép | 8 |
| P029 | Tổng hợp và phản hồi | Tích hợp — Dùng kiến thức đã học để hoàn thành nhiệm vụ mới; ghi lỗi cần ôn. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Sổ ghi chép | 7 |
| P030 | Tổng hợp và phản hồi | Củng cố — Truy xuất từ khó sau khoảng cách; kiểm tra chuyển giao bằng ngữ cảnh khác. | Vy · Minh · Sơn · tôi – bạn, giảng viên điều phối | Sổ ghi chép | 8 |

### 40. Cố đô Huế: Nhã nhạc & Phương ngữ Trung

- **ID:** `node_sp_l1_hue_royal` · **Arc:** `arc_heritage_central` · **Parent:** `node_ha_l4_cham_heritage` · **Layer:** 4 · **Cấp:** C1 · **Release:** v2.0 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 12 phiên, 72 slide, 95 mục từ mới. Giáo trình chính.
- **Outcome:** Giải thích cách dùng ngôn ngữ trang trọng, biến thể và bối cảnh văn hóa Huế.
- **Ngữ pháp/đích chức năng:** Từ vựng cung đình & kính ngữ Huế. **Ngữ âm:** Làm quen thanh điệu đặc trưng Huế.
- **Từ/cụm mẫu:** cố đô; cung đình; nhã nhạc; nghi lễ; di sản; lễ nghi; trang nghiêm; biến thể.
- **Câu hoặc hội thoại mồi:** Vy — “Em sẽ giới thiệu thẻ trưng bày này thế nào với khách nhỏ tuổi?” · Minh — “Em sẽ giải thích từ khó trước và giữ nguyên địa danh trên thẻ.”
- **Kiểm tra:** So sánh hai mẫu lời nói có nhãn bối cảnh. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Diễn giải cho du khách, không biến kính ngữ vùng thành quy tắc chung.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_hue_gallery` · Không gian trưng bày Huế. Vy phân biệt thẻ nguồn với lời diễn giải của người giới thiệu. Đạo cụ dự kiến gồm Trục thời gian, Thẻ tư liệu, Thẻ chữ, Micro, Ảnh đối chiếu.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Từ ngữ di sản | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · thuyết minh viên – khách | Trục thời gian | 7 |
| P002 | Từ ngữ di sản | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · thuyết minh viên – khách | Trục thời gian | 8 |
| P003 | Từ ngữ di sản | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · thuyết minh viên – khách | Trục thời gian | 8 |
| P004 | Văn phong trang trọng | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · thuyết minh viên – khách | Thẻ tư liệu | 8 |
| P005 | Văn phong trang trọng | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · thuyết minh viên – khách | Thẻ tư liệu | 8 |
| P006 | Văn phong trang trọng | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · thuyết minh viên – khách | Thẻ tư liệu | 8 |
| P007 | Biến thể địa phương | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · thuyết minh viên – khách | Thẻ chữ | 8 |
| P008 | Biến thể địa phương | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · thuyết minh viên – khách | Thẻ chữ | 8 |
| P009 | Biến thể địa phương | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · thuyết minh viên – khách | Thẻ chữ | 8 |
| P010 | Diễn giải theo người nghe | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · thuyết minh viên – khách | Micro | 8 |
| P011 | Diễn giải theo người nghe | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · thuyết minh viên – khách | Micro | 8 |
| P012 | Diễn giải theo người nghe | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · thuyết minh viên – khách | Micro | 8 |

### 41. Tây Bắc - Sa Pa: Chợ phiên vùng cao

- **ID:** `node_sp_l2_sapa_highland` · **Arc:** `arc_hanoi_pho` · **Parent:** `node_hn_l4_craft_village` · **Layer:** 4 · **Cấp:** C1 · **Release:** v2.0 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 12 phiên, 72 slide, 95 mục từ mới. Giáo trình chính.
- **Outcome:** Tổng hợp trải nghiệm chợ phiên và mô tả khác biệt văn hóa có bối cảnh.
- **Ngữ pháp/đích chức năng:** Miêu tả cảnh quan & văn hóa dân tộc. **Ngữ âm:** Nghe hiểu đa giọng vùng miền Bắc.
- **Từ/cụm mẫu:** chợ phiên; vùng cao; thổ cẩm; địa hình; sinh hoạt; cộng đồng; tập quán; đa dạng.
- **Câu hoặc hội thoại mồi:** Hạnh — “Lời kể này có đại diện cho mọi người ở chợ không?” · Minh — “Em sẽ ghi rõ người kể và hoàn cảnh, tránh suy rộng cho cả cộng đồng.”
- **Kiểm tra:** Tách chi tiết quan sát khỏi khái quát chưa đủ căn cứ. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Tóm tắt hai lời kể có bối cảnh; tránh định kiến.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_sapa_map` · Bàn biên tập phóng sự Sa Pa. Phân biệt bản đồ giả định, ảnh chợ và lời kể từng người. Đạo cụ dự kiến gồm Bản đồ, Giỏ thu hoạch, Máy ghi âm, Sổ ghi chép, Ảnh đối chiếu.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Địa hình và sinh hoạt | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · biên tập viên – người học | Bản đồ | 7 |
| P002 | Địa hình và sinh hoạt | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · biên tập viên – người học | Bản đồ | 8 |
| P003 | Địa hình và sinh hoạt | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · biên tập viên – người học | Bản đồ | 8 |
| P004 | Chợ phiên | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · biên tập viên – người học | Giỏ thu hoạch | 8 |
| P005 | Chợ phiên | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · biên tập viên – người học | Giỏ thu hoạch | 8 |
| P006 | Chợ phiên | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · biên tập viên – người học | Giỏ thu hoạch | 8 |
| P007 | Phỏng vấn và lời kể | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · biên tập viên – người học | Máy ghi âm | 8 |
| P008 | Phỏng vấn và lời kể | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · biên tập viên – người học | Máy ghi âm | 8 |
| P009 | Phỏng vấn và lời kể | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · biên tập viên – người học | Máy ghi âm | 8 |
| P010 | Đối chiếu góc nhìn | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Hạnh · Minh · biên tập viên – người học | Sổ ghi chép | 8 |
| P011 | Đối chiếu góc nhìn | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Hạnh · Minh · biên tập viên – người học | Sổ ghi chép | 8 |
| P012 | Đối chiếu góc nhìn | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Hạnh · Minh · biên tập viên – người học | Sổ ghi chép | 8 |

### 42. Phú Quốc: Du lịch sinh thái & Bảo tồn biển

- **ID:** `node_sp_l3_phuquoc_eco` · **Arc:** `arc_mekong_delta` · **Parent:** `node_mt_l4_flood_season` · **Layer:** 4 · **Cấp:** C1 · **Release:** v2.0 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 11 phiên, 66 slide, 88 mục từ mới. Giáo trình chính.
- **Outcome:** Thuyết minh và đánh giá một đề xuất du lịch sinh thái giả định.
- **Ngữ pháp/đích chức năng:** Thuyết minh dự án bảo tồn thiên nhiên. **Ngữ âm:** Thuật ngữ sinh thái & du lịch bền vững.
- **Từ/cụm mẫu:** hệ sinh thái; rạn san hô; đa dạng sinh học; bảo tồn; bền vững; sức chứa; phục hồi; giám sát.
- **Câu hoặc hội thoại mồi:** Sơn — “Nếu chuyển khách sang tuyến B, ta đánh giá tác động lên bãi biển bằng cách nào?” · Minh — “Em đề nghị so sánh hai tuyến theo cùng chỉ số và cùng khoảng thời gian.”
- **Kiểm tra:** Đánh giá đề xuất theo tiêu chí được cung cấp. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Viết tóm tắt cho khách du lịch và nhóm quản lý.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_island_review` · Buổi góp ý tuyến du lịch Phú Quốc. Dùng mô hình bờ biển và thẻ phương án giả định. Đạo cụ dự kiến gồm Mô hình bờ biển, Bản đồ, Biển hướng dẫn, Biểu đồ, Ảnh đối chiếu.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Hệ sinh thái biển | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · điều phối viên – người trình bày | Mô hình bờ biển | 8 |
| P002 | Hệ sinh thái biển | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · điều phối viên – người trình bày | Mô hình bờ biển | 8 |
| P003 | Hệ sinh thái biển | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Sơn · Minh · điều phối viên – người trình bày | Mô hình bờ biển | 8 |
| P004 | Tác động và bảo tồn | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · điều phối viên – người trình bày | Bản đồ | 8 |
| P005 | Tác động và bảo tồn | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · điều phối viên – người trình bày | Bản đồ | 8 |
| P006 | Tác động và bảo tồn | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Sơn · Minh · điều phối viên – người trình bày | Bản đồ | 8 |
| P007 | Đề xuất du lịch | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · điều phối viên – người trình bày | Biển hướng dẫn | 8 |
| P008 | Đề xuất du lịch | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · điều phối viên – người trình bày | Biển hướng dẫn | 8 |
| P009 | Đề xuất du lịch | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Sơn · Minh · điều phối viên – người trình bày | Biển hướng dẫn | 8 |
| P010 | Trình bày điều kiện và đánh giá | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Sơn · Minh · điều phối viên – người trình bày | Biểu đồ | 8 |
| P011 | Trình bày điều kiện và đánh giá | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Sơn · Minh · điều phối viên – người trình bày | Biểu đồ | 8 |

### 43. Nhập môn 1: 29 Chữ cái & 6 Thanh điệu

- **ID:** `node_pre_alphabet_tones` · **Arc:** `arc_foundation` · **Parent:** Không · **Layer:** 0 · **Cấp:** PRE_A1 · **Release:** v1.0 · **Tier:** FREE · **Ngưỡng node:** 75%.
- **Quy mô:** 3 phiên, 18 slide, 18 mục từ mới. Nhập môn – ngoài 6 cấp chính.
- **Outcome:** Nhận diện 29 chữ cái, ghép âm tiết đơn và phân biệt sáu thanh bằng mẫu âm thanh xác minh.
- **Ngữ pháp/đích chức năng:** Ghép phụ âm đầu + nguyên âm đơn. **Ngữ âm:** Cặp tối thiểu ma-má-mà-mả-mã-mạ.
- **Từ/cụm mẫu:** ma; mà; má; mả; mã; mạ; ba; bà.
- **Câu hoặc hội thoại mồi:** Vy — “Trong ba chữ a, ă, â, chữ nào có dấu trăng?” · Nhi — “Thưa cô, chữ ă ạ.”
- **Kiểm tra:** Nghe và chọn hình thức có dấu thanh; đọc lại tự luyện. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Chuyển thanh sang một âm tiết mới; không coi đường cao độ là mẫu phổ quát.
- **Node con hiện có:** `node_pre_spelling_telex`.
- **Dàn cảnh 3D:** `scene_alphabet` · Bàn học thấp. Vy chỉ từng thẻ, Nhi ghép chữ và dấu bằng tay. Đạo cụ dự kiến gồm Thẻ chữ, Thẻ thanh điệu, Bàn học, Ghế.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Chữ cái và nguyên âm; Âm đầu, âm cuối | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Nhi · cô – em | Thẻ chữ | 6 |
| P002 | Sáu dấu thanh | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Nhi · cô – em | Thẻ thanh điệu | 6 |
| P003 | Ghép âm tiết và nghe phân biệt | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Nhi · Nam · cô – em | Thẻ chữ | 6 |

### 44. Nhập môn 2: Quy tắc chính tả & Gõ Telex

- **ID:** `node_pre_spelling_telex` · **Arc:** `arc_foundation` · **Parent:** `node_pre_alphabet_tones` · **Layer:** 0 · **Cấp:** PRE_A1 · **Release:** v1.0 · **Tier:** FREE · **Ngưỡng node:** 75%.
- **Quy mô:** 3 phiên, 18 slide, 17 mục từ mới. Nhập môn – ngoài 6 cấp chính.
- **Outcome:** Nhận diện quy tắc chính tả và tự gõ chữ có dấu bằng Telex.
- **Ngữ pháp/đích chức năng:** Phân biệt c/k/q, g/gh, ng/ngh. **Ngữ âm:** Luyện gõ dấu tiếng Việt kiểu Telex.
- **Từ/cụm mẫu:** ca; ke; qua; ga; ghế; nga; nghe; được.
- **Câu hoặc hội thoại mồi:** Vy — “Em gõ hai chữ a liên tiếp trong chế độ Telex thì được chữ gì?” · Nam — “Thưa cô, chữ â ạ.”
- **Kiểm tra:** Chọn cách gõ hoặc chính tả đúng; tự gõ ngoại hệ thống nếu chưa có renderer. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Thử gõ một câu ngắn mới và kiểm tra dấu.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_telex` · Bàn máy tính lớp học. Vy chỉ phím, Nam gõ và so kết quả trên màn hình. Đạo cụ dự kiến gồm Bàn phím, Màn hình, Bàn học, Ghế.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | c/k/q và g/gh; ng/ngh và dấu nguyên âm | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Nam · cô – em | Bàn phím | 5 |
| P002 | Phím Telex dấu thanh | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Nam · cô – em | Bàn phím | 6 |
| P003 | Gõ, sửa lỗi và đối chiếu | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Nam · Nhi · cô – em | Màn hình | 6 |

### 45. Thời gian, Thứ ngày & Hẹn gặp

- **ID:** `node_life_time_schedule` · **Arc:** `arc_urban_living` · **Parent:** Không · **Layer:** 1 · **Cấp:** A1 · **Release:** v1.0 · **Tier:** FREE · **Ngưỡng node:** 75%.
- **Quy mô:** 9 phiên, 54 slide, 76 mục từ mới. Giáo trình chính.
- **Outcome:** Hỏi và xác nhận giờ, thứ, ngày và một cuộc hẹn đơn giản.
- **Ngữ pháp/đích chức năng:** Hỏi mấy giờ, thứ mấy, hôm nay/ngày mai. **Ngữ âm:** Phát âm số đếm & giờ giấc chuẩn.
- **Từ/cụm mẫu:** hôm nay; ngày mai; thứ; giờ; phút; sáng; chiều; hẹn.
- **Câu hoặc hội thoại mồi:** Minh — “Mình gặp lúc chín giờ nhé?” · Vy — “Được. Mình ghi vào lịch ngay đây.”
- **Kiểm tra:** Nghe thời gian và chọn lịch đúng. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Đổi giờ và ngày theo lịch mẫu.
- **Node con hiện có:** `node_life_grab_qr`, `node_life_family_feelings`.
- **Dàn cảnh 3D:** `scene_schedule` · Góc hẹn ở hiệu sách. Minh và Vy cùng xem đồng hồ rồi đánh dấu lịch. Đạo cụ dự kiến gồm Đồng hồ, Lịch, Sách.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Số và đồng hồ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · mình – bạn | Đồng hồ | 8 |
| P002 | Số và đồng hồ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · mình – bạn | Đồng hồ | 8 |
| P003 | Số và đồng hồ | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Minh · Vy · mình – bạn | Đồng hồ | 9 |
| P004 | Ngày thứ và lịch | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · mình – bạn | Lịch | 8 |
| P005 | Ngày thứ và lịch | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · mình – bạn | Lịch | 9 |
| P006 | Hỏi giờ/hẹn gặp | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · mình – bạn | Đồng hồ | 8 |
| P007 | Hỏi giờ/hẹn gặp | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · mình – bạn | Đồng hồ | 9 |
| P008 | Đổi lịch và xác nhận | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · mình – bạn | Lịch | 8 |
| P009 | Đổi lịch và xác nhận | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Vy · mình – bạn | Lịch | 9 |

### 46. Đặt xe công nghệ & Chuyển khoản QR

- **ID:** `node_life_grab_qr` · **Arc:** `arc_urban_living` · **Parent:** `node_life_time_schedule` · **Layer:** 2 · **Cấp:** A1 · **Release:** v1.1 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 8 phiên, 48 slide, 68 mục từ mới. Giáo trình chính.
- **Outcome:** Xác nhận điểm đón, thông tin xe và số tiền trong mô phỏng.
- **Ngữ pháp/đích chức năng:** Đọc biển số xe, xác nhận điểm đón. **Ngữ âm:** Đọc số tiền lớn & mã xác nhận.
- **Từ/cụm mẫu:** điểm đón; điểm đến; biển số; tài xế; xác nhận; mã; chuyển khoản; ứng dụng.
- **Câu hoặc hội thoại mồi:** Minh — “Anh đón em ở cổng chính nhé. Xe anh màu gì ạ?” · Sơn — “Xe anh màu xanh. Em kiểm tra cả biển số nhé.”
- **Kiểm tra:** Khớp biển số và số tiền với màn hình giả lập. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Đọc lại thông tin trước khi xác nhận; không giao dịch thật.
- **Node con hiện có:** `node_sg_l2_street_directions`.
- **Dàn cảnh 3D:** `scene_pickup` · Điểm đón trước cổng. Khách và tài xế xác nhận biển số, chỉ dùng màn hình thanh toán giả lập. Đạo cụ dự kiến gồm Điện thoại, Biển số xe mẫu, Thẻ thanh toán giả lập, Bản đồ.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Điểm đón và điểm đến | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Sơn · anh – em | Điện thoại | 8 |
| P002 | Điểm đón và điểm đến | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Sơn · anh – em | Điện thoại | 9 |
| P003 | Biển số, tên người | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Sơn · anh – em | Biển số xe mẫu | 8 |
| P004 | Biển số, tên người | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Sơn · anh – em | Biển số xe mẫu | 9 |
| P005 | Số tiền và mã xác nhận | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Sơn · anh – em | Thẻ thanh toán giả lập | 8 |
| P006 | Số tiền và mã xác nhận | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Sơn · anh – em | Thẻ thanh toán giả lập | 9 |
| P007 | Đọc thông báo thanh toán mẫu | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Sơn · anh – em | Điện thoại | 8 |
| P008 | Đọc thông báo thanh toán mẫu | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Sơn · anh – em | Điện thoại | 9 |

### 47. Gia đình, Cảm xúc & Thời tiết

- **ID:** `node_life_family_feelings` · **Arc:** `arc_urban_living` · **Parent:** `node_life_time_schedule` · **Layer:** 2 · **Cấp:** A2 · **Release:** v1.1 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 9 phiên, 54 slide, 74 mục từ mới. Giáo trình chính.
- **Outcome:** Mô tả gia đình, cảm xúc và thời tiết trong đối thoại quen thuộc.
- **Ngữ pháp/đích chức năng:** Hệ thống xưng hô gia đình mở rộng. **Ngữ âm:** Từ vựng thời tiết & tính từ cảm xúc.
- **Từ/cụm mẫu:** ông; bà; bố; mẹ; anh; chị; buồn; mưa.
- **Câu hoặc hội thoại mồi:** Minh — “Bạn sống cùng những ai?” · Vy — “Mình sống cùng bố mẹ và em trai.”
- **Kiểm tra:** Khớp người, cảm xúc và thời tiết với thông tin. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Mô tả một ngày khác của gia đình.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_family_feelings_weather` · Minh và Vy trao đổi về gia đình và thời tiết. Ảnh gia đình chỉ dùng trong các phiên đầu. Đạo cụ dự kiến gồm Ảnh gia đình, Thẻ thời tiết, Ảnh đối chiếu, Điện thoại, Lịch.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Quan hệ gia đình | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · Mi · Bin · mình – bạn | Ảnh gia đình | 8 |
| P002 | Quan hệ gia đình | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · Mi · Bin · mình – bạn | Ảnh gia đình | 8 |
| P003 | Quan hệ gia đình | Biến đổi — Thay người, vật, số lượng hoặc điều kiện; giải thích lựa chọn. | Vy · Minh · Mi · Bin · mình – bạn | Ảnh gia đình | 8 |
| P004 | Cảm xúc cơ bản | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · mình – bạn | Ảnh đối chiếu | 8 |
| P005 | Cảm xúc cơ bản | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · mình – bạn | Ảnh đối chiếu | 9 |
| P006 | Thời tiết | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · mình – bạn | Thẻ thời tiết | 8 |
| P007 | Thời tiết | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Vy · Minh · mình – bạn | Thẻ thời tiết | 8 |
| P008 | Hỏi thăm và chia sẻ | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Vy · Minh · mình – bạn | Điện thoại | 8 |
| P009 | Hỏi thăm và chia sẻ | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Liên · bà – cháu | Điện thoại | 9 |

### 48. Tổng kiểm tra Bậc A1 (Milestone Boss)

- **ID:** `node_boss_a1_checkpoint` · **Arc:** `arc_milestone` · **Parent:** Không · **Layer:** 1 · **Cấp:** A1 · **Release:** v1.0 · **Tier:** FREE · **Ngưỡng node:** 80%.
- **Quy mô:** 1 phiên, 6 slide, 0 mục từ mới. Checkpoint – không từ mới.
- **Outcome:** Tích hợp chào hỏi, gọi món, giờ và mẫu câu A1 đã học.
- **Ngữ pháp/đích chức năng:** Tổng hợp xưng hô, gọi món, thời gian. **Ngữ âm:** Nghe phân biệt 6 thanh & gõ Telex.
- **Từ/cụm mẫu:** chỉ ôn mục đã giới thiệu.
- **Câu hoặc hội thoại mồi:** Minh — “Cháu chào cô ạ. Cho cháu một ly nước.” · Hạnh — “Cháu uống ở đây hay mang đi?”
- **Kiểm tra:** Bài tổng hợp tình huống mới, không đưa mục từ mới. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Bằng chứng nói/viết ghi riêng; không dùng điểm node làm chứng nhận A1.
- **Node con hiện có:** `node_boss_a2_checkpoint`.
- **Dàn cảnh 3D:** `scene_sg_sidewalk_cafe` · Trở lại đúng quán của cô Hạnh. Dùng thẻ thanh và thực đơn cho từng phần ôn. Đạo cụ dự kiến gồm Thực đơn, Thẻ thanh điệu, Bàn, Ghế.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Nghe nhận diện; Xưng hô và gọi món; Đọc thông tin và ghép câu; Tự diễn đạt và viết theo rubric | Kiểm tra tích hợp — Nghe–đọc, ghép câu và rubric nói/viết; không giới thiệu kiến thức mới. | Minh · Hạnh · cô – cháu | Thực đơn | 0 |

### 49. Tổng kiểm tra Bậc A2 (Milestone Boss)

- **ID:** `node_boss_a2_checkpoint` · **Arc:** `arc_milestone` · **Parent:** `node_boss_a1_checkpoint` · **Layer:** 2 · **Cấp:** A2 · **Release:** v1.1 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 1 phiên, 6 slide, 0 mục từ mới. Checkpoint – không từ mới.
- **Outcome:** Tích hợp hỏi đường, mua sắm và kế hoạch cá nhân từ A2.
- **Ngữ pháp/đích chức năng:** Tổng hợp hỏi đường, mua sắm, phó từ. **Ngữ âm:** Nguyên âm đôi & đọc hiểu tin nhắn.
- **Từ/cụm mẫu:** chỉ ôn mục đã giới thiệu.
- **Câu hoặc hội thoại mồi:** Minh — “Anh đến thử áo lúc ba giờ được không em?” · Vy — “Dạ được. Anh đi từ bến xe đến ngã tư rồi rẽ trái nhé.”
- **Kiểm tra:** Tình huống đa bước dùng kiến thức A2 cũ. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Phản hồi độc lập; không tự tạo từ mới khi checkpoint.
- **Node con hiện có:** `node_boss_b1_b2_checkpoint`.
- **Dàn cảnh 3D:** `scene_tailor_shop` · Minh nhắn từ bến xe đến tiệm áo dài của Vy. Dùng hai đầu liên lạc và sơ đồ đường đi. Đạo cụ dự kiến gồm Áo dài, Đồng hồ, Bản đồ, Bảng giá, Điện thoại.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Nghe chỉ dẫn; Đọc lịch, bảng giá; Ghép câu theo tình huống; Tự nói và viết theo rubric | Kiểm tra tích hợp — Nghe–đọc, ghép câu và rubric nói/viết; không giới thiệu kiến thức mới. | Minh · Vy · anh – em | Áo dài | 0 |

### 50. Tổng kiểm tra Trung cấp B1-B2

- **ID:** `node_boss_b1_b2_checkpoint` · **Arc:** `arc_milestone` · **Parent:** `node_boss_a2_checkpoint` · **Layer:** 4 · **Cấp:** B2 · **Release:** v1.1 · **Tier:** PRO · **Ngưỡng node:** 80%.
- **Quy mô:** 1 phiên, 6 slide, 0 mục từ mới. Checkpoint – không từ mới.
- **Outcome:** Tích hợp trình tự, giải thích và lập luận B1–B2 có dữ kiện.
- **Ngữ pháp/đích chức năng:** Tổng hợp quy trình, điều kiện, từ láy. **Ngữ âm:** Nghe hiểu đa giọng Bắc-Trung-Nam.
- **Từ/cụm mẫu:** chỉ ôn mục đã giới thiệu.
- **Câu hoặc hội thoại mồi:** Hạnh — “Nếu trời mưa thì phương án phơi ngoài trời còn đáp ứng thời hạn không?” · Minh — “Em sẽ so cả thời gian dự phòng trước khi đề xuất phương án.”
- **Kiểm tra:** So sánh hai phương án dựa vào tư liệu mẫu. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Đánh giá B1 và B2 riêng theo rubric, không mặc định đạt cả hai.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_checkpoint_b` · Phòng thực hành. Đặt hai phương án xử lý cà phê bên cạnh bảng thời gian giả định. Đạo cụ dự kiến gồm Biểu đồ, Mẫu hạt cà phê, Đồng hồ.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Nghe và tóm tắt; Đọc, xác định luận điểm; Sắp xếp lập luận; Trình bày và viết theo rubric | Kiểm tra tích hợp — Nghe–đọc, ghép câu và rubric nói/viết; không giới thiệu kiến thức mới. | Hạnh · Minh · người điều phối – người báo cáo | Biểu đồ | 0 |

### 51. Sài Gòn: Hỏi đường trong khu phố

- **ID:** `node_sg_l2_street_directions` · **Arc:** `arc_urban_living` · **Parent:** `node_life_grab_qr` · **Layer:** 2 · **Cấp:** A2 · **Release:** v1.1 · **Tier:** PRO · **Ngưỡng node:** 75%.
- **Quy mô:** 7 phiên, 42 slide, 56 mục từ mới. Giáo trình chính.
- **Outcome:** Hỏi, hiểu, nhắc lại và chỉ lại đường vào một con hẻm Sài Gòn bằng các mốc trong khu phố.
- **Ngữ pháp/đích chức năng:** Câu chỉ đường theo mốc (tới... thì quẹo...); lời nhờ với giùm. **Ngữ âm:** Nhận diện âm cuối n/ng và d/v/gi trong giọng Nam.
- **Từ/cụm mẫu:** lạc đường; đầu hẻm; cuối hẻm; quẹo phải; quẹo trái; vòng xoay; hẻm cụt; giùm.
- **Câu hoặc hội thoại mồi:** Minh — “Dạ chú ơi, hẻm 45 đi đường nào ạ?” · Sơn — “Con đi thẳng, tới tiệm tạp hóa thì quẹo phải nghen.”
- **Kiểm tra:** Chọn đúng hướng khi đổi chiều đi và tả căn nhà cho người khác tìm. Đánh giá theo mục tiêu qua câu hỏi có đáp án và thực hành có phản hồi; nói/viết tự do chỉ đánh giá bằng minh chứng phù hợp.
- **Tái sử dụng/chuyển giao:** Đối chiếu quẹo với rẽ trong bài Hỏi đường quanh Hồ Gươm; đổi vai từ người hỏi thành người chỉ đường.
- **Node con hiện có:** Không có node con trong CSV.
- **Dàn cảnh 3D:** `scene_sg_neighbourhood` · Khu phố Sài Gòn quanh hẻm 45, cùng một sơ đồ đường cho cả bài. Đạo cụ dự kiến gồm Biển địa điểm, Bản đồ, Đèn giao thông, Cây xanh, Điện thoại, Ghế, Xích lô, Ấm nước, Bàn, Chanh.

| Phiên | Khối nội dung | Hoạt động trọng tâm | Phân vai · xưng hô | Đạo cụ chính | Mục từ mới (kế hoạch) |
|---|---|---|---|---|---:|
| P001 | Hỏi đường vào hẻm | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Sơn · chú – con | Biển địa điểm | 8 |
| P002 | Hỏi đường vào hẻm | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Phúc · ông – con | Biển địa điểm | 8 |
| P003 | Nhận ra nhà và hàng quán | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Liên · bà – con | Biển địa điểm | 8 |
| P004 | Nhận ra nhà và hàng quán | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Hạnh · cô – con | Ghế | 8 |
| P005 | Xe cộ và giao hàng | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · gọi tên, xưng mình | Đèn giao thông | 8 |
| P006 | Xe cộ và giao hàng | Tái tạo — Nhớ lại không nhìn đáp án; ghép cụm từ và câu theo mẫu. | Minh · Khôi · anh – em | Điện thoại | 8 |
| P007 | Đến nơi và phụ việc nhà | Tiếp nhận — Nhận diện nghĩa qua ngữ cảnh và nghe/đọc; đối chiếu hình thức. | Minh · Vy · gọi tên, xưng mình | Ấm nước | 8 |
