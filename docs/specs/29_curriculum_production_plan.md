# Easy Viet — kế hoạch sản xuất giáo trình chi tiết

## Phạm vi và nguồn dữ liệu

Chương trình có 51 node, 583 phiên, 3.498 slide kế hoạch và 4.591 mục từ mới, tính cả `node_sg_l2_street_directions` thêm theo ADR-027 ngày 02/01/2027. `content/sources/07_Master_Curriculum_Nodes_A1_to_C2.csv` là nguồn ID, cấp, release và chỉ tiêu từ; `content/sources/04_MVP_Content_and_Asset_Matrix.csv` là nguồn số phiên/slide và nhu cầu asset; `content/sources/13b_curriculum_syllabus_full.md` là nguồn mục tiêu, khối nội dung và phân bổ từ từng phiên; `content/sources/27_vocabulary_catalog.csv` là nguồn ID và phiên giới thiệu mục từ. Các con số là chỉ tiêu biên soạn, không chứng minh nội dung đã nghiệm thu hoặc có thể publish.

Chạy `node tools/curriculum/30_curriculum_coverage.mjs --markdown` từ gốc repository để xem số node/phiên/slide thực sự đã biên soạn, trạng thái kiểm tra và SHA review còn khớp file hay không. Báo cáo được tính từ dữ liệu hiện có; không điền số hoàn thành theo quota kế hoạch.

Chạy `node tools/curriculum/32_audit_vocab_exposure.mjs --markdown` để tìm mục từ mới chưa xuất hiện trong lời thoại hoặc bài tập của phiên. Khớp chữ là tín hiệu cần rà ngữ cảnh, không thay thế review sư phạm. Chạy `node tools/tts/33_tts_inventory.mjs` để đếm số cụm và câu riêng dự kiến thu giọng từ `slide.dialogue`; `--manifest` xuất danh sách đơn vị và các slide sử dụng. Báo cáo đếm riêng đề bài, phương án, phản hồi và câu trả lời mẫu có thể cần audio nếu sản phẩm chọn đọc cả tương tác. Từ đơn lẻ trong kho từ chưa tính vào manifest. Các số đếm sẽ thay đổi khi văn bản được sửa hoặc chọn giọng.

Chạy `node tools/curriculum/34_audit_mcq_distractors.mjs --markdown` để rà câu hỏi và phương án sai lặp nguyên văn hoặc cùng dùng từ tuyệt đối. Đây là tín hiệu review độ khó: agent phải đọc câu hỏi và căn cứ bài trước khi sửa, vì một số cặp từ hoặc thanh điệu lặp là chủ đích dạy học.

Trước khi khóa bản thảo, chạy `node tools/curriculum/31_balance_option_positions.mjs` để xem phân bố vị trí đáp án. Tùy chọn `--apply` sắp xếp lại lựa chọn theo thứ tự cân bằng và đưa file đã được duyệt về `validated_unreviewed`; agent phải kiểm tra lại file sau thay đổi rồi ghi SHA chấp thuận mới. Không dùng vị trí đáp án cố định làm gợi ý cho người học.

## Trình tự cho mỗi node

1. Đối chiếu ID, release, cấp, quan hệ cha, ấn định số phiên, slide và từ mới từ các nguồn trên. Ghi rõ xung đột nếu có; không tự sửa graph hoặc quota.
2. Biên soạn từng phiên: mục tiêu quan sát được, từ mới đúng `session_plan_id`, từ ôn có ID đã xuất hiện trước, ngữ cảnh, sáu hoạt động/slide có tiến trình tiếp nhận → truy xuất → vận dụng, đáp án và phản hồi.
3. Viết chính xác toàn bộ lời thoại tiếng Việt. Mỗi lần phát cần chỉ rõ người nói, bối cảnh, văn bản chuẩn và vị trí ngắt câu. Văn bản hiển thị, đáp án và audio phải truy vết được về cùng phiên/slide. Đánh dấu trạng thái bản nháp; không tạo URL audio giả.
4. Viết brief ảnh và asset cho từng scene: bố cục, vai nhân vật, đạo cụ, chi tiết cần thể hiện, và ID tham chiếu khi đã có asset thật. Không coi ID hoặc brief là ảnh đã hoàn thành.
5. Kiểm định offline liên tục trong lúc biên soạn: đúng số lượng, ID duy nhất, từ mới thuộc phiên, thứ tự ôn, lời thoại có văn bản và đáp án hợp lệ. Lỗi cấu trúc cần sửa trước khi đánh dấu bản thảo là `validated_unreviewed`; cảnh báo chuyên môn được ghi lại để rà soát sau. Việc chưa duyệt chuyên môn không chặn biên soạn các phiên và node tiếp theo.
6. Tiếp tục tạo bản nháp cho toàn bộ giáo trình, bản dịch, brief ảnh, ánh xạ slide runtime và manifest TTS dự kiến. Manifest dự kiến gồm một tệp cho mỗi cụm hội thoại và một tệp cho từng câu riêng; khử trùng lặp chỉ khi cùng văn bản, người nói, giọng vùng và sắc thái. Với cụm nhiều người nói, tạo các đoạn bằng API TTS NVIDIA rồi ghép theo đúng lượt lời, thay vì gửi cả cụm vào một giọng. Chưa tạo URL audio giả hoặc coi dữ liệu nháp là tài sản đã sản xuất.
7. Khi một lô nội dung đã đủ để đưa vào sản xuất, giao **một agent độc lập** review sư phạm: đối chiếu mục tiêu, tiến trình A1–C2, lời thoại, cách xưng hô, đáp án, giọng vùng và cảnh báo tồn đọng. Agent ghi nhận xét có dẫn chiếu ID phiên/slide, sửa lỗi hoặc trả lại tác giả agent để sửa, rồi tự review lại và ghi quyết định chấp thuận. Đây là vòng kiểm soát chất lượng tự động, không cần người duyệt và không chặn biên soạn node khác. Ghi rõ phạm vi chấp thuận; chấp thuận nội dung sư phạm không đồng nghĩa với ảnh, audio, bản dịch hay runtime đã hoàn tất.
8. Sau khi agent chấp thuận nội dung, khóa phiên bản văn bản và đối chiếu bản dịch, brief/asset, manifest TTS, hợp đồng runtime bằng các kiểm tra phù hợp. Đánh dấu `production_ready` rồi sản xuất ảnh, TTS và dữ liệu runtime. Agent có thể duyệt các thành phần đó ở các lượt riêng; không đặt cổng ký duyệt của người thật.

## Cổng chất lượng

| Trạng thái | Điều kiện |
|---|---|
| `planned` | Chỉ có syllabus/quota |
| `draft_unreviewed` | Có nội dung phiên và slide, chưa duyệt |
| `validated_unreviewed` | Bộ kiểm tra offline chạy đạt; có thể tiếp tục biên soạn node khác dù còn cảnh báo chuyên môn |
| `ready_for_review` | Bản nháp lời thoại, slide và đáp án đã đủ để agent review sư phạm; các node khác tiếp tục được biên soạn |
| `pedagogy_approved` | Agent review độc lập đã kiểm tra, xử lý lỗi và ghi quyết định chấp thuận nội dung tiếng Việt kèm ID phiên bản |
| `production_ready` | Đã chốt bản dịch/brief/manifest, đối chiếu hợp đồng runtime và ghi kết quả kiểm tra; không cần chữ ký người thật |
| `published` | Asset và audio thật đã kiểm, dữ liệu runtime đã nghiệm thu |

## Lô đầu tiên

`node_sg_l1_cafe_intro` (A1, v1.0): 8 phiên P001–P008, 48 slide, 68 mục từ mới. Hoàn thiện một file nội dung tác giả cho node này và bộ kiểm tra offline trước khi nhân rộng. Không đợi node này được duyệt chuyên môn mới bắt đầu node tiếp theo. Trạng thái biên soạn không đồng nghĩa với trạng thái audio hay publish. Các node còn lại được xử lý theo thứ tự phụ thuộc và release, ưu tiên PRE_A1 trước khi khóa chuỗi A1 để bảo đảm người học có nền tảng phát âm.

Không chạy TTS hoặc chuyển nội dung nháp vào DB. Tài liệu `27_vocabulary_catalog_spec.md` ghi audio của kho từ là `DEFERRED`; khi đến đợt sản xuất audio, agent kiểm tra văn bản và giọng rồi cập nhật trạng thái theo dữ liệu thực tế, không chờ người duyệt.
