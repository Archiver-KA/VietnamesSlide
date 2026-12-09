# Danh sách tuyến (Arc) chính thức — VietSlide

Ghi chênh lệch: blueprint `06_master_cefr_curriculum_blueprint.md` nêu "8 tuyến" nhưng `07_Master_Curriculum_Nodes_A1_to_C2.csv` định nghĩa **11 `arc_id`** (bao gồm `arc_foundation` nhập môn và `arc_milestone` tổng kiểm tra). Tài liệu này thống nhất danh sách arc dùng làm single source of truth khi seed DB và mapping giáo trình.

| # | arc_id | slug | Tên tuyến | Miền | Nó (theo CSV 07) | Số node | release_phase | Tier chính |
|---|--------|------|-----------|------|------------------|---------|---------------|------------|
| 1 | `arc_coffee_journey` | tuyen-ca-phe | Tuyến Cà Phê (Sài Gòn → Tây Nguyên) | Nam + Tây Nguyên | sg_l1_cafe_intro, sg_l2_order_coffee, sg_l2_pay_bill, sg_l3_phin_brew, tn_l4_coffee_farm | 5 | v1.0 | FREE/PRO |
| 2 | `arc_hanoi_pho` | tuyen-ha-noi-pho | Tuyến Hà Nội – Phố Cổ | Bắc | hn_l1_old_quarter, hn_l2_order_pho, hn_l2_direction, hn_l3_local_market, hn_l4_craft_village, sp_l2_sapa_highland | 6 | v1.0/v2.0 | FREE/PRO |
| 3 | `arc_heritage_central` | tuyen-di-san-trung-bo | Tuyến Di sản Miền Trung (Đà Nẵng – Hội An – Huế) | Trung | ha_l1_ancient_town, ha_l2_tailor_shop, ha_l2_food_caolau, ha_l3_lantern_making, ha_l4_cham_heritage, sp_l1_hue_royal | 6 | v1.0/v2.0 | FREE/PRO |
| 4 | `arc_mekong_delta` | tuyen-mekong | Tuyến Miền Tây Sông Nước | Tây | mt_l1_floating_market, mt_l2_tropical_fruits, mt_l2_boat_ride, mt_l3_coconut_candy, mt_l4_flood_season, sp_l3_phuquoc_eco | 6 | v1.1/v2.0 | FREE/PRO |
| 5 | `arc_halong_bay` | tuyen-ha-long | Tuyến Hải Phòng – Vịnh Hạ Long | Bắc | hl_l1_harbor_checkin, hl_l2_seafood_market, hl_l2_kayaking_safety, hl_l3_pearl_farm, hl_l4_karst_geology | 5 | v1.1 | FREE/PRO |
| 6 | `arc_urban_living` | tuyen-doi-song-do-thi | Tuyến Đời sống Đô thị (Sài Gòn) | Nam | sg_l2_clinic_visit, sg_l3_rent_apartment, life_time_schedule, life_grab_qr, life_family_feelings | 5 | v1.0/v1.1 | FREE/PRO |
| 7 | `arc_business_vietnam` | tuyen-cong-so | Tuyến Công sở & Kinh doanh | Nam | biz_l1_office_etiquette, biz_l2_tech_meeting, biz_l3_negotiation, biz_l4_startup_pitch | 4 | v2.0 | FREE/PRO |
| 8 | `arc_culture_literature` | tuyen-van-hoc | Tuyến Văn học & Văn hóa (Tết, ca dao, Kiều) | Toàn quốc | cul_l1_tet_holiday, cul_l2_proverbs_idioms, cul_l3_folk_songs, cul_l4_kieu_literature | 4 | v2.0 | FREE/PRO |
| 9 | `arc_society_debate` | tuyen-xa-hoi | Tuyến Xã hội & Tranh biện | Toàn quốc | soc_l1_news_reading, soc_l2_environment, soc_l3_legal_rights, soc_l4_public_debate | 4 | v2.0 | FREE/PRO |
| 10 | `arc_foundation` | tuyen-nhap-mon | Tuyến Nhập môn (29 chữ cái, 6 thanh, Telex) | Nhập môn | pre_alphabet_tones, pre_spelling_telex | 2 | v1.0 | FREE |
| 11 | `arc_milestone` | tuyen-tong-kiem-tra | Tuyến Tổng kiểm tra (Milestone Boss A1/A2/B1-B2) | Milestone | boss_a1_checkpoint, boss_a2_checkpoint, boss_b1_b2_checkpoint | 3 | v1.0/v1.1 | FREE/PRO |
| | **Tổng** | | | | | **50** | | |

## Lưu ý về bản phát hành (theo CSV 07)

- **v1.0 (MVP):** 19 node (arc_coffee_journey 5, arc_hanoi_pho 5, arc_heritage_central 5, arc_foundation 2, arc_urban_living 1 [life_time_schedule], arc_milestone 1 [boss_a1]).
  - *Ghi nhận chênh lệch:* blueprint nêu 20 node v1.0, CSV chỉ có 19 node gắn `release_phase = v1.0`. Cần xác nhận 1 node còn thiếu hoặc điều chỉnh blueprint (đề xuất: thêm 1 node FREE layer 1 của arc_urban_living, hoặc điều lệ blueprint về 19).
- **v1.1:** 16 node (arc_mekong_delta 5, arc_halong_bay 5, arc_urban_living 2, arc_milestone 2 [boss_a2, boss_b1_b2], arc_mekong_delta/arc_halong_bay phần còn lại).
- **v2.0:** 15 node (arc_hanoi_pho 1 [sp_l2_sapa_highland], arc_heritage_central 1 [sp_l1_hue_royal], arc_mekong_delta 1 [sp_l3_phuquoc_eco], arc_business_vietnam 4, arc_culture_literature 4, arc_society_debate 4).

## Quy tắc mapping arc → DB

- `StoryArc.id = arc_id` (ví dụ `arc_coffee_journey`), `slug` như bảng trên.
- `MapNode.arcId` trỏ về `StoryArc.id`; `releasePhase` trên `MapNode` đồng bộ cột `release_phase` trong CSV 07.
- `arc_foundation` và `arc_milestone` là arc hệ thống (không bán trên Creem, `creemProductId = null`); các arc giáo thông thường có thể gán `creemProductId` nếu bán đứt toàn tuyến.
