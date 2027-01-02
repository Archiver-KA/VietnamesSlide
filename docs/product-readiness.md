# Easy Viet · Điều kiện phát hành v1.0

**Chưa đủ điều kiện phát hành.** Mốc đối chiếu ngày 29/12/2026 là [main 560357d](https://github.com/Archiver-KA/Easy-Viet/commit/560357d3ba46245d42a0ca5d3336bbe1963b7430) sau [#13](https://github.com/Archiver-KA/Easy-Viet/pull/13), [#14](https://github.com/Archiver-KA/Easy-Viet/pull/14), [#15](https://github.com/Archiver-KA/Easy-Viet/pull/15) và [#16](https://github.com/Archiver-KA/Easy-Viet/pull/16). Web đã chạy cục bộ. Chưa nghiệm thu staging, nội dung phát hành, thanh toán thật, iOS hoặc Android.

Tài liệu này theo dõi việc còn mở và bằng chứng đóng việc. [Spec 41](specs/41_implementation_dependency_plan.md) quy định thứ tự triển khai. Các đặc tả được dẫn ở từng dòng quyết định hành vi. Việc gộp mã không cấp quyền triển khai, xuất bản hoặc thay đổi schema.

## Phạm vi cần nghiệm thu

| Phạm vi | Node | Buổi | Slide | Mục từ |
|---|---:|---:|---:|---:|
| [v1.0](specs/13_curriculum_syllabus_v1.0.md) | 7 FREE + 12 PRO | 170 | 1.020 | 315 FREE + 1.045 PRO |
| [Toàn bộ giáo trình](../content/sources/07_Master_Curriculum_Nodes_A1_to_C2.csv) | 51 | 583 | 3.498 | 4.591 |

API hiện lọc v1.0 và yêu cầu cả node lẫn tuyến đã xuất bản. Đã diễn tập nhập và quay lui 19 node ở dạng văn bản và lựa chọn trên PostgreSQL tạm. 29 bài viết S06 không tính điểm. Chưa có bằng chứng nhập và chạy đủ 19 node từ một gói nội dung đã duyệt. Công cụ kiểm tra xuất bản từ vựng hiện xét toàn bộ danh mục.

## P0 trong repo

Thứ tự dưới đây ưu tiên rủi ro mất dữ liệu và nội dung chưa đủ điều kiện. Các ô trống đều còn mở. Xem [bằng chứng P0](#bằng-chứng-p0-cục-bộ-ngày-29122026).

| Việc | Bước tiếp theo | Bằng chứng để đóng |
|---|---|---|
| [ ] 1. Kiểm duyệt bài và từ | Đã xuất danh sách theo [27](specs/27_vocabulary_catalog_spec.md) và phân loại tín hiệu theo [41](specs/41_implementation_dependency_plan.md). Chờ duyệt 315 mục FREE trước, tiếp theo 1.045 mục PRO và xử lý nhiễu trùng. | Lưu quyết định biên tập theo mục. Nếu đổi JSON, có duyệt sư phạm độc lập khớp SHA mới. Chạy lại kiểm tra nội dung và đáp án. |
| [ ] 2. Hợp đồng xuất bản | Đã kiểm tra bản văn bản cục bộ. Chờ duyệt hợp đồng đa phương tiện, giải quyết 6 scene thiếu và chọn cách duy trì phiên bản của lượt đang mở khi phát hành. | Có schema được duyệt, kiểm tra kiểu và dữ liệu, thử nhập lại cùng bản và quay lui trên DB dùng một lần. Bản lỗi bị từ chối, không lộ đáp án, không mất điểm tốt nhất, lịch ôn hoặc trừ quota lần hai. |
| [ ] 3. Bản địa hóa và giao diện | Đã kiểm thử 54 trạng thái web và nghĩa từ bốn ngôn ngữ. Còn nghiệm thu theo [01](specs/01_system_architecture_and_tech_spec.md), [05](specs/05_design_style_guide.md) và [40](specs/40_cross_platform_acceptance_tests.md). Hiện lựa chọn ngôn ngữ dùng cho nghĩa từ, giao diện còn chuỗi tiếng Anh và giọng tham chiếu là miền Bắc. | Có bằng chứng cho EN/JA/KO/ZH, giữ nguyên tiếng Việt đích, kiểm tra ký tự, font, bàn phím, trình đọc màn hình, lịch, biểu đồ, hai giao diện và xoay màn hình. Duyệt ảnh chuẩn và sai số trước khi kết luận khớp hình. |
| [ ] 4. Độ tin cậy web | Đã đo một đợt gửi đồng thời và kiểm tra phục hồi trên loopback. Còn thử tải kéo dài và duyệt giới hạn theo [10](specs/10_invariant_and_state_transition.md) và [25](specs/25_runtime_security_performance_retry_resilience.md). | Có giới hạn dịch vụ được duyệt từ số đo, kiểm thử tải và phục hồi đạt. Đối chiếu một biên nhận cho mỗi lượt gửi hợp lệ, tách tài khoản, không tự gửi lại thao tác ghi. Có dấu vết lỗi đã loại dữ liệu nhạy cảm. |

## Việc cần đầu vào hoặc môi trường riêng

| Việc | Đang chờ | Điều kiện nghiệm thu |
|---|---|---|
| [ ] 5. Ngôn ngữ và audio | Chuyên gia duyệt nghĩa, ví dụ, bốn bản dịch và IPA Bắc/Nam. Audio tiếp tục hoãn đến khi có quyết định mở lại, quyền sử dụng và kế hoạch giọng theo [35](specs/35_curriculum_handoff.md). | Có hồ sơ duyệt gắn đúng phiên bản, tài sản thật và kiểm tra `--publish-ready` đạt. Cả 4.591 mục hiện bị chặn. Không seed bản nháp. |
| [ ] 6. Web staging | Cần origin HTTPS, cấu hình Google OAuth và kết nối server riêng qua kho bí mật theo [hướng dẫn web](../apps/web/README.md). [B6](../packages/db/README.md) ghi nhận 18 bảng riêng có RLS tại lần kiểm tra trước. | Kiểm tra cấu hình, sau đó thử đồng ý, hủy, đăng nhập lại, thu hồi phiên và ghi/đọc theo tài khoản trên môi trường được phép. Xác minh quyền DB và khôi phục bản sao. Không chạy lại ba migration hoặc đưa fixture lên Supabase. |
| [ ] 7. Cảnh và tài sản | Chốt metadata camera, giới hạn và bộ mẫu theo [17](specs/17_scene_graph_and_runtime_contract.md), [19](specs/19_svg_asset_compiler_and_pipeline.md) và [37](specs/37_adaptive_viewport_and_2_5d_projection.md). | Manifest có phiên bản, hash và nguồn tài sản. Kiểm tra vẽ và nhận chạm cùng phép biến đổi, Back, xoay, mất tài sản, cache theo người dùng. Đo theo [23](specs/23_rendering_performance_budget.md) và [24](specs/24_renderer_acceptance_tests.md) trước quyết định PixiJS. |
| [ ] 8. Thanh toán | Creem hiện chỉ giả lập trên máy cục bộ. Chờ xác minh hợp đồng nhà cung cấp, liên kết tài khoản, đối soát và đánh giá RevenueCat theo [38](specs/38_platform_adapter_contract.md) và [39](specs/39_build_release_and_store_compliance.md). | Kiểm tra môi trường thử của nhà cung cấp cho mua, gia hạn, sự kiện trùng hoặc đến muộn, đổi nhà cung cấp, hoàn tiền, khôi phục và xung đột chủ sở hữu. Đối chiếu quyền và quota với [10](specs/10_invariant_and_state_transition.md). Giữ thanh toán thật tắt trong khi chờ. |
| [ ] 9. iOS và Android | [Mobile](../apps/mobile/README.md) mới có khung. Chờ kiểm tra tương thích Vite, Capacitor, Xcode, Android và chốt trao đổi phiên native theo [38](specs/38_platform_adapter_contract.md). | Ghi riêng cho mỗi nền tảng phiên bản đã khóa, bản ký và thiết bị thật. Kiểm tra OAuth, lưu và thu hồi phiên, nền/khôi phục, ngang/dọc, mất mạng và quyền mua. Nghiệm thu từng cửa hàng theo [39](specs/39_build_release_and_store_compliance.md). |

## Ghi nhận kiểm thử và quyết định phát hành

- Node 24.22.3, Next.js 16.5.3, TypeScript và phép chiếu schema đạt. PostgreSQL 17.12 cục bộ áp dụng ba migration, chạy lần hai không còn thay đổi, không lệch schema và bài SQL kết thúc bằng rollback.
- Web/server đạt 11/11 với bản dựng Next mới, Google và Creem giả lập. Chromium 143 đi qua 54 trạng thái. Bộ UI riêng đạt 864 bố cục, 6 luồng và bài kiểm thử thành phần bài tập ở cả hai chế độ.
- Kiểm thử giáo trình và cấu hình staging đạt 4/4. 50/50 hash sư phạm còn khớp tại mốc 29/12/2026. Bài `node_sg_l2_street_directions` thêm ngày 02/01/2027 thuộc v1.1 và đã qua review sư phạm AI độc lập, nên `check-content.mjs` báo đủ 51/51 hash. Các kiểm tra này chưa xác thực thông tin đăng nhập thật, ảnh chuẩn, ngữ âm, khả năng chịu tải hay thiết bị native.

Chạy thủ công từ gốc repo. CI tiếp tục tạm hoãn. Lệnh cuối đang trả mã 1 do thiếu duyệt. Khi xét xuất bản phải trả mã 0.

```sh
node packages/db/project-schema.mjs --check
node --test tools/curriculum/27_review_queue.test.mjs tools/curriculum/30_consistency.test.mjs apps/web/tests/staging.mjs
node tools/workspace/check-content.mjs
node tools/curriculum/34_audit_mcq_distractors.mjs --markdown
node tools/curriculum/27_validate_vocabulary.mjs --complete
node tools/curriculum/27_validate_vocabulary.mjs --publish-ready
```

Các bước dựng và kiểm thử tích hợp nằm tại [web](../apps/web/README.md), [DB](../packages/db/README.md) và [UI](../packages/ui/README.md). Chỉ dùng DB cục bộ tách biệt cho smoke test.

Khi thay đổi một hạng mục, cập nhật dòng tương ứng trong cùng PR. Ghi ngày, SHA, phiên bản nội dung, nền tảng, môi trường, phép thử, kết quả và đường dẫn bằng chứng đã ẩn bí mật. Mở lại mục khi bằng chứng không còn khớp. Trước khi phát hành, ghi riêng quyết định cho web, iOS và Android kèm bản có thể quay lui, kết quả diễn tập phục hồi và các lỗi còn mở. Giữ trạng thái chặn nếu bất kỳ điều kiện áp dụng nào chưa đạt.

## Bằng chứng P0 cục bộ ngày 29/12/2026

[Mã kiểm thử a0eaa03](https://github.com/Archiver-KA/Easy-Viet/commit/a0eaa03575c86209afcc8cab56a202ab476ca6c4) trên nền [main 560357d](https://github.com/Archiver-KA/Easy-Viet/commit/560357d3ba46245d42a0ca5d3336bbe1963b7430). Cây Git của thư mục `content` giữ nguyên ở `c873ecb446692efa11ca809667a932a466d651e0`. Các kết quả chỉ áp dụng cho bản này.

### 1. Biên tập

| Thứ tự trong JSONL | Phạm vi theo master 07 | Tổng | Có hội thoại trực tiếp | Phải mở lại đề, lựa chọn hoặc tương tác |
|---|---|---:|---:|---:|
| 1–315 | v1.0 FREE | 315 | 278 | 37 |
| 316–1.360 | v1.0 PRO | 1.045 | 824 | 221 |
| 1.361–4.535 | Đợt sau | 3.175 | 2.640 | 535 |

Mỗi dòng giữ nguyên ID, ngữ cảnh, bản thảo, SHA của hàng và SHA bài. Tất cả 4.535 mục chờ duyệt nghĩa và IPA hai miền, audio hoãn. Không lấy phương án nhiễu làm ví dụ. SHA-256 của toàn bộ đầu ra UTF-8 có LF cuối dòng là `4f28facbc23b5a7ca343a44c9d4b3f136a333d5ef8620f2886f845850193155f`. Xem [ghi chú theo slide](#ghi-chú-theo-slide).

### 2. Phạm vi hợp đồng

| Đối tượng | Giá trị đã kiểm tra | Điều kiện còn mở |
|---|---|---|
| [03](specs/03_node_graph_and_slide_schema.txt) và [03b](specs/03b_shared_types.ts) | Enum và quan hệ được đối chiếu qua Prisma, master 07 và [bài thử nhập](../apps/web/tests/smoke.mjs). Chỉ dùng bản văn bản `ev.web.v1`, 6 bước mỗi buổi, 0 hoặc 10 đơn vị mỗi bước. | Cần duyệt schema phát hành có nội dung đa phương tiện, bản dịch, scene và hotspot. Không sử dụng dữ liệu mẫu trong spec để xuất bản. |
| [Bộ đọc](../apps/web/src/server/content.ts) | Trước khi trả lời, bước chỉ có `slideId, planId, type, titleVi, dialogue, promptVi, choices`. Chỉ trả ID và chữ của lựa chọn, người nói và lời thoại. | Khóa, đáp án tham chiếu, tiêu chí và biên nhận ở server. Phản hồi học tập được trả sau khi chấp nhận. 29 bài viết S06 không tính điểm, bản nháp ở client. |
| [Phiên bản](../apps/web/src/server/learning.ts) | SHA-256 của JSON gồm ID node, điểm tối đa và slide theo thứ tự đọc từ PostgreSQL. Không lấy hash bài biên tập thay hash này. | Mã phiên bản chưa bao phủ ngưỡng, tài sản và metadata node. Chưa có quy trình phát hành song song hai bản. |
| Giao dịch thử | 19 node, 170 buổi, 1.020 slide, tuyến và node đều ẩn. Nhập lại cùng dữ liệu không tạo bản ghi mới. Lô sai khóa và bản khác dưới cùng ID đều bị từ chối. Sau từng lần quay lui, số tuyến, node và slide bằng 0. | Đây là phép thử bằng dữ liệu tạm, chưa phải nhập gói phát hành hay khôi phục bản sao production. |

Trường `sceneAssetId` bắt buộc ở DB. Bốn node thiếu trường là `node_pre_alphabet_tones`, `node_pre_spelling_telex`, `node_life_time_schedule`, `node_boss_a1_checkpoint`. Hai node có giá trị null là `node_ha_l4_cham_heritage` và `node_hn_l4_craft_village`. Chỉ bài thử dùng `test-only-missing-scene`, tiêu đề bản địa hóa và danh sách hotspot rỗng. Không chuyển các giá trị này vào gói phát hành.

### 3. Web và khả năng tiếp cận

[Kiểm thử Chromium](../apps/web/tests/browser.mjs) đi qua 54 trạng thái, kiểm tra tên truy cập của nút, ô tìm kiếm, ô văn bản và thanh tiến trình. Đo tràn ngang ở 8 kích thước và 2 giao diện. Trên lịch dùng Tab và Space chọn ngày, kiểm tra mô tả đủ ngày và trạng thái sau xoay. Đối chiếu phút, buổi và XP của biểu đồ với văn bản hỗ trợ.

Đổi ngôn ngữ bằng bàn phím trước khi chấm cùng một thẻ thử. Giữ nguyên “xin chào” với `lang=vi`. Kiểm tra nghĩa EN, JA, KO, ZH và font thực tế trên Chromium 143 Linux. EN và VI dùng Inter. JA, KO và ZH lần lượt dùng Noto Sans CJK JP, KR và SC. Các lần xem không tạo lượt ôn. Chấm một lần tạo đúng một lượt ôn.

Giao diện vẫn là tiếng Anh. [01](specs/01_system_architecture_and_tech_spec.md) tách UI locale khỏi ngôn ngữ nghĩa từ. Chưa khóa phiên bản next-intl, chưa duyệt chuỗi UI bốn ngôn ngữ. Kiểm tra DOM và font cục bộ chưa nghiệm thu VoiceOver, TalkBack, SF Pro trên thiết bị hoặc sai số ảnh chuẩn.

### 4. Giao dịch và phục hồi

| Phép thử | Kết quả |
|---|---|
| 12 POST giống nhau cùng revision trên loopback | Một biên nhận, một bước tiến. Thời gian từ lúc gửi tới khi đọc phản hồi, xếp tăng dần, lấy mẫu thứ 6 và 12. p50 248 ms, p95 346 ms trong một lần chạy cục bộ. |
| Hai đáp án khác nhau cùng revision | Một 200 và một 409. Gửi lại đáp án được nhận trả cùng kết quả, không tăng phạt. |
| Đổi tiêu đề slide trong [lượt PRO đang mở](../apps/web/tests/billing.mjs) | Mở bằng cả hai phiên bản trả 409 CONTENT_CHANGED. Gửi theo bản cũ trả CONTENT_CHANGED, gắn bản mới vào lượt cũ trả STALE_ATTEMPT. Khôi phục nội dung gốc trả đúng lượt trước đó. Điểm tốt nhất, biên nhận, lịch ôn và quyền giữ nguyên, quota đã dùng vẫn là 1. |
| Hết phiên, khác chủ, mất mạng hoặc mất phản hồi | Phiên hết hạn trả 401. Tài khoản khác không dùng được lượt học hoặc thẻ. Offline không ghi. Khi mất phản hồi sau commit, đọc lại thấy đúng một lần phạt. Không tự gửi lại. |

Đã loại đoạn trích nội dung trang và thân phản hồi khỏi thông báo lỗi kiểm thử. Không đưa cookie, khóa, câu trả lời hay dữ liệu cá nhân vào số đo. Chưa đo tải kéo dài trên môi trường đích hoặc duyệt giới hạn dịch vụ theo [25](specs/25_runtime_security_performance_retry_resilience.md).

### Ghi chú theo slide

Đối chiếu [công cụ 34](../tools/curriculum/34_audit_mcq_distractors.mjs) và [kiểm tra trùng trong câu](../tools/curriculum/30_consistency.test.mjs). Có 14 lượt lặp đề, 54 lượt lặp nhiễu, 43 câu có hai nhiễu chứa từ tuyệt đối và một câu trùng lựa chọn. Các tín hiệu có thể giao nhau. Các đề xuất dưới đây chưa được duyệt sư phạm. Khi SHA bài thay đổi, rà lại các dòng liên quan.

| Node | Tín hiệu | Slide | Đề xuất biên tập |
|---|---|---|---|
| node_hn_l1_old_quarter | Lặp nhiễu “Hàn Quốc” | P002-S02, P002-S03, P003-S02 | Đề nghị thay một quốc tịch để tránh học thuộc vị trí nhiễu. |
| node_ha_l1_ancient_town | Cặp tuyệt đối | P003-S04, P003-S06 | Giữ mục tiêu xin phép chụp ảnh. Thử đối chiếu thời điểm hỏi, đối tượng được hỏi để giảm gợi ý. |
| node_pre_alphabet_tones | Lặp nhiễu “mả” | P002-S03, P002-S05, P002-S06 | Giữ tạm cặp tối thiểu để đo phân biệt thanh điệu. |
| node_pre_alphabet_tones | Lặp nhiễu “má” | P002-S02, P002-S03, P002-S06 | Giữ tạm cặp tối thiểu để đo phân biệt thanh điệu. |
| node_sg_l2_pay_bill | Lặp đề | P001-S05, P002-S05, P003-S05, P004-S05, P005-S05, P006-S05, P007-S05 | Giữ tạm chỉ dẫn xếp câu ổn định. Đối chiếu phần câu cần xếp theo buổi. |
| node_sg_l3_phin_brew | Cặp tuyệt đối | P012-S05 | Giữ để duyệt. “Đổi luôn” chỉ hành động tiếp theo. Rà độ hợp lý của nhiễu về việc cân bột. |
| node_hn_l2_order_pho | Lặp nhiễu “thanh hỏi” | P005-S02, P006-S02, P007-S02, P008-S02, P009-S02 | Giữ tạm các tên thanh thuộc tập đóng sáu thanh. Duyệt phân bố đáp án trong từng buổi. |
| node_hn_l2_order_pho | Lặp nhiễu “thanh huyền” | P001-S02, P005-S02, P006-S02, P007-S02, P008-S02 | Giữ tạm các tên thanh thuộc tập đóng sáu thanh. Duyệt phân bố đáp án trong từng buổi. |
| node_hn_l2_order_pho | Lặp nhiễu “thanh nặng” | P001-S02, P005-S02, P006-S02, P007-S02, P008-S02 | Giữ tạm các tên thanh thuộc tập đóng sáu thanh. Duyệt phân bố đáp án trong từng buổi. |
| node_hn_l2_order_pho | Lặp nhiễu “thanh ngã” | P001-S02, P005-S02, P006-S02, P007-S02, P008-S02 | Giữ tạm các tên thanh thuộc tập đóng sáu thanh. Duyệt phân bố đáp án trong từng buổi. |
| node_hn_l2_order_pho | Lặp nhiễu “thanh ngang” | P001-S02, P005-S02, P006-S02, P008-S02 | Giữ tạm các tên thanh thuộc tập đóng sáu thanh. Duyệt phân bố đáp án trong từng buổi. |
| node_hn_l2_order_pho | Lặp nhiễu “thanh sắc” | P001-S02, P007-S02, P009-S02 | Giữ tạm các tên thanh thuộc tập đóng sáu thanh. Duyệt phân bố đáp án trong từng buổi. |
| node_hn_l2_direction | Lặp đề | P001-S05, P002-S05, P003-S05, P004-S05, P005-S05, P006-S05, P007-S05 | Giữ tạm chỉ dẫn xếp câu ổn định. Đối chiếu phần câu cần xếp theo buổi. |
| node_hn_l3_local_market | Trùng trong câu | P002-S04 | Chặn sửa tự động. o1 và o2 cùng lặp lại câu hỏi trước. Đề xuất thay riêng o2 theo 41 bằng “Vậy cô cho cháu thêm hai quả trứng nhé.” Cần kiểm tra lại lời thoại và duyệt SHA mới. |
| node_hn_l3_local_market | Cặp tuyệt đối | P011-S06 | Đề nghị hai lời từ chối có độ lịch sự tương đương để đo lý do ngân sách. “Lấy luôn” không tự nó là lượng từ tuyệt đối. |
| node_hn_l4_craft_village | Cặp tuyệt đối | P013-S05 | Giữ bước quan sát mặt bánh. Dùng một sai biệt cụ thể về thứ tự đo thay cho quy tắc mọi mẻ. |
| node_ha_l4_cham_heritage | Cặp tuyệt đối | P009-S02, P009-S05, P011-S05, P013-S05 | Giới hạn chủ thể theo người kể, mục đích lưu bản ghi và nội dung biển. Loại suy diễn áp dụng cho cả cộng đồng. |
| node_hl_l1_harbor_checkin | Lặp nhiễu “Ba vé” | P005-S03, P005-S06, P006-S06 | Soát số vé theo từng lượt, đề nghị đổi giá trị nhiễu ở lượt chuyển giao. |
| node_cul_l1_tet_holiday | Cặp tuyệt đối | P005-S03, P013-S03 | Thu hẹp lời kể về một gia đình. Tránh suy rộng thứ tự công việc thành tập quán chung. |
| node_soc_l1_news_reading | Cặp tuyệt đối | P005-S04, P010-S03 | Giới hạn chủ thể phát ngôn. Tách thông cáo, tin báo và phản hồi từng khách. |
| node_mt_l3_coconut_candy | Cặp tuyệt đối | P003-S03 | Cần duyệt chuyên môn. Tách thông tin ghi trên nhãn khỏi suy đoán về thành phần. |
| node_mt_l4_flood_season | Cặp tuyệt đối | P007-S03, P009-S05, P016-S02 | Giới hạn câu theo vị trí người quan sát, số hộ và từng tác động của mùa nước. |
| node_hl_l2_kayaking_safety | Cặp tuyệt đối | P008-S04, P009-S02, P010-S05 | Soát phạm vi biển cấm, mốc giờ, điều kiện vào phòng. Không dùng nhiễu như hướng dẫn an toàn. |
| node_hl_l4_karst_geology | Cặp tuyệt đối | P012-S06, P016-S05 | Sửa phạm vi khẳng định theo chi tiết nhìn thấy trên ảnh và ghi trong phiếu. |
| node_sg_l3_rent_apartment | Cặp tuyệt đối | P011-S04 | Đề nghị giữ cùng cấu trúc điều kiện và từ vựng kích thước ở các lựa chọn. |
| node_biz_l2_tech_meeting | Cặp tuyệt đối | P006-S03, P008-S02 | Sửa cách quy kết lỗi đồng bộ và mức rủi ro. Giữ hai nguyên nhân gần nhau. |
| node_biz_l3_negotiation | Cặp tuyệt đối | P008-S02 | Sửa nhiễu để phân biệt điều kiện chất lượng với chấp thuận tạm ứng. |
| node_biz_l4_startup_pitch | Cặp tuyệt đối | P002-S03, P005-S02, P007-S03, P011-S03 | Tách người dùng, người trả tiền, quy mô thị trường, doanh thu và nguyên nhân bỏ dùng. Tránh hai suy luận cùng tuyệt đối. |
| node_cul_l2_proverbs_idioms | Cặp tuyệt đối | P007-S03, P009-S03 | Dùng cách hiểu gần nghĩa trong ngữ cảnh thay cho kết luận về mọi thành viên. |
| node_cul_l4_kieu_literature | Cặp tuyệt đối | P002-S02, P004-S02, P008-S02, P012-S03, P019-S03 | Sửa bốn cặp đầu theo bằng chứng văn bản. Riêng P019-S03 giữ để duyệt vì “chắc chắn” chỉ mức độ nhận thức đang được hỏi. |
| node_sp_l1_hue_royal | Cặp tuyệt đối | P008-S05, P010-S05, P012-S04, P012-S05 | Tách nhạc và nghi thức, chức năng từng nhạc khí, phát âm và sắc thái trang trọng. Sửa các khái quát hóa. |
| node_life_grab_qr | Lặp nhiễu “đánh giá” | P002-S03, P006-S05, P008-S02, P008-S03, P008-S04, P008-S05 | Giữ từ chỉ trường dữ liệu. Rà riêng “đánh giá” ở P008 để tránh loại trừ theo tần suất. |
| node_life_grab_qr | Lặp nhiễu “điểm đến” | P003-S03, P005-S03, P007-S05 | Giữ từ chỉ trường dữ liệu. Rà riêng “đánh giá” ở P008 để tránh loại trừ theo tần suất. |
| node_life_grab_qr | Lặp nhiễu “màu xe” | P002-S06, P003-S04, P005-S04 | Giữ từ chỉ trường dữ liệu. Rà riêng “đánh giá” ở P008 để tránh loại trừ theo tần suất. |
| node_life_grab_qr | Lặp nhiễu “mật khẩu” | P002-S06, P004-S03, P005-S02 | Giữ từ chỉ trường dữ liệu. Rà riêng “đánh giá” ở P008 để tránh loại trừ theo tần suất. |
| node_boss_b1_b2_checkpoint | Cặp tuyệt đối | P001-S04, P001-S05 | Giữ điều kiện mưa. Đề nghị đổi nhiễu về thời gian và chi phí mà vẫn giữ điều kiện. |
