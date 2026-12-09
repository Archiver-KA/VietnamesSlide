# System Architecture & Technical Specification (v1.0 MVP + Roadmap)
**Dự án:** VietSlide — Nền tảng học Tiếng Việt cho người nước ngoài theo hành trình bản đồ nhiều tầng (Travel Multi-Layer Slide-as-Code)

---

## 1. Tổng quan & Mục tiêu Sản phẩm
VietSlide biến việc học tiếng Việt thành một hành trình khám phá địa lý và văn hóa Việt Nam nhiều tầng (từ bản đồ tổng thể $\rightarrow$ thành phố $\rightarrow$ vật thể tương tác $\rightarrow$ quy trình & vùng nguyên liệu).

- **Đối tượng người học (Source Languages):** Người Nhật (`ja`), người Hàn (`ko`), người nói tiếng Anh (`en`). Giao diện và giải thích ngữ pháp hiển thị bằng ngôn ngữ gốc của người học; nội dung mục tiêu luôn là tiếng Việt chuẩn.
- **Chuẩn năng lực:** Bám sát Khung năng lực tiếng Việt 6 bậc (Thông tư 17/2015/TT-BGDĐT), tương thích CEFR (`A1` $\rightarrow$ `C2`).

---

## 2. Tech Stack Chính thức

| Tầng hệ thống | Công nghệ lựa chọn | Vai trò cụ thể |
| :--- | :--- | :--- |
| **Frontend Framework** | Next.js (App Router), React, TypeScript, Tailwind CSS | SSR/SPA kết hợp, tối ưu SEO trang chủ và tốc độ chuyển slide. |
| **Animation & Map** | Framer Motion, `d3-geo` + TopoJSON, Inline SVG / Rive | Layer 0 dùng `d3-geo` vẽ bản đồ VN chuẩn tọa độ; Layer 1–4 dùng SVG/Rive zoom mượt không vỡ nét. |
| **Đa ngôn ngữ gốc (i18n)** | `next-intl` + Localized Slide JSON | Tách biệt UI Locale (`ja`/`ko`/`en`) khỏi nội dung tiếng Việt bất biến. |
| **Backend & Database** | Next.js Route Handlers, PostgreSQL, Prisma ORM | API chấm điểm, kiểm tra quyền mở khóa Node, lưu tiến độ & FSRS. |
| **Authentication** | Better Auth (Google OAuth 2.0) | Đăng nhập một chạm bằng Google, đồng bộ `userId` với Creem qua `@creem_io/better-auth`. |
| **Payment (MoR)** | Creem (`@creem_io/nextjs`, Webhook HMAC-SHA256) | Thu phí gói tháng (Subscription) và mở khóa lẻ từng tuyến (One-time), tự động xử lý thuế quốc tế. |
| **Spaced Repetition** | `ts-fsrs` | Lập lịch ôn tập từ vựng/thanh điệu cá nhân hóa theo kết quả làm bài. |
| **Audio & CDN** | Azure Neural TTS (pre-generated `.mp3`) + Cloudflare R2 | Tiền tạo giọng Bắc chuẩn cho toàn bộ câu thoại trong Slide (0đ chi phí phát lại). |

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

### 3.3. Mô hình Thu phí & Giới hạn Quota Hàng tháng (Creem Payment)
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

| Giai đoạn | Phạm vi Nội dung (Nodes) | Tính năng Kỹ thuật & AI |
| :--- | :--- | :--- |
| **v1.0 (MVP)** | **3 Tuyến + Nhập môn** (Sài Gòn–Tây Nguyên, Hà Nội, Đà Nẵng–Hội An): **20 Nodes**, ~75 Slides, ~360 từ vựng, ~95 Vector Assets. | Bản đồ VN + Zoom 4 tầng, Slide-as-Code đa ngôn ngữ gốc (`ja`/`ko`/`en`), Google Auth, Chấm điểm bài tập + Mastery Gate 75%, `ts-fsrs`, Pre-generated TTS, Creem Subscription & One-time. *(Chưa tích hợp Micro ASR)*. |
| **v1.1 (Voice & Dialects)** | Bổ sung 2 tuyến mới (Miền Tây sông nước, Hải Phòng–Hạ Long): nâng lên **25 Nodes**. | Tích hợp **Micro ASR & Chấm phát âm/thanh điệu** (Azure Pronunciation Assessment / Whisper); thêm tùy chọn giọng **Miền Nam** song song giọng Bắc. |
| **v2.0 (AI Tutor & Scale)** | Mở rộng **10+ Tuyến** phủ khắp 3 miền (A1 $\rightarrow$ C1), ~100+ Nodes. | Bổ sung **AI Roleplay Slide** (LLM giải thích lỗi sai theo tiếng mẹ đẻ + Streaming TTS); xây dựng **Internal Slide Studio** để đội ngũ giáo viên tự soạn Node & Slide trực quan. |
