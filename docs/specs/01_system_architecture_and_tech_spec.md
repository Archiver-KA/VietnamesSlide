# System Architecture & Technical Specification (v1.0 MVP + Roadmap)
**Dự án:** Easy Viet — Nền tảng học Tiếng Việt cho người nước ngoài theo hành trình bản đồ nhiều tầng (Travel Multi-Layer Slide-as-Code)

---

## 1. Tổng quan & Mục tiêu Sản phẩm
Easy Viet biến việc học tiếng Việt thành một hành trình khám phá địa lý và văn hóa Việt Nam nhiều tầng (từ bản đồ tổng thể $\rightarrow$ thành phố $\rightarrow$ vật thể tương tác $\rightarrow$ quy trình & vùng nguyên liệu).

- **Đối tượng người học (Source Languages):** Người Nhật (`ja`), người Hàn (`ko`), người nói tiếng Anh (`en`) và tiếng Trung (`zh`, hợp đồng nội dung được duyệt; chưa xác nhận tích hợp runtime). Giao diện và giải thích ngữ pháp hiển thị bằng ngôn ngữ gốc của người học; nội dung mục tiêu luôn là tiếng Việt chuẩn.
- **Chuẩn năng lực:** Bám sát Khung năng lực tiếng Việt 6 bậc (Thông tư 17/2015/TT-BGDĐT), tương thích CEFR (`A1` $\rightarrow$ `C2`).

---

## 2. Tech Stack Chính thức

| Tầng hệ thống | Công nghệ lựa chọn | Vai trò cụ thể |
| :--- | :--- | :--- |
| **Frontend Framework** | Next.js (App Router) cho web; React/Vite/Capacitor cho mobile; TypeScript, Tailwind CSS | Web SSR/SPA và hai shell iOS/Android dùng chung core qua adapter theo tài liệu 36; chưa chốt phiên bản dependency. |
| **Animation & Map** | Framer Motion, `d3-geo` + TopoJSON, Inline SVG / Rive | Layer 0 dùng `d3-geo` vẽ bản đồ VN chuẩn tọa độ; Layer 1–4 dùng SVG/Rive zoom mượt không vỡ nét. |
| **Đa ngôn ngữ gốc (i18n)** | `next-intl` trên web + Localized Slide JSON dùng chung | Tách biệt UI Locale (`ja`/`ko`/`en`/`zh`) khỏi nội dung tiếng Việt bất biến; mobile dùng adapter i18n, không import Next.js vào gói chung. |
| **Backend & Database** | Next.js Route Handlers, PostgreSQL, Prisma ORM | API chấm điểm, kiểm tra quyền mở khóa Node, lưu tiến độ & FSRS. |
| **Authentication** | Better Auth backend; Google OAuth qua adapter nền tảng | Web dùng phiên HttpOnly; native dùng system browser và PKCE theo tài liệu 38. Chi tiết trao đổi phiên native còn là cổng triển khai. |
| **Payment (web)** | Creem (`@creem_io/nextjs`, Webhook HMAC-SHA256) | Tích hợp web v1.0; target iOS/Android dùng luồng mua phù hợp chính sách store và entitlement backend chung theo tài liệu 10/38. |
| **Spaced Repetition** | `ts-fsrs` | Lập lịch ôn tập từ vựng/thanh điệu cá nhân hóa theo kết quả làm bài. |
| **Audio & CDN** | API TTS NVIDIA (tạo trước, chuẩn hóa tệp âm thanh) + Cloudflare R2 | Tạo giọng đọc cho cụm hội thoại và từng câu theo manifest; chọn và kiểm tra giọng Bắc trước khi sản xuất, phát lại từ CDN. |

---

## 3. Cơ chế Nghiệp vụ Cốt lõi

### 3.1. Mô hình Đồ thị Nhiều Tầng (Multi-Layer Node Graph)
- **Layer 0 (Root Map):** Bản đồ Việt Nam hiển thị các Tuyến hành trình (`StoryArc`). **Layer 0 là bản đồ tổng thể, KHÔNG là node học** — các node nhập môn Pre-A1 (âm thanh, Telex) được đánh `layer = 0` trong curriculum CSV nhưng là foundation nodes, không gắn với bản đồ gốc.
- **Layer 1 (City Scene - CEFR A1):** Khung cảnh thành phố (Sài Gòn, Hà Nội, Hội An) dạy chào hỏi, xưng hô cơ bản. **Miễn phí (Free)**.
- **Layer 2 (Object Hotspot - CEFR A1+/A2):** Nhấp vào vật thể trong cảnh (ví dụ *ly cà phê*, *tô phở*, *chiếc đèn lồng*) để zoom vào bài học gọi món, từ chỉ loại, mua bán.
- **Layer 3–4 (Process & Regional Deep-dive - CEFR B1/B2):** Khám phá quy trình (*pha phin*) và di chuyển đến vùng nguyên liệu (*vườn cà phê Tây Nguyên gặp nông dân*), học từ vựng chuyên sâu và sắc thái văn hóa.

### 3.2. Cổng Năng lực (Mastery Gate: 70% – 80%)
Người dùng **không thể nhảy cóc** mở khóa Node con nếu chưa đạt ngưỡng thành thạo ở Node cha:
- `MapNode.passThresholdPct` là **single source of truth** của ngưỡng mastery (mặc định **75%**, cấu hình từ `70` đến `80` tùy độ khó Node).
- `VectorHotspot` KHÔNG được tự định nghĩa `requiredParentPassPct` khác với `passThresholdPct` của node cha.
- `UserNodeProgress.isPassed` là cached snapshot của `bestScorePct >= passThresholdPct`; phải được recompute khi `passThresholdPct` thay đổi.
- Điểm Node tính bằng tổng điểm thực đạt trên các slide có chấm điểm chia cho tổng điểm tối đa của Node đó.
- Backend kiểm tra điều kiện `UserNodeProgress.bestScorePct >= MapNode.passThresholdPct` trước khi cho phép mở khóa `childNodes`.

### 3.3. Mô hình Thu phí & Giới hạn Quota Hàng tháng (Creem web v1.0)
Kết hợp **Freemium + Subscription + One-time Arc Purchase**:
1. **Free Tier:** Mở khóa toàn bộ **Layer 1** của các tuyến (để người học trải nghiệm bản đồ, nhân vật vector, biểu đồ thanh điệu).
2. **Pro Subscription (Hàng tháng qua Creem):**
   - Mở quyền truy cập Layer 2–4.
   - Áp dụng **Monthly Node Quota** (ví dụ: Gói Standard cho phép mở tối đa **6 Nodes mới / tháng**, Gói Unlimited không giới hạn).
   - Khi Webhook `subscription.paid` từ Creem gửi về: Backend **phải xác thực `creem-signature` (HMAC-SHA256 trên raw body) trước khi xử lý bất kỳ nghiệp vụ nào**, kiểm tra idempotency theo `evt_id` (chống xử lý trùng đồng thời), và chỉ reset `nodesUnlockedThisCycle = 0` khi đối chiếu xác nhận chu kỳ subscription mới (`currentPeriodStart`/`currentPeriodEnd` thay đổi).
   - **Invariant webhook:** xác thực sự kiện → chống xử lý trùng đồng thời → ghi nhận `PaymentEvent` và cập nhật entitlement trong cùng transaction atomic → sự kiện cũ không được ghi đè trạng thái mới hơn → webhook retry không được reset quota nhiều lần → không bao giờ tin trạng thái subscription từ client.
3. **One-time Arc Purchase (Mua đứt từng tuyến):** Cho phép người học mua vĩnh viễn một Tuyến hành trình cụ thể (ví dụ *Tuyến Cà Phê Toàn Tập*) thông qua `checkout.completed` mà không cần duy trì thuê bao tháng.

### 3.4. Quy trình Kiểm tra Mở khóa 1 Node (Unlock Gate Algorithm)
Khi người dùng bấm vào một Node `N` ở Layer >= 2:
1. **Kiểm tra Mastery Gate:** Node cha của `N` đã có `isPassed === true` (`bestScorePct >= passThresholdPct`) chưa? Nếu chưa $\rightarrow$ chặn, hiển thị % hiện tại và yêu cầu hoàn thành Node cha. (`passThresholdPct` là single source of truth, không được phụ thuộc vào `VectorHotspot.requiredParentPassPct`.)
2. **Kiểm tra Quyền Thanh toán (Entitlement):** `N.accessTier === 'FREE'` HOẶC user có `ArcPurchase` cho tuyến này HOẶC có `SubscriptionEntitlement` đang `ACTIVE`.
3. **Kiểm tra Quota Tháng (nếu dùng gói giới hạn):** Thực hiện **trong cùng transaction atomic**:
   - Nếu user dùng gói giới hạn tháng và `N` chưa từng được mở (`UserNodeProgress` chưa tồn tại), kiểm tra `nodesUnlockedThisCycle < monthlyNodeQuota`.
   - Nếu hợp lệ $\rightarrow$ tạo bản ghi `UserNodeProgress` và tăng `nodesUnlockedThisCycle + 1` trong cùng transaction.
   - Một Node chỉ tiêu thụ quota một lần; request retry không tiêu thụ thêm quota; transaction thất bại không làm thay đổi counter.
   - Arc Purchase **không** tiêu thụ subscription quota.

---

## 4. Roadmap Mở rộng Sản phẩm

Các số dưới đây là mục tiêu curriculum theo CSV 07/matrix 04, không phải dữ liệu đã publish. 11 arc, 51 node; tổng 583 phiên học, 4.591 mục từ mới, 3.498 slide dự kiến. Phiên chỉ là đơn vị kế hoạch biên soạn trong một node; không thay quyền hoặc quota.

| Giai đoạn | Nội dung mới (node / phiên / mục từ / slide) | Tính năng kế hoạch, chưa xác nhận hiện có |
|---|---|---|
| v1.0 (MVP) | 19 / 170 / 1.360 / 1.020 | Bản đồ, 5 SlideType, chấm điểm và mastery, ts-fsrs, TTS tiền tạo, Google Auth, Creem. Không ASR. |
| v1.1 | 17 / 163 / 1.297 / 978 | Miền Tây, Hạ Long, đời sống; roadmap ASR và giọng Nam. |
| v2.0 | 15 / 250 / 1.934 / 1.500 | Công sở, văn hóa, xã hội và mở rộng vùng; roadmap AI Roleplay và Slide Studio. |

Ngôn ngữ hỗ trợ ZH/zh cần migration, bản địa hóa, validation và kiểm thử runtime trước phát hành. Không đổi contract quyền/FSRS/graph khi biên soạn. Tham chiếu 06, 07, 13b và 26.


## Cross-platform documentation draft — audited for merge; implementation gates open

Cross-platform target: document 36. Next.js web and single API backend; React/Vite/Capacitor mobile shells, pnpm shared packages. Existing Creem-only descriptions are legacy web integration; target multi-provider entitlement rules are owned by 10. Native authentication and billing boundaries: 38. Backend authorization and learning invariants remain unchanged.
