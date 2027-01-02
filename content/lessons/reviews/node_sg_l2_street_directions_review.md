# Review sư phạm — node_sg_l2_street_directions

- Người duyệt bản hiện tại: agent AI review sư phạm và tiếng Việt, không phải tác giả bài. Không có người thật hay người bản ngữ tham gia.
- Thời điểm review bản hiện tại: 2027-01-02 16:15 UTC.
- Quyết định: **Chấp thuận nội dung sư phạm tiếng Việt** sau khi sửa các lỗi nêu bên dưới.
- SHA-256 JSON đã duyệt: `4013104035f7a19d63aa1597cc83b286b923db892faf9dde7d10dce488de2c33`.

Đã đối chiếu syllabus 13b, phân vai 13c, ma trận 04, curriculum 07, vocabulary catalog 27 và ADR-027: 7 phiên, 42 slide, 56 mục từ mới. Đã đọc từng lời thoại, mô tả cảnh và cả 34 câu hỏi. Mỗi câu có một đáp án bảo vệ được. Vị trí đáp án phân bổ 12/11/11. Đáp án đúng dài nhất ở 9/34 câu, không thành dấu hiệu đoán. SummaryScoreSlide cuối node chỉ tổng kết, không tự chấm.

### Hướng đi

Đã dò sơ đồ trong `authoringNotes.geography` qua từng phiên. Đi từ trạm xe buýt, hẻm 45 ở bên phải, đường ra chợ ở bên trái, rồi tới cây xăng ở góc đường có đèn giao thông và vòng xoay. Từ cây xăng quay lại, hẻm ở bên trái (P002, P006). Ra khỏi hẻm, quẹo phải tới đèn đỏ và vòng xoay (P005), quẹo trái về trạm xe buýt (P007), đi thẳng ra chợ (P004, P007). Không tìm thấy hướng sai. Sơ đồ giữ nguyên, không đổi vị trí mốc nào.

### Lỗi đã sửa trong bài

- P001-S01: bỏ câu “con đừng quẹo trái, phải không chú?” vì “đừng” không hợp với ngôi người nói; thay bằng câu hỏi quẹo trái thì ra đâu. Tách “giùm con” khỏi “hẻm 45” để không đọc nhầm thành “con hẻm”.
- P001-S04: bỏ cách nói lặp “lớn hơn … hơn”, nêu tuổi theo bảng nhân vật.
- P001-S05, P002-S05, P004-S05, P005-S05, P006-S05, P007-S05: một số phương án sai không ghép được từ các cụm đã cho. Đã viết lại để người học phải xét trật tự. P005-S05 chia lại cụm “khi đi”, “xe đạp điện”.
- P002-S03: “chạy ra lại” đổi thành “chạy trở ra”.
- P005-S05: lời giải thích về “đội” và “đi” viết lại cho rõ.
- P005-S06: thêm mốc “Hôm sau”, vì P005-S04 đã qua đèn đỏ tới vòng xoay. Mô tả cảnh cho Minh tấp xe vào lề trước khi nghe điện thoại.
- P006-S01: Khôi nói rõ đi từ trạm xe buýt tới, nên Minh có căn cứ để kết luận đi lố. P006-S04 nêu rõ đây là lúc Khôi mới gọi từ số lạ.
- P007-S02: “mình dọn chén ra đi” đổi thành lời nhờ Minh, tránh lẫn với “mình” là Vy.
- P007-S04: bỏ lời kể Minh đã quẹo phải vào hẻm hôm mới tới, trái với P002 khi Minh đi lố rồi quay lại.
- P007-S05: bỏ giải thích “giùm mình” phải đứng ngay sau động từ, trái với câu của Vy trong P007-S01; thay phương án gần như chấp nhận được.
- Góc đường, điện thoại, giao hàng và nồi trước đó chỉ gặp một lần trong thoại và câu hỏi. Đã dùng lại ở P002-S06, P006-S04, P006-S06 và P007-S02; xe ba gác dùng lại ở P006-S02.
- `vocabRefs`: bỏ “cây” khi chỉ có trong cây xăng hoặc cây dù, bỏ “áo” khi chỉ có trong quần áo; thêm mã cho các từ vừa dùng lại.

### Mục từ

Đã đọc 56 dòng mới: nghĩa, bốn bản dịch, ví dụ, dấu thanh, ghi chú và hai cột IPA. Âm tiết đã có trong kho được so tự động với các dòng cũ, không thấy lệch. 22 âm tiết mới (trong đó có quẹo, kiểng, thớt, kẹt, xoay) được đối chiếu bằng tay với quy ước ở spec 27. Thêm liên kết `variant_of` từ kẹt xe tới tắc đường và từ góc đường tới góc phố; góc đường có thêm ghi chú vùng. Không sửa dòng cũ.

### Giới hạn

- Chưa có audio. Mọi IPA Bắc và Nam vẫn là nháp; việc đối chiếu quy ước không phải kiểm định ngữ âm.
- Chưa có người bản ngữ miền Nam hay biên dịch viên kiểm tra. 56 mục vẫn ở trạng thái `DRAFT_UNREVIEWED`.
- CSV 07 nêu trọng tâm ngữ âm n/ng và d/v/gi giọng Nam. Bài có nhiều từ chứa các âm này nhưng chưa có hoạt động nghe riêng; cần bổ sung khi mở lại audio.
- Xích lô, xe số, xe tay ga và máy may chỉ xuất hiện trong thoại hoặc câu hỏi của một slide; nên ôn lại ở bài sau.
- Ảnh, cảnh 3D, đạo cụ và ánh xạ runtime chưa được xác nhận.

Validator 28 đạt 0 lỗi, 2 cảnh báo: “cây” trong cây xăng và cây kiểng xuất hiện trước phiên dạy nghĩa thực vật, chấp nhận được. Audit 32 báo 0 mục từ mới thiếu trong lời thoại/tương tác của node này.
