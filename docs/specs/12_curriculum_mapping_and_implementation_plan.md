# Easy Viet — Kế hoạch mapping curriculum, đồng bộ 2026-12-26

## Phạm vi đã phê duyệt
- Giữ nguyên 50 node ban đầu và 11 arc. Ngày 02/01/2027, ADR-027 thêm một node A2 vào `arc_urban_living`, tổng 51 node. CSV 07 là nguồn graph và chỉ tiêu từ; matrix 04 là kế hoạch phiên/slide/asset; 13b là syllabus chi tiết cấp node, 13 là chỉ mục MVP; 26 là chuẩn năng lực.
- MVP 19 node, v1.1 17 node, v2.0 15 node. 583 phiên, 4.591 mục từ mục tiêu, 3.498 slide kế hoạch; mục tiêu 180 chủ điểm ngữ pháp, 1.000 mẫu câu, 600 hội thoại, 6.000–9.000 bài tập. Không phải kiểm định CEFR hoặc dữ liệu đã sản xuất.
- Hợp đồng ngôn ngữ JA/KO/EN/ZH; tiếng Việt là nguồn bất biến. Không triển khai runtime locale, không tạo migration hoặc publish trong đợt tài liệu này.

## Đối chiếu gap
| ID | Trạng thái sau đồng bộ |
|---|---|
| G1 | PRE_A1 đã có trong CSV/shared types/Prisma; không thay ID. Layer 0 có hai foundation node riêng, bản đồ gốc không là node học. |
| G2 | introducedInNodeId đã có trong schema; danh mục mục từ duy nhất và ràng buộc trước publish còn phải sản xuất/validate. |
| G3 | 13b bao phủ 51 node: mục tiêu, bốn khối chủ đề, kế hoạch 583 phiên, cấu trúc, ngữ âm, từ/câu mẫu, kiểm tra, chuyển giao, nhu cầu asset. Chưa là LessonSlide JSON hoàn chỉnh. |
| G4 | 04 bao phủ 51 node, đối chiếu chỉ tiêu 07. Các cột cảnh, nhân vật và đạo cụ của 04 là kế hoạch 3D theo 13c–13d. Trạng thái cast_3d_draft chưa xác nhận tài sản đã sản xuất. |
| G5 | Seed/migration chưa triển khai; không seed kế hoạch hoặc giả định nội dung hoàn thành. |
| G6 | Kiểm tra dữ liệu tĩnh: 51 ID không trùng, cha tồn tại, không chu kỳ, arc/parent/layer/tier/phase giữ nguyên, ngưỡng 70–80, checkpoint 0 từ mới, chỉ tiêu 07/04/13b thống nhất. Validator runtime/DB chưa chạy. |
| G7 | 11 arc, 9 chủ đề + 2 hệ thống; 19/17/15 node. Đã thống nhất 06/07/15. |
| G8 | ASR/AI/Slide Studio là roadmap. Nói/viết tự do phải có minh chứng/rubric, không tự thêm SlideType. |
| G9 | ZH/zh đã bổ sung vào hợp đồng tài liệu; bản dịch, migration, locale runtime và kiểm thử còn thiếu. |
| G10 | Ngưỡng node_soc_l4_public_debate 85 → 80 trong CSV; nếu có tiến độ đã lưu, recompute cached isPassed qua đường cập nhật có thẩm quyền khi triển khai, không sửa progress tại client. |

## Quy trình sản xuất và mở rộng
1. Duyệt outcome, phân tầng, loại kiến thức, scope và phiên bản. Kiểm tra graph và mục tiêu tại CSV 07, không thêm arc/node trái thẩm quyền.
2. Hoàn thiện catalog VocabItem, ngữ pháp/mẫu câu và liên kết từ tái sử dụng. Mỗi từ/cụm có nghĩa, ngữ cảnh, IPA/thanh, audio, chỉ một introducedInNodeId; so đối chiếu ID đã publish và không tạo thẻ trùng. 4.591 là quota sản xuất, không tạo item giả chỉ để đạt số.
3. Biên soạn slide chi tiết theo 13b, 5 loại đã có trong 03. Mỗi slide có nội dung Việt, bản dịch en/ja/ko/zh, đáp án/phản hồi khi phù hợp, ID/nguồn audio/asset. Điểm node = tổng maxPoints; SummaryScore không chấm điểm; nói/viết rubric đánh giá riêng. Không thêm lịch FSRS ngoài ts-fsrs.
4. Hoàn thiện 04 về asset theo SOP; kiểm tra asset ID tồn tại, license, xuất xứ audio và bản dịch. Không phát hành placeholder.
5. Khi catalog/slide/asset/locale được duyệt, triển khai seed/migration theo schema thật, verify graph/references, entitlement/quota, maxScore, CAS/idempotency, locale, FSRS; kiểm thử trên DB test trước publish. Không sửa ID đã xuất bản; nếu đổi ngưỡng phải recompute isPassed. Không bypass backend gate.
6. Kiểm định chuyên môn với mẫu người học JA/KO/ZH/EN; hiệu chuẩn đánh giá bốn kỹ năng; số từ và điểm node không chứng minh CEFR. Nội dung mới đi qua cùng quy trình, tăng độ khó hoặc ngữ cảnh, không nhân bản vocab/ID.

## Thứ tự triển khai
- v1.0: 19 node, 170 phiên, 1.360 mục từ, 1.020 slide kế hoạch.
- v1.1: 17 node, 163 phiên, 1.297 mục từ, 978 slide.
- v2.0: 15 node, 250 phiên, 1.934 mục từ, 1.500 slide.

Nguồn kiểm soát runtime vẫn là 01, 02, 03, 03b, 10 và 16. Tài liệu curriculum không cấp quyền bổ sung. Tiến độ triển khai thực tế chưa xác nhận do môi trường local không khả dụng.
