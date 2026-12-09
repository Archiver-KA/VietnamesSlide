# Bảng Invariant & State Transition — Mastery Gate, Monthly Quota, Payment Webhook

Tài liệu này định nghĩa các **invariant** (bất biến luôn đúng) và **state transition** (chuyển trạng thái) cho ba vùng kiểm soát cốt lõi của VietSlide:

1. **Mastery Gate** — mở khóa node con.
2. **Monthly Node Quota** — giới hạn số node mới mỗi tháng (gói hạn mức).
3. **Payment Webhook (Creem)** — xác thực, idempotency, cập nhật entitlement atomic.

Nguồn tham chiếu: `01_system_architecture_and_tech_spec.md`, `02_database_schema.txt`, `03_node_graph_and_slide_schema.txt`, `07_Master_Curriculum_Nodes_A1_to_C2.csv`.

---

## 1. Mastery Gate

### 1.1. Bất biến (Invariant)

| Mã | Invariant | Mô tả |
|----|-----------|-------|
| MG-01 | `MapNode.passThresholdPct ∈ [70, 80]` | Ngưỡng mastery chỉ được cấu hình từ 70 đến 80, mặc định 75. |
| MG-02 | `MapNode.passThresholdPct` là **single source of truth** | `VectorHotspot` KHÔNG được tự định nghĩa `requiredParentPassPct` khác với `passThresholdPct` của node cha. |
| MG-03 | `UserNodeProgress.bestScorePct = actualScore / MapNode.maxScore × 100` | `maxScore` = `SUM(slide.maxPoints)` của tất cả slide trong node (không tự ý thay đổi). |
| MG-04 | `UserNodeProgress.isPassed` là cached snapshot của `bestScorePct >= passThresholdPct` | Phải được recompute ngay khi `passThresholdPct` thay đổi hoặc khi `bestScorePct` cập nhật. |
| MG-05 | `UserNodeProgress.isPassed === true` ⇒ `bestScorePct >= node.passThresholdPct` | Không bao giờ cho `isPassed = true` khi điểm chưa đạt ngưỡng. |
| MG-06 | Mỗi `(userId, nodeId)` chỉ có duy nhất 1 bản ghi `UserNodeProgress` | Đảm bảo bởi `@@unique([userId, nodeId])` trong Prisma. |
| MG-07 | Chỉ được mở khóa `childNodes` khi `isPassed === true` của node cha | Không cho nhảy cóc bypass mastery gate. |

### 1.2. State Transition — UserNodeProgress (Mastery Gate)

```
                          +---------------------+
                          |   NEW (unlocked)    |
                          | attempts = 0        |
                          | bestScorePct = 0    |
                          | isPassed = false    |
                          +---------------------+
                                   |
                                   v (user làm bài, chấm điểm xong)
                          +---------------------+
                          |   IN_PROGRESS       |
                          | attempts += 1       |
                          | bestScorePct = max  |
                          |                     |
                          +---------------------+
                                   |
                                   v (bestScorePct >= passThresholdPct)
                          +---------------------+
                          |   PASSED            |
                          | isPassed = true     |
                          | completedAt = now   |
                          +---------------------+
                                   |
                                   v (passThresholdPct thay đổi sau này)
                          +---------------------+
                          |   REEVALUATE        |
                          | recompute isPassed  |
                          | từ bestScorePct mới |
                          +---------------------+
                                   |
                                   v (vẫn đạt ngưỡng)
                          +---------------------+
                          |   PASSED (giữ nguyên)|
                          +---------------------+
                                   |
                                   v (không còn đạt ngưỡng)
                          +---------------------+
                          |   FAILED_REEVAL     |
                          | isPassed = false    |
                          +---------------------+
```

| Trạng thái | Điều kiện vào | Hành động | Điều kiện ra |
|----------|---------------|-----------|--------------|
| **NEW** | Tạo bản ghi sau khi unlock gate thành công | `attempts = 0`, `bestScorePct = 0`, `isPassed = false`, `unlockedAt = now()` | User nộp bài đầu tiên → `IN_PROGRESS` |
| **IN_PROGRESS** | Sau mỗi lần làm bài | `attempts += 1`; `bestScorePct = max(bestScorePct, actualPct)` | `bestScorePct >= passThresholdPct` → `PASSED` |
| **PASSED** | `bestScorePct >= passThresholdPct` | `isPassed = true`; `completedAt = now()` | `passThresholdPct` tăng lên vượt `bestScorePct` → `REEVALUATE` |
| **REEVALUATE** | `passThresholdPct` thay đổi | Tính lại `isPassed = (bestScorePct >= passThresholdPct)` | Vẫn đạt → `PASSED`; Không đạt → `FAILED_REEVAL` |
| **FAILED_REEVAL** | Sau reevaluate không đạt | `isPassed = false` | User làm bài lại đạt ngưỡng → `PASSED` |

### 1.3. Unlock Gate Algorithm (luồng gọi)

```
UnlockNode(user, node N):
  1. Mastery Gate:
     N.parent.isPassed == true  (bestScorePct >= N.parent.passThresholdPct)
     Nếu không → chặn, hiển thị % hiện tại, yêu cầu hoàn thành node cha.

  2. Entitlement:
     N.accessTier == 'FREE'
     OR user có ArcPurchase cho arc của N
     OR user có SubscriptionEntitlement.status == ACTIVE

  3. Monthly Quota (nếu gói hạn mức và N chưa từng mở):
     Chạy trong cùng transaction atomic (xem mục 2).

  4. Tạo UserNodeProgress (NEW), tăng nodesUnlockedThisCycle + 1 (nếu có quota).
```

---

## 2. Monthly Node Quota

### 2.1. Bất biến (Invariant)

| Mã | Invariant | Mô tả |
|----|-----------|-------|
| MQ-01 | `nodesUnlockedThisCycle <= monthlyNodeQuota` (hoặc `monthlyNodeQuota == -1` cho unlimited) | Không bao giờ vượt hạn mức tháng. |
| MQ-02 | Kiểm tra quota, tạo progress, tăng counter thực hiện trong **cùng transaction atomic** | Chống race condition: hai request đồng thời không cùng vượt qua. |
| MQ-03 | Một node chỉ tiêu thụ quota **một lần** | `UserNodeProgress` đã tồn tại cho `(userId, nodeId)` → không tăng counter nữa. |
| MQ-04 | Request retry không tiêu thụ thêm quota | Dùng idempotency key (nodeId + userId + cycle) hoặc kiểm tra tồn tại trước khi tăng. |
| MQ-05 | Transaction thất bại không làm thay đổi counter | Rollback toàn bộ nếu bất kỳ bước nào trong transaction lỗi. |
| MQ-06 | Arc Purchase **không** tiêu thụ subscription quota | Mua đứt tuyến không ảnh hưởng `nodesUnlockedThisCycle`. |
| MQ-07 | `nodesUnlockedThisCycle = 0` khi bắt đầu chu kỳ subscription mới | Reset chỉ khi `currentPeriodStart`/`currentPeriodEnd` thay đổi qua webhook `subscription.paid` đã xác thực. |

### 2.2. State Transition — SubscriptionEntitlement (Quota Cycle)

```
                          +-----------------------+
                          |   ACTIVE (Cycle N)    |
                          | nodesUnlocked = k     |
                          | currentPeriod = [S,E] |
                          +-----------------------+
                                   |
                                   v (user mở node mới, trong hạn mức)
                          +-----------------------+
                          |   ACTIVE (Cycle N)    |
                          | nodesUnlocked = k + 1 |
                          +-----------------------+
                                   |
                                   v (webhook subscription.paid, cycle mới)
                          +-----------------------+
                          |   ACTIVE (Cycle N+1)  |
                          | nodesUnlocked = 0     |
                          | currentPeriod = [S',E']|
                          +-----------------------+
                                   |
                                   v (subscription hết hạn / hủy)
                          +-----------------------+
                          |   PAST_DUE / CANCELED / EXPIRED |
                          +-----------------------+
```

| Sự kiện | Điều kiện trước | Hành động atomic | Trạng thái sau |
|---------|-----------------|------------------|----------------|
| **Mở node** | `nodesUnlockedThisCycle < monthlyNodeQuota` (hoặc unlimited) | Tạo `UserNodeProgress`; `nodesUnlockedThisCycle += 1` | `nodesUnlockedThisCycle` tăng 1 |
| **Mở node (retry)** | `UserNodeProgress` đã tồn tại cho node này | Không tăng counter | Không đổi |
| **Mở node (vượt quota)** | `nodesUnlockedThisCycle >= monthlyNodeQuota` | Từ chối, không tạo progress | Lỗi quota |
| **Webhook subscription.paid** | `evt_id` chưa xử lý; signature hợp lệ | Ghi `PaymentEvent`; reset `nodesUnlockedThisCycle = 0`; cập nhật `currentPeriodStart/End` | Cycle mới |
| **Webhook retry** | `evt_id` đã xử lý | Bỏ qua, không reset lại | Không đổi |
| **Subscription hết hạn/hủy** | `status` sang PAST_DUE/CANCELED/EXPIRED | Không reset counter (giữ lịch sử) | Trạng thái mới |

---

## 3. Payment Webhook (Creem)

### 3.1. Bất biến (Invariant)

| Mã | Invariant | Mô tả |
|----|-----------|-------|
| PW-01 | Xác thực `creem-signature` (HMAC-SHA256 trên raw body) **trước** xử lý nghiệp vụ | Chấp nhận request chưa verify signature. |
| PW-02 | `evt_id` chống xử lý trùng đồng thời | Mỗi sự kiện chỉ xử lý một lần; `PaymentEvent.id = evt_id` là unique. |
| PW-03 | Ghi `PaymentEvent` và cập nhật entitlement trong **cùng transaction atomic** | Không xảy ra tình trạng ghi event nhưng không cập nhật entitlement (hoặc ngược lại). |
| PW-04 | Sự kiện cũ không được ghi đè trạng thái mới hơn | Nếu `processedAt` của event mới >= event cũ đã xử lý, bỏ qua event cũ đi kèm retry. |
| PW-05 | Webhook retry không được reset quota nhiều lần | Dùng idempotency theo `evt_id`; chỉ reset `nodesUnlockedThisCycle` khi xác nhận cycle mới thực sự thay đổi. |
| PW-06 | Không bao giờ tin trạng thái subscription từ client | Chỉ tin webhook từ Creem đã verify signature. |

### 3.2. State Transition — PaymentEvent Processing

```
                          +---------------------+
                          |   RECEIVED          |
                          | Raw body + signature|
                          +---------------------+
                                   |
                                   v (verify HMAC-SHA256)
                          +---------------------+
                          |   VERIFIED          |
                          | Signature hợp lệ    |
                          +---------------------+
                                   |
                                   v (check idempotency evt_id)
                          +---------------------+
                          |   DUPLICATE?        |
                          | evt_id đã xử lý?    |
                          +---------------------+
                         /                    \
                        Yes                  No
                        |                    |
                        v                    v
                  +-------------+      +---------------------+
                  |   SKIP      |      |   PROCESS (atomic)  |
                  |   (không    |      | Ghi PaymentEvent +  |
                  |    làm gì)  |      | cập nhật entitlement|
                  +-------------+      | trong 1 transaction |
                                       +---------------------+
                                                 |
                                                 v (check subscription period)
                                       +---------------------+
                                       |   NEW CYCLE?        |
                                       | currentPeriod thay  |
                                       | đổi?                |
                                       +---------------------+
                                              /       \
                                            Yes       No
                                            |         |
                                            v         v
                                  +----------------+  +----------------+
                                  | Reset quota = 0|  | Giữ nguyên     |
                                  | nodesUnlocked  |  | nodesUnlocked  |
                                  +----------------+  +----------------+
```

| Bước | Đầu vào | Điều kiện | Hành động | Đầu ra |
|------|---------|-----------|-----------|--------|
| **1. Verify** | Webhook request + `creem-signature` | HMAC-SHA256 hợp lệ | Tiếp tục | `VERIFIED` |
| | | Sai signature | Từ chối (401) | Lỗi |
| **2. Idempotency** | `evt_id` | Đã tồn tại trong `PaymentEvent` | Bỏ qua | `DUPLICATE` → SKIP |
| | | Chưa tồn tại | Tiếp tục | `PROCESS` |
| **3. Atomic TX** | Payload sự kiện | Transaction mở | Ghi `PaymentEvent(id=evt_id, …)` + cập nhật `SubscriptionEntitlement` trong cùng TX | Thành công hoặc rollback |
| **4. Cycle check** | `subscription.paid` | `currentPeriodStart/End` thay đổi | `nodesUnlockedThisCycle = 0` | Cycle mới |
| | | Cycle không đổi | Không reset | Không đổi |

---

## 4. Tổng hợp: Luồng gọi khi người dùng mở 1 Node

```
UnlockNode(user, node N):
  Tx Begin (atomic)

  1. Mastery Gate:
     assert N.parent.isPassed == true
     (bestScorePct >= N.parent.passThresholdPct)

  2. Entitlement:
     assert N.accessTier == 'FREE'
        OR ArcPurchase(user, arc(N)) exists
        OR SubscriptionEntitlement(user).status == ACTIVE

  3. Monthly Quota (nếu gói hạn mức và UserNodeProgress chưa tồn tại):
     assert SubscriptionEntitlement.nodesUnlockedThisCycle < monthlyNodeQuota
     Create UserNodeProgress (user, N, NEW)
     SubscriptionEntitlement.nodesUnlockedThisCycle += 1

  Tx Commit

  Trả về kết quả mở khóa
```

Nếu bất kỳ bước nào trong transaction thất bại → rollback toàn bộ, không ảnh hưởng trạng thái trước đó.

---

## 5. Danh sách kiểm tra trước khi triển khai (Implementation Checklist)

- [ ] `MapNode.passThresholdPct` có constraint DB kiểm tra `>= 70 AND <= 80`.
- [ ] `VectorHotspot` loại bỏ trường `requiredParentPassPct` (hoặc đánh dấu deprecated, không dùng).
- [ ] `UserNodeProgress.isPassed` được recompute trong trigger/ứng dụng khi `passThresholdPct` thay đổi.
- [ ] Unlock gate chạy trong `prisma.$transaction()` bao gồm: kiểm tra quota + tạo progress + tăng counter.
- [ ] Webhook handler verify HMAC-SHA256 trước khi parse business logic.
- [ ] `PaymentEvent.id = evt_id` có `@unique` để chống xử lý trùng.
- [ ] Webhook retry nhận diện được `evt_id` đã xử lý và bỏ qua.
- [ ] Arc Purchase path không gọi logic tăng `nodesUnlockedThisCycle`.
- [ ] `releasePhase` trên `MapNode` đồng bộ với cột `release_phase` trong `07_Master_Curriculum_Nodes_A1_to_C2.csv`.

---

*Tài liệu này được sinh từ báo cáo audit GitHub (F-01 → F-10) và đồng bộ với các tệp đặc tả tại `C:\Vietslide\Docs\`. Nếu bản mã nguồn triển khai thay đổi, cần cập nhật lại bảng invariant này để giữ tính nhất quán.*