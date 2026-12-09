# Hệ thống Khuôn mẫu Nhân vật Vector (Modular Character Rig System)

Tài liệu quy chuẩn cấu trúc nhân vật hoạt hình vector cho dự án VietSlide, cho phép **1 file/component SVG duy nhất** hiển thị được cả **Toàn thân (Full-body)** lẫn **Chân dung (Portrait)**, thay đổi linh hoạt **độ tuổi, nghề nghiệp** và **6 biểu cảm** theo đúng style lineless của `05_Design_Style_Guide.md`.

## 1. Quy chuẩn Khung hình & Tọa độ (`viewBox` Camera System)

Để giữ tỷ lệ hoạt hình hiện đại (đầu hơi lớn giúp người học nhìn rõ biểu cảm trên màn hình điện thoại) và dùng chung 1 file cho cả 2 góc máy:

| Chế độ hiển thị (`camera_crop`) | Giá trị `viewBox` | Tỷ lệ & Ứng dụng |
| :--- | :--- | :--- |
| **Toàn thân (`full`)** | `0 0 120 220` | Dùng trong Slide bối cảnh (`IntroSceneSlide`), bản đồ hành trình và tương tác cảnh phố. |
| **Chân dung (`portrait`)** | `15 5 90 90` | Cắt cận cảnh phần đầu và cổ vai, dùng trong bong bóng hội thoại, thẻ xưng hô (`PronounMapSlide`) và bảng tổng kết. |

### Mốc Tọa độ Cố định trên Khung `120 × 220`
- **Vùng Đầu & Tóc:** Tâm đầu tại `(60, 50)`, bán kính mặt `r = 24` (nằm gọn trong `x: 36..84`, `y: 26..74`).
- **Vùng Cổ & Vai:** `y: 74..92`, rộng vai `x: 30..90`.
- **Vùng Thân & Tay (`outfit`):** `y: 92..152`.
- **Vùng Chân & Giày:** `y: 152..212`.

## 2. Cấu trúc Phân lớp SVG Chuẩn (`<g>` Layer Hierarchy)

Mọi nhân vật đều dùng chung cấu trúc `<g>` theo thứ tự từ sau ra trước để React/Framer Motion điều khiển thống nhất:

```xml
<svg viewBox="0 0 120 220" className="select-none">
  <defs>
    <!-- Dùng chung Linear Gradient từ 05_Design_Style_Guide.md -->
  </defs>
  <g id="char_shadow_ground" />        <!-- Bóng elip dưới chân (ẩn khi crop portrait) -->
  <g id="char_hair_back" />            <!-- Tóc sau / búi tóc -->
  <g id="char_legs" />                 <!-- Quần / váy / giày -->
  <g id="char_torso_base" />           <!-- Thân & cổ -->
  <g id="char_outfit" />               <!-- Lớp trang phục nghề nghiệp (swappable) -->
  <g id="char_arms" />                 <!-- Tay (cầm đồ vật hoặc vẫy chào) -->
  <g id="char_head">
    <g id="head_shape" />              <!-- Khuôn mặt, tai, má hồng, nếp nhăn (nếu elder) -->
    <g id="face_eyes" />               <!-- Mắt (bật/tắt theo mood) -->
    <g id="face_mouth" />              <!-- Miệng (đổi path theo mood) -->
    <g id="char_hair_front" />         <!-- Tóc mái -->
    <g id="char_headgear" />           <!-- Nón lá, mũ kê-pi, mũ bảo hộ, mũ du lịch -->
  </g>
  <g id="char_status_badge" />         <!-- Huy hiệu ✓ hoặc ? khi chấm điểm -->
</svg>
```

## 3. Quy chuẩn 4 Nhóm Tuổi & Vai vế Xưng hô (`base_rig`)

| Mã `base_rig` | Độ tuổi & Đặc điểm hình thể | Gợi ý xưng hô Tiếng Việt | Nhân vật đại diện MVP |
| :--- | :--- | :--- | :--- |
| **`rig_kid`** | ~10 tuổi; tỷ lệ đầu lớn hơn nhẹ, má tròn, dáng thấp hơn (`scale: 0.85`). | *Em / Cháu / Con* | Bé học sinh / Em nhỏ |
| **`rig_young_m` / `rig_young_f`** | 20–32 tuổi; dáng cân đối, tóc gọn hiện đại, da sáng mịn. | *Tôi – Bạn*, *Anh/Chị – Em* | **Alex** (du khách), **Chi Mai** (Hội An), **Anh Hùng** (Hà Nội) |
| **`rig_mid_m` / `rig_mid_f`** | 40–55 tuổi; vai hơi rộng hơn, tóc búi/chải nếp, có nét chững chạc. | *Cô / Chú* $\leftrightarrow$ *Cháu* | **Cô Lan** (cà phê), **Bác sĩ**, **Công an**, **Công nhân** |
| **`rig_elder_m` / `rig_elder_f`** | 60+ tuổi; tóc bạc (`#CBD5E1`), thêm 2 nét cong nhẹ ở khóe mắt/má. | *Ông / Bà / Bác* $\leftrightarrow$ *Cháu* | **Bác nông dân** (Tây Nguyên), **Nghệ nhân** (Làng nghề) |

## 4. Bộ 6 Biểu cảm Chuẩn (`face_state`)

| `face_state` | Mô tả SVG (`face_eyes` & `face_mouth`) | Sự kiện kích hoạt trong Slide Engine |
| :--- | :--- | :--- |
| **`neutral`** | Mắt tròn `#1E1B4B`, miệng cong nhẹ thân thiện. | Trạng thái mặc định khi mới vào Slide. |
| **`happy`** | Mắt cong hình vòm cười (`^ ^`), miệng cười rộng, kèm badge `✓` xanh ngọc `#059669`. | Người học trả lời đúng bài tập. |
| **`confused`** | Lông mày hơi chếch, miệng gợn sóng nhỏ, kèm badge `?` vàng hổ phách `#F59E0B`. | Người học chọn sai thanh điệu hoặc sai xưng hô. |
| **`speaking`** | Miệng hình elip mở-đóng nhẹ theo nhịp CSS animation (`scaleY`). | Đang phát file audio TTS lời thoại của nhân vật. |
| **`welcoming`** | Mắt tươi, `char_arm_right` xoay góc `-25deg` vẫy chào. | Khi mở khóa và bước vào Layer 1 của thành phố mới. |
| **`thinking`** | Đồng tử mắt hơi hướng lên, 1 tay đưa lên cằm. | Trạng thái chờ người học ghép câu ở `SentenceBuilderSlide`. |

## 5. Bộ 6 Trang phục Nghề nghiệp (`outfit_id`)

Tất cả trang phục đều tuân thủ bảng màu Brand Tokens trong `05_Design_Style_Guide.md`, **không viền đen**:

1. **`tourist` (Du khách):** Áo phông màu be/kem `#FDE6C4`, quần đỏ thẫm `#D12B38`, ba lô xanh biển `#0284C7`, mũ vành cát (`char_headgear`).
2. **`vendor` (Chủ quán / Tiểu thương):** Áo bà ba xanh ngọc `#0F766E` hoặc đỏ son `#D12B38`, tạp dề be `#FDE6C4`, nón lá có quai nâu `#7C4D3A`.
3. **`doctor` (Bác sĩ — Node Khám bệnh):** Áo blouse trắng ngà `#FFFFFF` (đổ bóng xanh xám nhạt `#E2E8F0`), áo trong xanh `#0284C7`, ống nghe cổ `#1E1B4B`.
4. **`police` (Công an / CSGT — Node Hỏi đường / Thủ tục Visa):** Sắc phục xanh lá đậm `#047857` (hoặc vàng cát `#FBBF24` cho CSGT), cà vạt `#1E1B4B`, mũ kê-pi đồng màu có huy hiệu vàng.
5. **`worker_farmer` (Công nhân / Nông dân — Node Tây Nguyên / Làng nghề):**
   - *Công nhân:* Áo bảo hộ xanh dương `#0369A1` có dải phản quang vàng `#FBBF24`, mũ bảo hộ vàng.
   - *Nông dân:* Áo nâu đất `#7C4D3A`, khăn rằn/khăn quàng cổ, nón lá.
6. **`office_aodai` (Công sở / Truyền thống — Node TP.HCM / Hội An):** Sơ mi trắng + quần âu `#1E1B4B` (nam) hoặc Áo dài đỏ son/ngọc lục bảo (nữ).

## 6. Prompt Mẫu Cho Opus 5 / 5.5 Tạo Component `<CharacterRig />`

> `Build a reusable React + TypeScript component <CharacterRig /> using inline SVG following 09_Character_Rig_System.md and 05_Design_Style_Guide.md:`
> `1. Props: baseRig ('kid' | 'young_m' | 'young_f' | 'mid_m' | 'mid_f' | 'elder'), outfit ('tourist' | 'vendor' | 'doctor' | 'police' | 'worker_farmer' | 'office_aodai'), mood ('neutral' | 'happy' | 'confused' | 'speaking' | 'welcoming' | 'thinking'), crop ('full' | 'portrait').`
> `2. Camera Crop: Switch viewBox dynamically between "0 0 120 220" (full) and "15 5 90 90" (portrait).`
> `3. Style Lock: Strictly lineless flat vector, no #000000 strokes, use #1E1B4B for deepest shadows/eyes/hair, and smooth linearGradients from our 5 brand color families.`
> `4. Export clean modular sub-components so we can add new outfits without redrawing faces or heads.`
