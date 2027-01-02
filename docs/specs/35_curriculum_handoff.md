# Bàn giao bản thảo giáo trình và dự toán TTS

Theo dõi [điều kiện phát hành](../product-readiness.md) và [danh sách duyệt từ vựng](27_vocabulary_catalog_spec.md). Audio đang hoãn. Dự toán bên dưới chỉ kiểm kê văn bản, chưa cho phép gọi dịch vụ TTS.

## Phạm vi đã chốt

Theo `30_curriculum_coverage.mjs`, cả 51/51 node đã có nội dung: 583/583 phiên, 3.498/3.498 slide và 4.591/4.591 mục từ mới. Cả 51 node có review sư phạm AI độc lập với SHA-256 khớp JSON hiện hành; không có review cũ, node lệch nguồn hoặc node cần cân bằng vị trí đáp án. Validator nội dung và kho từ đạt 0 lỗi. `32_audit_vocab_exposure.mjs` báo 0 mục từ mới vắng trong thoại hoặc tương tác của phiên dự kiến. `34_audit_mcq_distractors.mjs` là kiểm tra tín hiệu độ khó và lặp phương án; các trường hợp nổi bật đã được đọc và sửa theo ngữ cảnh.

Chấp thuận này chỉ áp dụng cho nội dung tiếng Việt và hoạt động sư phạm của 51 bản JSON đã hash. Brief ảnh vẫn là đặc tả, bản dịch và ánh xạ runtime chưa chốt; chưa có file ảnh hay audio TTS đã sản xuất. Các cột IPA/giọng vùng trong kho từ còn ở trạng thái dự thảo và cần đối chiếu trước khi đưa vào tài sản phát âm.

## Đơn vị đọc dự kiến bằng API TTS NVIDIA

`33_tts_inventory.mjs` đếm `slide.dialogue` của 51 node hiện hành. Một **cụm** là toàn bộ dialogue block trên một slide có từ hai câu trở lên; một **câu riêng** là mỗi câu trong lượt thoại, tách ở dấu kết câu hoặc xuống dòng thơ. Khử trùng lặp trong phạm vi node theo văn bản và người nói; cùng văn bản ở hai node vẫn giữ riêng cho đến khi chọn giọng và sắc thái. Cụm nhiều người nói phải tổng hợp từng lượt đúng giọng rồi ghép thành một tệp cụm.

| Chỉ tiêu | Số lượng |
|---|---:|
| Slide có thoại | 1.624 |
| Lượt dùng cụm / cụm duy nhất | 1.284 / 991 |
| Lượt dùng câu / câu duy nhất | 4.919 / 3.433 |
| Tệp thoại dự kiến sau khử trùng lặp | **4.424** |

Lệnh `node tools/tts/33_tts_inventory.mjs --manifest` xuất ID, văn bản, người nói và slide sử dụng của từng đơn vị. Số 4.424 chỉ gồm thoại, chưa gồm audio cho đề bài, lựa chọn và phản hồi. Nếu quyết định đọc cả tương tác, có thêm 12.519 lượt văn bản thuộc bốn trường `promptVi`, `options.textVi`, `feedbackVi`, `sampleResponseVi`, tương ứng 11.839 văn bản khác nhau theo phạm vi node trước khi gán giọng và khử trùng lặp với thoại. Khóa phạm vi audio, giọng vùng, tốc độ, ngắt nghỉ, câu thơ và cách đọc ký hiệu trước khi gọi API.

## Kiểm tra lại sau mọi sửa đổi

```bash
node tools/curriculum/30_curriculum_coverage.mjs --markdown
node tools/curriculum/32_audit_vocab_exposure.mjs --markdown
node tools/tts/33_tts_inventory.mjs
node tools/curriculum/34_audit_mcq_distractors.mjs --markdown
```

Nếu sửa bất kỳ JSON node nào, review SHA của node đó hết hiệu lực; agent độc lập phải kiểm tra bản mới và cập nhật hồ sơ trước khi xuất tài sản.
