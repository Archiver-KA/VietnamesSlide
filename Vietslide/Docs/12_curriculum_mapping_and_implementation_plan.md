# Kế hoạch: Xây dựng bộ giáo trình CEFR & mapping vào hệ thống VietSlide

**Mục tiêu:** Có bộ giáo trình Tiếng Việt cho người nước ngoài đầy đủ (Pre-A1 → C2, chuẩn Thông tư 17/2015/TT-BGDĐT tương thích CEFR), đúng 50 node / 11 arc theo `07_Master_Curriculum_Nodes_A1_to_C2.csv`, và mapping chính xác, nhất quán vào hệ thống hiện có (schema Prisma, slide-as-code, mastery gate, quota, payment).

**Ngôn ngữ giao diện:** ja / ko / en (i18n); nội dung mục tiêu là tiếng Việt bất biến.

---

## 1. Hiện trạng có sẵn (kể từ C:\Vietslide\Docs)

| Tệp | Vai trò | Trạng thái |
|-----|---------|------------|
| `01_system_architecture_and_tech_spec.md` | Kiến trúc, luồng nghiệp vụ, mastery gate 70–80%, unlock gate, Creem quota | Đã có |
| `02_database_schema.txt` | Prisma schema: StoryArc, MapNode, LessonSlide, UserNodeProgress, VocabItem, UserVocabCard, SubscriptionEntitlement, ArcPurchase, PaymentEvent | Đã có |
| `03_node_graph_and_slide_schema.txt` | TS interface MapNodeSchema + 5 slideType + sample JSON | Đã có |
| `03b_shared_types.ts` | Shared TS types đồng bộ Prisma | Đã có |
| `06_master_cefr_curriculum_blueprint.md` | Blueprint CEFR Pre-A1→C2, 5 giai đoạn phát hành, 50 node, mục tiêu/ngữ pháp/âm thanh mỗi cấp | Đã có |
| `07_Master_Curriculum_Nodes_A1_to_C2.csv` | Định danh 50 node (node_id, arc, parent, layer, cefr_level, release_phase, tier, threshold, vocab_target_count, asset_strategy) | Đã có |
| `04_MVP_Content_and_Asset_Matrix.csv` | Ma trận nội dung + asset chỉ **16/50 node** (chỉ v1.0 MVP) | Chưa đầy |
| `05_design_style_guide.md` | Chuẩn vector, màu sắc, viewBox SVG, quy ước ID hotspot, prompt pipeline asset | Đã có |
| `08_svg_production_sop_and_prompts.md` | SOP sản xuất SVG | Đã có (tham chiếu) |
| `09_character_rig_system.md` | Hệ thống rig nhân vật | Đã có (tham chiếu) |
| `10_invariant_and_state_transition.md` | Invariant MG-01..07, MQ-01..07, PW-01..06, unlock gate, checklist triển khai | Đã có |
| `11_state_diagrams.mmd` | Sơ đồ trạng thái mastery gate, quota, webhook, ER diagram | Đã có |
| `Character/cartoon-character-motion-design/` | Asset nhân vật rig | Đã có |

---

## 2. Khoảng trống phải điền trước khi "mapping chính xác" (Gaps)

| Mã | Vấn đề | Hệ quả nếu bỏ qua |
|----|--------|-------------------|
| **G1** | Schema `CefrLevel` chỉ A1–C2, không có **Pre-A1**; CSV gán 2 node nhập môn (`node_pre_alphabet_tones`, `node_pre_spelling_telex`) là cefr_level=A1, layer=0 | Lệch chuẩn blueprint; capa nivea pre-A1 không phân loại được trong DB |
| **G2** | `VocabItem` không có trường `introduced_in_node_id` và không có bảng liên kết vocab–node | Quy tắc blueprint #2 ("mỗi từ chỉ khai sinh 1 node, không tạo thẻ FSRS mới ở node cao hơn") không ép được ở DB |
| **G3** | Chưa có chi tiết giáo trình **cấp slide**: slideType, hội thoại, từ vựng/giới thiệu mỗi slide, audioUrl, token, asset cần cho mỗi node | Không thể sinh LessonSlide seed; giáo viên/nhà sản xuất không biết soạn gì cho từng node |
| **G4** | `04_MVP_Content_and_Asset_Matrix.csv` chỉ 16 node; còn 34 node thiếu scene_asset, character, prop, slide_count, vocab_count | Sản xuất asset dừng lại ở nửa bộ |
| **G5** | Chưa có file seed/migration tự động sinh `StoryArc → MapNode → LessonSlide → VocabItem` từ CSV 07 | Mapping thủ công dễ sai, khó tái tạo khi phát hành v1.1/v2.0 |
| **G6** | Chưa có công cụ validate tính nhất quán `CSV ↔ DB ↔ schema` (node_id immutable, vocab 1 node khai sinh, maxScore = Σ slide.maxPoints, hotspot targetNodeId tồn tại, chain cha→con, passThreshold ∈ [70,80]) | Lỗi mapping phát hiện sau khi publish, rất costly sửa vì `node_id` và `vocab_id` không bao giờ đổi (quy tắc #1) |
| **G7** | Blueprint nói "8 tuyến" nhưng CSV có **11 arc_id** khác nhau (bao gồm arc_foundation, arc_milestone) | Danh sách arc chính thức chưa thống nhất giữa tài liệu và dữ liệu |
| **G8** | "Internal Slide Studio" (công cụ soạn thảo giáo viên) nằm roadmap v2.0 | Có thể hoãn sau khi dữ liệu giáo trình v1.0 ổn định |

---

## 3. Chuẩn cần tuân thủ khi mapping

- **Năng lực:** Khung năng lực tiếng Việt 6 bậc (Thông tư 17/2015/TT-BGDĐT) + CEFR A1–C2, bổ sung module nhập môn âm thanh/Telex (Pre-A1, layer 0).
- **Mastery gate:** `passThresholdPct ∈ [70,80]` (mặc định 75), single source of truth là `MapNode.passThresholdPct`; `isPassed` recompute khi ngưỡng thay đổi (MG-01..07).
- **Quota & payment:** transaction atomic, idempotency `evt_id`, HMAC-SHA256 verify, Arc Purchase không tốn quota (MQ-01..07, PW-01..06).
- **Asset:** Style guide 05 (lineless flat, gradient 2.5D, Deep Indigo #1E1B4B, viewBox chuẩn 120×120 / 120×220 / 800×450, ID hotspot `hotspot_<ten>` + `data-target-node`); SOP 08; rig hệ thống 09.
- **Dữ liệu bất biến:** `node_id`, `vocab_id` không đổi sau khi publish; `maxScore` = SUM(slide.maxPoints), không tự ý thay đổi.

---

## 4. Kế hoạch 6 bước tiếp theo (ưu tiên: v1.0 MVP 20 node trước)

### Bước 1 — Gap audit & chuẩn hóa schema (làm ngay, tuần 1)
**Mục tiêu:** Cho DB chứa được toàn bộ thông tin giáo trình và chuẩn hóa danh sách arc.

Công việc:
1.1 Thêm giá trị `PRE_A1` vào enum `CefrLevel` trong `02_database_schema.txt` và `03b_shared_types.ts`; sửa 2 node nhập môn trong CSV về cefr_level=PRE_A1 (giữ layer=0).
1.2 Thêm trường `nodeId` (khóa ngoại → MapNode) vào `VocabItem`, hoặc tạo bảng junction `NodeVocab(nodeId, vocabId)` với ràng buộc mỗi vocab chỉ có 1 `introduced_in_node_id` (h đáp quy tắc blueprint #2).
1.3 So sánh và thống nhất danh sách arc chính thức: 11 `arc_id` trong CSV vs "8 tuyến" trong blueprint; ghi ra `Docs/15_arc_master_list.md` (arc_id, slug, tên, miền, release_phase, số node).
1.4 Ghi chênh lệch CSV 07 vs schema vào một bảng audit (để theo dõi xử lý).

**Deliverable:** Schema đã cập nhật; `15_arc_master_list.md`; bảng audit gap.

### Bước 2 — Xây chi tiết giáo trình cấp slide (tuần 2–4, bắt đầu 20 node v1.0)
**Mục tiêu:** Mỗi node có syllabus chi tiết đến từng slide.

Công việc cho mỗi node (theo thứ tự arc → layer):
2.1 Xác định danh sách slide (slideType, orderIndex, maxPoints) sao cho Σ maxPoints = maxScore của node.
2.2 Viết nội dung slide: tiêu đề (en/ja/ko), hội thoại tiếng Việt + bản dịch, token (word, ipa, tone, meaning, vocabId), từ vựng giới thiệu mới.
2.3 Gán `vocab_id` mới, đánh dấu `introduced_in_node_id` = node này; từ cũ tái sử dụng chỉ ở dạng đọc hiểu, không tạo thẻ FSRS mới.
2.4 Ghi asset cần: scene_asset, character_assets, prop_assets (đicho vào ma trận 04).
2.5 Ghi âm thanh: câu thoại chính, ví dụ âm thanh, audioUrl tạm (R2 placeholder).

**Deliverable:** `13_curriculum_syllabus_v1.0.md` (20 node MVP) và sau đó mở rộng toàn bộ 50 node (`13b_curriculum_syllabus_full.md`).

### Bước 3 — Hoàn thiện ma trận nội dung & asset 34 node còn thiếu (tuần 5–6)
**Mục tiêu:** `04_MVP_Content_and_Asset_Matrix.csv` đủ 50 dòng.

Công việc:
3.1 Bổ sung 34 node (không phải MVP) vào ma trận: slide_count, vocab_count, key_vocab_sample, required_scene_asset, required_character_assets, required_prop_assets.
3.2 Đánh dấu `asset_strategy` theo blueprint (open_source_recolor / custom_pipeline / opus_direct_svg).
3.3 Áp dụng style guide 05 + SOP 08 cho việc đặt tên asset và ID hotspot.

**Deliverable:** `04_MVP_Content_and_Asset_Matrix.csv` đã đầy 50 node (có thể đổi tên thành `16_curriculum_content_asset_matrix_full.csv`).

### Bước 4 — Viết seed/migration import CSV vào DB (tuần 7)
**Mục tiêu:** Mapping tự động, tái tạo được khi phát hành v1.1/v2.0.

Công việc:
4.1 Viết script seed (ví dụ `prisma/seed.ts`) đọc `07_Master_Curriculum_Nodes_A1_to_C2.csv` + ma trận asset → tạo `StoryArc`, `MapNode` (releasePhase đồng bộ cột release_phase), `LessonSlide`, `VocabItem`.
4.2 Đảm bảo `node_id`, `vocab_id` deterministic (không random cuid cho các id công khai nếu muốn tương thích CSV; nếu dùng cuid thì giữ bảng ánh xạ CSV-id ↔ cuid).
4.3 Chạy seed vào database test, kiểm tra số dòng: 11 arc, 50 node, slide tổng số, vocab tổng số.

**Deliverable:** File seed/migration; báo cáo số liệu sau seed.

### Bước 5 — Xây validator mapping (tuần 8)
**Mục tiêu:** Phát hiện sai mapping trước khi publish.

Công việc validator (`scripts/validate-curriculum.mjs`):
5.1 Kiểm tra `node_id` không trùng, `parent_node_id` tồn tại (trừ root), layer hợp lệ 0–4, `arc_id` có trong arc master.
5.2 Kiểm tra `passThresholdPct ∈ [70,80]`, `accessTier` ∈ {FREE, PRO}.
5.3 Kiểm tra `maxScore` của node = Σ `maxPoints` slide (nếu có slide seed).
5.4 Kiểm tra mỗi `vocab_id` chỉ có duy nhất 1 `introduced_in_node_id`; vocab của node cao hơn không được tạo thẻ FSRS mới (chỉ đọc hiểu).
5.5 Kiểm tra hotspot `targetNodeId` tồn tại; chain cha→con không bị ngắt (trừ layer 0).
5.6 Kiểm tra `releasePhase` trên MapNode đồng bộ với cột `release_phase` CSV.

**Deliverable:** Script validator + báo cáo validate (pass/fail chi tiết).

### Bước 6 — Triển khai theo giai đoạn phát hành & QA (tiếp theo sau v1.0 xong)
**Mục tiêu:** Publish đúng cam kết blueprint.

Công việc:
6.1 v1.0 MVP: 3 tuyến + nhập môn, 20 node, ~75 slide, ~360 vocab, ~95 vector asset; chạy validator; kiểm tra mastery gate 75%, unlock gate cha→con, quota, webhook Creem theo checklist `10_invariant_and_state_transition.md` mục 5.
6.2 v1.1: +14 node (Miền Tây, Hạ Long, Đời sống), micro ASR, giọng Miền Nam.
6.3 v2.0: +17 node (C1–C2), AI Roleplay Tutor, Slide Studio.

**Deliverable:** Mỗi phiên bản có báo cáo QA mastery gate / quota / payment trước khi `isPublished = true`.

---

## 5. Danh sách kiểm tra trước khi publish một giai đoạn

- [ ] `MapNode.passThresholdPct` có constraint DB `>= 70 AND <= 80`.
- [ ] `VectorHotspot` không tự định nghĩa `requiredParentPassPct` (lấy từ node cha).
- [ ] `UserNodeProgress.isPassed` được recompute khi `passThresholdPct` thay đổi.
- [ ] Unlock gate chạy trong `prisma.$transaction()` (kiểm tra mastery + entitlement + quota + tạo progress).
- [ ] Webhook Creem verify HMAC-SHA256 trước nghiệp vụ; idempotency theo `evt_id`.
- [ ] Arc Purchase không tăng `nodesUnlockedThisCycle`.
- [ ] `releasePhase` MapNode đồng bộ cột `release_phase` CSV 07.
- [ ] Validator bước 5 trả về pass toàn bộ.

---

## 6. Khuyến nghị bắt đầu ngay

**Bắt đầu từ Bước 1 (gap audit & chuẩn hóa schema)** — đây là điều kiện tiên quyết để bước 2–6 không phải làm lại. Phạm vi khuyên dùng: hoàn thiện **20 node v1.0 MVP trước**, rồi mở rộng sang 34 node còn thiếu (v1.1, v2.0).

Bạn muốn tôi bắt đầu bằng việc nào?
1. Cập nhật schema & arc master list (Bước 1)?
2. Soạn chi tiết syllabus 20 node MVP (Bước 2)?
3. Cả hai liên tiếp?

(Tất cả tài liệu tham khảo nằm trong `C:\Vietslide\Docs\`; file kế hoạch này tôi vừa lưu tại `C:\Vietslide\Docs\12_curriculum_mapping_and_implementation_plan.md`.)
