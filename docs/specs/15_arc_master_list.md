# Danh sách tuyến (Arc) chính thức — Easy Viet

CSV 07 là nguồn có thẩm quyền về danh tính node, quan hệ và arc. Danh sách 11 arc dưới đây là bản đối chiếu dẫn xuất (9 tuyến chủ đề + nhập môn + tổng kiểm tra). Không thêm arc/node để khớp mô tả cũ.

| # | arc_id | slug | Tên tuyến | Miền | Nó (theo CSV 07) | Số node | release_phase | Tier chính |
|---|--------|------|-----------|------|------------------|---------|---------------|------------|
| 1 | `arc_coffee_journey` | tuyen-ca-phe | Tuyến Cà Phê (Sài Gòn → Tây Nguyên) | Nam + Tây Nguyên | sg_l1_cafe_intro, sg_l2_order_coffee, sg_l2_pay_bill, sg_l3_phin_brew, tn_l4_coffee_farm | 5 | v1.0 | FREE/PRO |
| 2 | `arc_hanoi_pho` | tuyen-ha-noi-pho | Tuyến Hà Nội – Phố Cổ | Bắc | hn_l1_old_quarter, hn_l2_order_pho, hn_l2_direction, hn_l3_local_market, hn_l4_craft_village, sp_l2_sapa_highland | 6 | v1.0/v2.0 | FREE/PRO |
| 3 | `arc_heritage_central` | tuyen-di-san-trung-bo | Tuyến Di sản Miền Trung (Đà Nẵng – Hội An – Huế) | Trung | ha_l1_ancient_town, ha_l2_tailor_shop, ha_l2_food_caolau, ha_l3_lantern_making, ha_l4_cham_heritage, sp_l1_hue_royal | 6 | v1.0/v2.0 | FREE/PRO |
| 4 | `arc_mekong_delta` | tuyen-mekong | Tuyến Miền Tây Sông Nước | Tây | mt_l1_floating_market, mt_l2_tropical_fruits, mt_l2_boat_ride, mt_l3_coconut_candy, mt_l4_flood_season, sp_l3_phuquoc_eco | 6 | v1.1/v2.0 | FREE/PRO |
| 5 | `arc_halong_bay` | tuyen-ha-long | Tuyến Hải Phòng – Vịnh Hạ Long | Bắc | hl_l1_harbor_checkin, hl_l2_seafood_market, hl_l2_kayaking_safety, hl_l3_pearl_farm, hl_l4_karst_geology | 5 | v1.1 | FREE/PRO |
| 6 | `arc_urban_living` | tuyen-doi-song-do-thi | Tuyến Đời sống Đô thị (Sài Gòn) | Nam | sg_l2_clinic_visit, sg_l3_rent_apartment, life_time_schedule, life_grab_qr, life_family_feelings, sg_l2_street_directions | 6 | v1.0/v1.1 | FREE/PRO |
| 7 | `arc_business_vietnam` | tuyen-cong-so | Tuyến Công sở & Kinh doanh | Nam | biz_l1_office_etiquette, biz_l2_tech_meeting, biz_l3_negotiation, biz_l4_startup_pitch | 4 | v2.0 | FREE/PRO |
| 8 | `arc_culture_literature` | tuyen-van-hoc | Tuyến Văn học & Văn hóa (Tết, ca dao, Kiều) | Toàn quốc | cul_l1_tet_holiday, cul_l2_proverbs_idioms, cul_l3_folk_songs, cul_l4_kieu_literature | 4 | v2.0 | FREE/PRO |
| 9 | `arc_society_debate` | tuyen-xa-hoi | Tuyến Xã hội & Tranh biện | Toàn quốc | soc_l1_news_reading, soc_l2_environment, soc_l3_legal_rights, soc_l4_public_debate | 4 | v2.0 | FREE/PRO |
| 10 | `arc_foundation` | tuyen-nhap-mon | Tuyến Nhập môn (29 chữ cái, 6 thanh, Telex) | Nhập môn | pre_alphabet_tones, pre_spelling_telex | 2 | v1.0 | FREE |
| 11 | `arc_milestone` | tuyen-tong-kiem-tra | Tuyến Tổng kiểm tra (Milestone Boss A1/A2/B1-B2) | Milestone | boss_a1_checkpoint, boss_a2_checkpoint, boss_b1_b2_checkpoint | 3 | v1.0/v1.1 | FREE/PRO |
| | **Tổng** | | | | | **51** | | |

## Phân kỳ theo CSV 07 (đồng bộ 2027-01-02)

- v1.0: 19 node (15 node 3 tuyến du lịch + 2 nhập môn + 1 đời sống + 1 checkpoint).
- v1.1: 17 node (5 Miền Tây + 5 Hạ Long + 5 đời sống + 2 checkpoint).
- v2.0: 15 node (3 mở rộng vùng + 4 công sở + 4 văn hóa + 4 xã hội).
- Tổng 51 node. Chỉ tiêu nội dung xem CSV 07 và matrix 04; không tạo node mới để đạt con số 20 cũ.

## Quy tắc mapping arc → DB

- `StoryArc.id = arc_id` (ví dụ `arc_coffee_journey`), `slug` như bảng trên.
- `MapNode.arcId` trỏ về `StoryArc.id`; `releasePhase` trên `MapNode` đồng bộ cột `release_phase` trong CSV 07.
- `arc_foundation` và `arc_milestone` là arc hệ thống (không bán trên Creem, `creemProductId = null`); các arc giáo thông thường có thể gán `creemProductId` nếu bán đứt toàn tuyến.
