# Easy Viet — Kho từ vựng — giai đoạn từ và IPA

**Cập nhật ngày 02/01/2027.** **Trạng thái:** đủ chỉ tiêu hình thức từ/cụm từ và IPA nháp Bắc và Nam; chưa nghiệm thu ngôn ngữ, chưa seed, chưa publish. Dừng toàn bộ tạo audio; không mở lại trong giai đoạn này. Chương trình 51 node, 4.591 mục từ mới theo CSV 07 đã duyệt. Kho thực tế tại [27_vocabulary_catalog.csv](../../content/sources/27_vocabulary_catalog.csv). Không tạo hàng giữ chỗ để đạt số lượng.

## 1. Nguồn sự thật và ranh giới

- `content/sources/07_Master_Curriculum_Nodes_A1_to_C2.csv` quyết định node, cấp, chỉ tiêu mục từ mới; `content/sources/04_MVP_Content_and_Asset_Matrix.csv` quyết định chỉ tiêu phiên; `content/sources/13b_curriculum_syllabus_full.md` quyết định phân bổ từ mới từng phiên. Kho này là nguồn dữ liệu **biên soạn** cho từ/cụm và nghĩa; số học là số dẫn xuất. Không thay graph, taxonomy runtime, quyền, quota hay FSRS.
- Dữ liệu từ tiếng Việt dùng NFC, viết cách nhất quán, giữ chữ hoa tên riêng; đối chiếu trùng không phân biệt hoa thường. Một đơn vị từ/cụm có đúng một `vocab_id`, một `introduced_in_node_id`. Giữ mọi ID đã biết/đã phát hành. Tra cứu catalog và dữ liệu DB được phép trước khi thêm. Đến giai đoạn DB, nếu ID từ hiện có khác, đối chiếu và giữ ID đã phát hành; không tạo ID mới để thay thế hoặc gộp dữ liệu đang sử dụng. Công cụ offline không truy cập DB.
- Đơn vị nhiều âm tiết (ví dụ cà phê) và cụm cố định có chức năng giao tiếp (ví dụ ít đá) có thể là mục học, nhưng không thêm tùy tiện mọi tổ hợp tự do. Trong giai đoạn này số mục tính theo hình thức từ/cụm duy nhất, không theo âm tiết; nghĩa mới chưa được biên soạn không được suy diễn từ `pending`. Mục homograph phải phân biệt nghĩa bằng sense_key và usage_note; không tự động sinh nghĩa mới từ mọi bản dịch. Từ cũ xuất hiện trong câu/bài khác là tái sử dụng, không có dòng khai sinh mới. Từ trong câu ví dụ chưa xuất hiện catalog chỉ là tiếp nhận ngữ cảnh, không tự thành thẻ.
- Giữ `voc_caphe_suada` từ sample 03; sample tham chiếu nó trong node `node_sg_l1_cafe_intro`. Chọn node đó làm điểm giới thiệu (P008) và tái sử dụng trong node gọi cà phê. Đây là quyết định biên soạn, không xác nhận DB đã có record/owner. Không đổi ID mẫu.
- Lô này đưa `ly`/ `cốc` và `thìa`/ `muỗng` vào các mục học phân biệt hình thức, có liên kết `variant_of` để đối chiếu. Không coi hai cách viết giống hệt nhau với cùng nghĩa là hai mục; nếu là alias chính tả thì ghi usage_note, không tạo ID khác. Liên kết này là metadata biên soạn, không thêm quan hệ DB hoặc đường tạo thẻ riêng.
- Bản dịch EN/JA/KO/ZH là giải thích theo nghĩa cụ thể; từ xưng hô, tiểu từ, món Việt, khác biệt vùng cần chú giải chức năng, không ánh xạ máy móc. Câu ví dụ gốc tiếng Việt tự soạn; toàn bộ bản dịch và giải thích cần người có chuyên môn duyệt. Không áp một chuẩn giọng cho mọi phương ngữ.

## 2. Data dictionary

| Trường CSV | Mục đích / mapping |
|---|---|
| vocab_id | ID duy nhất, ASCII, giữ ổn định; map VocabItem.id khi đã duyệt |
| introduced_in_node_id | Node duy nhất giới thiệu; map introducedInNodeId |
| cefr_level | Cấp của node tại thời điểm giới thiệu, không phải định cấp tuyệt đối cho mọi nghĩa |
| session_plan_id | Mã kế hoạch node_id/Pnnn theo 13b, không phải ID persisted hoặc đường unlock |
| word_vi | Dạng từ/cụm NFC |
| sense_key | Mã nghĩa ASCII ổn định cho mục đã biên soạn nghĩa; `pending` là trạng thái chưa biên soạn nghĩa (không phải một nghĩa thật) |
| entry_type | noun, verb, adjective, adverb, particle, pronoun, numeral, determiner, classifier, expression, verb_phrase, adjective_phrase, fixed_phrase, other; loại theo chức năng trong ví dụ |
| meaning_vi | Giải nghĩa tiếng Việt, phân biệt với câu ví dụ |
| meaning_en/ja/ko/zh | Bản giải thích 4 ngôn ngữ; projection sang meaningJson.en/ja/ko/zh khi đã duyệt |
| example_vi | Câu Việt có ngữ cảnh, chứa dạng mục từ; tự soạn |
| tone_pattern | Chuỗi danh tính dấu thanh chính tả theo âm tiết (NGANG/HUYEN/SAC/HOI/NGA/NANG), nối dấu gạch; không phải đường cao độ hay kết quả ASR |
| ipa_segmental | Phiên âm âm đoạn rộng bản nháp, chưa bổ sung cao độ; không dùng thay IPA chuẩn |
| ipa_tonal_draft | IPA rộng gồm âm đoạn và ký hiệu thanh theo âm tiết; chưa kiểm định, không dùng làm IPA đã nghiệm thu |
| ipa_southern_segmental | IPA âm đoạn rộng giọng Nam, tham chiếu Sài Gòn/TP.HCM, bản nháp |
| ipa_southern_tonal_draft | IPA âm đoạn và ký hiệu thanh giọng Nam theo từng âm tiết, bản nháp |
| ipa_southern_full | IPA giọng Nam đã kiểm định, để trống khi draft |
| ipa_southern_status | DRAFT_UNVERIFIED hoặc VERIFIED, độc lập với ipa_status của giọng Bắc |
| ipa_full | IPA đầy đủ đã kiểm định, để trống khi draft; chỉ dùng làm VocabItem.ipa sau duyệt |
| reference_dialect | Giọng tham chiếu cho phiên âm/âm thanh đích, giữ NORTHERN cho các trường IPA cũ; các trường ipa_southern_* luôn tham chiếu SOUTHERN; không nói rằng từ chỉ dùng ở vùng đó |
| ipa_status | DRAFT_UNVERIFIED hoặc VERIFIED |
| audio_url | URL audio chính thức; trống khi chưa có |
| audio_status | `DEFERRED` cho toàn bộ 4.591 mục giai đoạn này; URL trống. `MISSING`/`VERIFIED` dành cho quy trình sau khi được cho phép mở lại; VERIFIED đòi URL thật được xác minh |
| review_status | DRAFT_UNREVIEWED hoặc REVIEWED; chỉ REVIEWED sau kiểm chuyên môn tiếng Việt/bản dịch và ví dụ |
| review_reference | Mã hoặc liên kết hồ sơ người duyệt, ngày, ngữ âm và nguồn/giọng/license audio; bắt buộc khi REVIEWED |
| variant_of | ID mục từ form khác dùng để đối chiếu; tùy chọn, không là schema quan hệ DB hoặc trigger FSRS |
| usage_note | Chú giải nghĩa, register, vùng, vai giao tiếp, biến thể, ngoại lệ |

Không biến CSV này trực tiếp thành VocabItem khi chưa đủ `ipa_full`, verified audio, bản dịch và review. Projection `tonePattern` sang convention hiện tại của runtime cần đối chiếu từ schema thật; không âm thầm đổi format đang sử dụng. `meaning_vi`, `example_vi`, `sense_key`, `session_plan_id` và metadata kiểm định là trường biên soạn ngoài persisted schema hiện tại. Không tự ý thêm cột DB.

Phiên âm âm đoạn là dự thảo biên soạn, biểu diễn rộng theo cấu trúc âm tiết và phương án âm vị tham chiếu Hà Nội; không suy diễn tất cả coda, nói tự nhiên, thanh điệu hay biến thể là giống nhau. Tài liệu ngữ âm tham chiếu: James P. Kirby, *Vietnamese (Hanoi Vietnamese)*, Journal of the International Phonetic Association (2011), [bài minh họa](https://www.phonetik.uni-muenchen.de/~jkirby/docs/kirby2011vietnamese.pdf). Bài này là nguồn phương pháp, không chứng minh từng IPA draft trong CSV. Cần đối chiếu từng từ, giọng, người nói, thanh và audio trước VERIFIED. Ký hiệu thanh quy ước trong IPA nháp: ngang ˧, huyền ˧˩, sắc ˧˥, hỏi ˨˩˦, ngã ˧ˀ˥, nặng ˨˩ʔ; âm tiết kết thúc tắc dùng sắc ˦˥ hoặc nặng ˨˩. Đây là ký hiệu phát âm rộng có ghi một số chi tiết âm vị/âm đoạn cần thiết cho người học; không phải số đo cao độ hay phiên âm hẹp. Từ có gạch nối được tách theo âm tiết. Không tạo đường cao độ, audio hoặc URL giả. Audio được hoãn theo yêu cầu; không gọi TTS hay thay đổi tài sản âm thanh hiện có.

## IPA miền Nam — quy ước biên soạn

- Tham chiếu cách phát âm Sài Gòn/TP.HCM, không đại diện mọi biến thể miền Nam. Các trường IPA Bắc tách biệt với IPA Nam; `tone_pattern` chính tả giữ nguyên; không đổi ID, nghĩa, phiên hoặc quota.
- Ký hiệu rộng, quy tắc nhất quán từ chính tả: d/gi/v dùng /j/ (biến thể lựa chọn), r dùng /ɣ/, tr /ʈ/, s /ʂ/, ch /c/, qu /w/. Âm cuối n/t sau nhóm nguyên âm trung tâm và sau thường chuyển về ŋ/k; nh/ch về n/t với biến đổi nguyên âm; một số vần có âm cuối kép môi–ngạc mềm. Chi tiết quy tắc nằm trong hàm `southern` của validator. Đây là lựa chọn mô hình biên soạn, không khẳng định mọi người nói đều dùng các âm này.
- Thanh ngã/hỏi có cùng ký hiệu ˦˨˦, nhưng dấu chính tả vẫn phân biệt. Quy ước gần đúng: ngang ˧˧, huyền ˨˩, sắc ˧˥, nặng ˨˩˨; ở âm tiết tắc cuối sắc ˦˥ và nặng ˨˩. Không coi đây là số đo F0 hay phiên âm hẹp.
- Tài liệu tham chiếu phương pháp: [Phạm & McLeod (2016), *Consonants, vowels and tones across Vietnamese dialects*](https://pubmed.ncbi.nlm.nih.gov/27172848/); [*Stress and phrasal prominence in tone languages: The case of Southern Vietnamese*](https://www.cambridge.org/core/journals/journal-of-the-international-phonetic-association/article/stress-and-phrasal-prominence-in-tone-languages-the-case-of-southern-vietnamese/13F3BF93FCA2C9BD365B2AC012C35B7D); [*The Vietnamese Language*, mục đặc điểm âm vị miền Nam](https://thanhvietcao.github.io/others/files/Vietnamese_LOTW_2025.pdf); [bảng vần Sài Gòn, tổng quan](https://en.wikipedia.org/wiki/Vietnamese_phonology#Table_of_Saigon_finals). Các nguồn mô tả hệ thống, không xác nhận từng mục từ.
- Đủ 4.591 mục giọng Nam; mọi mục có IPA âm đoạn, bản có thanh và nhãn chưa kiểm định. Không tạo audio; review độc lập vẫn bắt buộc, đặc biệt tên riêng, từ mượn và biến thể vùng. Validator kiểm tra tính đầy đủ và nhất quán của quy tắc, không thay thế thẩm định ngôn ngữ. `--publish-ready` yêu cầu cả hai IPA đã được kiểm định, không phải điều kiện merge tài liệu biên soạn vào main.

## Rà soát IPA Bắc — chuẩn hóa nhóm âm cuối nh/ch

Theo mô tả của James P. Kirby (2011), mục Velar fronting, âm cuối của các vần nh/ch có vị trí phát âm ngạc mềm hướng ra trước, thay vì âm ngạc cứng thực sự. Tham chiếu: [bài báo JIPA, tr. 383](https://doi.org/10.1017/S0025100311000181).

| Vần chính tả | Ký hiệu nháp trước | Ký hiệu nháp sau |
|---|---|---|
| anh / ach | aɲ / ac | ɛŋ̟ / ɛk̟ |
| ênh / êch | eɲ / ec | eŋ̟ / ek̟ |
| inh / ich | iɲ / ic | iŋ̟ / ik̟ |

Ký hiệu dấu hướng trước dưới phụ âm (`ŋ̟`, `k̟`) được giữ cho mục đích dạy phát âm và tránh đồng nhất máy móc với các vần ng/c khác. Quy ước dấu gạch chéo của catalog là biểu diễn rộng thiên về phát âm; không tự tuyên bố một phân tích âm vị duy nhất cho mọi hệ thống. Sửa 661 mục, 722 âm tiết, chỉ trong `ipa_segmental` và `ipa_tonal_draft`; không thay dấu thanh, chính tả, ID, IPA Nam, nghĩa, audio hay trạng thái nghiệm thu.

Ví dụ: sách /sɛk̟/, anh /ɛŋ̟/, mình /miŋ̟/. Đây là sửa quy tắc hệ thống có căn cứ, chưa phải thẩm định độc lập từng mục. Validator yêu cầu hậu tố đúng khi gặp các vần nh/ch này; kiểm thử âm tính chèn lại /sac/ cho sách đã bị từ chối.

## Thiết kế staging cho lần nhập database sau — chưa thực thi

### Ranh giới và nguồn sự thật

- CSV trong GitHub là nguồn sự thật duy nhất của dữ liệu biên soạn. Staging chỉ là bản sao snapshot bất biến theo commit, không phải nguồn sửa từ, nghĩa hoặc trạng thái review.
- Không ghi vào `VocabItem`, `MapNode`, `UserVocabCard`, `UserNodeProgress` hay các bảng runtime. Không cấp quyền Data API, không seed, không tạo audio. Không sửa Prisma runtime hiện tại.
- Chưa xác định project PostgreSQL đích. DDL dưới đây là thiết kế để kiểm tra khi được duyệt nhập database; chưa chạy, chưa tạo schema/bảng/migration. Kiểm tra schema đang tồn tại, quyền truy cập và cách phơi bày API trước mọi thao tác. Staging phải nằm ngoài schema được phơi bày, không có luồng truy cập cho client ứng dụng.
- Mỗi snapshot được định danh bởi SHA commit Git chứa CSV và SHA blob CSV; mỗi bản ghi bởi `(source_commit, vocab_id)`. Không thay ID đã có. `introduced_in_node_id`, `session_plan_id` là tham chiếu tới kế hoạch đã duyệt, chưa phải liên kết FK runtime. `variant_of` là liên kết trong cùng snapshot.
- CSV để trống nghĩa, ví dụ, IPA đã kiểm định, URL audio, review reference hoặc variant; khi nhập staging dùng NULL, không chèn URL/giải nghĩa/IPA giả. Dữ liệu draft được phép tồn tại trong staging nhưng không xuất bản.

### DDL đề xuất (chỉ tài liệu, không thực thi)

```sql
CREATE SCHEMA authoring;

CREATE TABLE authoring.vocabulary_catalog_stage (
  source_commit text NOT NULL CHECK (source_commit ~ '^[0-9a-f]{40}$'),
  source_blob_sha text NOT NULL CHECK (source_blob_sha ~ '^[0-9a-f]{40}$'),
  vocab_id text NOT NULL CHECK (vocab_id ~ '^voc_[a-z0-9_]+$'),
  introduced_in_node_id text NOT NULL CHECK (introduced_in_node_id ~ '^node_[a-z0-9_]+$'),
  cefr_level text NOT NULL CHECK (cefr_level IN ('PRE_A1','A1','A2','B1','B2','C1','C2')),
  session_plan_id text NOT NULL,
  word_vi text NOT NULL CHECK (btrim(word_vi) <> ''),
  sense_key text NOT NULL CHECK (sense_key ~ '^[a-z0-9_]+$'),
  entry_type text,
  meaning_vi text,
  meaning_en text,
  meaning_ja text,
  meaning_ko text,
  meaning_zh text,
  example_vi text,
  tone_pattern text NOT NULL,
  ipa_segmental text NOT NULL,
  ipa_tonal_draft text NOT NULL,
  ipa_full text,
  reference_dialect text NOT NULL CHECK (reference_dialect = 'NORTHERN'),
  ipa_status text NOT NULL CHECK (ipa_status IN ('DRAFT_UNVERIFIED','VERIFIED')),
  audio_url text,
  audio_status text NOT NULL CHECK (audio_status IN ('DEFERRED','MISSING','VERIFIED')),
  review_status text NOT NULL CHECK (review_status IN ('DRAFT_UNREVIEWED','REVIEWED')),
  review_reference text,
  variant_of text,
  usage_note text,
  ipa_southern_segmental text NOT NULL,
  ipa_southern_tonal_draft text NOT NULL,
  ipa_southern_full text,
  ipa_southern_status text NOT NULL CHECK (ipa_southern_status IN ('DRAFT_UNVERIFIED','VERIFIED')),
  PRIMARY KEY (source_commit, vocab_id),
  FOREIGN KEY (source_commit, variant_of)
    REFERENCES authoring.vocabulary_catalog_stage(source_commit, vocab_id)
    DEFERRABLE INITIALLY DEFERRED,
  CHECK (session_plan_id ~ '^node_[a-z0-9_]+/P[0-9]{3}$'
         AND split_part(session_plan_id,'/',1) = introduced_in_node_id),
  CHECK (variant_of IS NULL OR variant_of <> vocab_id),
  CHECK (btrim(ipa_segmental) <> '' AND btrim(ipa_tonal_draft) <> ''
         AND btrim(ipa_southern_segmental) <> '' AND btrim(ipa_southern_tonal_draft) <> ''),
  CHECK ((ipa_status = 'DRAFT_UNVERIFIED' AND ipa_full IS NULL)
         OR (ipa_status = 'VERIFIED' AND ipa_full IS NOT NULL AND btrim(ipa_full) <> '')),
  CHECK ((ipa_southern_status = 'DRAFT_UNVERIFIED' AND ipa_southern_full IS NULL)
         OR (ipa_southern_status = 'VERIFIED' AND ipa_southern_full IS NOT NULL AND btrim(ipa_southern_full) <> '')),
  CHECK ((audio_status IN ('DEFERRED','MISSING') AND audio_url IS NULL)
         OR (audio_status = 'VERIFIED' AND audio_url IS NOT NULL AND audio_url ~ '^https://[^[:space:]]+$')),
  CHECK (review_status <> 'REVIEWED' OR
         (review_reference IS NOT NULL AND btrim(review_reference) <> '')),
  CHECK (sense_key <> 'pending' OR
         (entry_type IS NULL AND meaning_vi IS NULL AND meaning_en IS NULL
          AND meaning_ja IS NULL AND meaning_ko IS NULL AND meaning_zh IS NULL
          AND example_vi IS NULL AND review_status = 'DRAFT_UNREVIEWED'))
);
ALTER TABLE authoring.vocabulary_catalog_stage ENABLE ROW LEVEL SECURITY;
-- Không GRANT, không tạo policy client, không dùng schema public.
-- Chỉ thực thi sau khi xác nhận DB đích và quyền tối thiểu cho người nhập.
```

### Quy trình nhập khi được phê duyệt riêng

1. Xác nhận database đích, quyền thực thi, phạm vi môi trường và bản backup phù hợp. Đọc schema thật; dừng nếu schema/table trùng tên hoặc cấu trúc không khớp. Không tự mở quyền hay chuyển môi trường.
2. Chốt commit/blob SHA CSV và các nguồn master/matrix/syllabus cùng commit. Chạy validator `--complete`; kiểm tra đủ 4.591 ID duy nhất, 48 node dạy từ + 3 checkpoint và 583 phiên, cả hai IPA draft. Vẫn yêu cầu audio DEFERRED và URL trống ở giai đoạn này. Nếu lệch thì dừng trước ghi.
3. Trong một transaction, kiểm tra snapshot đã tồn tại theo source_commit. Nếu đã có, so toàn bộ bản ghi với CSV: khớp hoàn toàn thì no-op; lệch thì rollback. Nếu chưa có, chèn đủ snapshot (parameter hóa, chuyển ô trống thành NULL); không upsert âm thầm hoặc xoá dữ liệu cũ. Không thêm/bớt quyền hoặc liên kết runtime.
4. Trước commit, kiểm tra số dòng, ID, quota, hai IPA, trạng thái review/audio, variant và đối chiếu nội dung từng trường. Sai bất kỳ điều kiện nào thì rollback toàn bộ. Sau commit đọc lại snapshot để xác thực.
5. Chuyển sang `VocabItem` là bước riêng, chỉ sau khi `--publish-ready` đạt, đầy đủ nghĩa, IPA đã kiểm định, audio thật và migration runtime được duyệt. Không dùng staging thay generation FSRS hoặc tạo thẻ mới tự động.

**Trạng thái:** đã phê duyệt hướng staging, chưa nhập dữ liệu, chưa chạy DDL, chưa xác định database đích. DDL là hợp đồng dự thảo, chưa được chạy thử với PostgreSQL thật.

## 3. Tiến độ giai đoạn từ và IPA

| Cấp | Chỉ tiêu | Từ/cụm + IPA nháp | Còn lại |
|---|---:|---:|---:|
| PRE_A1 | 35 | 35 | 0 |
| A1 | 500 | 500 | 0 |
| A2 | 706 | 706 | 0 |
| B1 | 800 | 800 | 0 |
| B2 | 850 | 850 | 0 |
| C1 | 875 | 875 | 0 |
| C2 | 825 | 825 | 0 |
| **Tổng** | **4.591** | **4.591** | **0** |

- 48 node dạy từ đạt chỉ tiêu; 3 checkpoint có 0 mục mới. 580 phiên có từ mới, 3 phiên không có từ mới; toàn bộ 583 phiên theo 13b đạt hạn mức từ.
- B12 giữ nguyên 593 bản thảo trước đó và bổ sung 3.942 bản thảo từ A2 đến C2. Ngày 02/01/2027 thêm 56 bản thảo A2 của `node_sg_l2_street_directions`. Cả 4.591 mục đã có mã nghĩa, loại từ, nghĩa tiếng Việt, bản dịch EN/JA/KO/ZH và ví dụ tiếng Việt. Không còn mục có `sense_key=pending`.
- Giữ nguyên các trường IPA, ID và quan hệ giới thiệu. Đối chiếu âm tiết lặp trong từng giọng chỉ phát hiện sai lệch nội bộ. Chưa xác nhận tính chính xác ngữ âm. Đề nghị người duyệt kiểm tra nghĩa của “họ” trong bài làm quen, cách phân chia phần thịt trong món phở, phạm vi nghĩa của “màu xanh” và ranh giới từ trong “sai số nhà”.
- Toàn bộ 4.591 mục: IPA Bắc/Nam `DRAFT_UNVERIFIED`, audio `DEFERRED`, review `DRAFT_UNREVIEWED`; 0 IPA Bắc/Nam đã kiểm định, 0 audio được tạo, 0 mục nghiệm thu. Đủ quota không đồng nghĩa đủ chất lượng ngôn ngữ hoặc sẵn sàng học/publish.

### Từ đường phố miền Nam thêm ngày 02/01/2027

Chủ dự án duyệt thêm từ mà thế giới 3D đang dùng nhưng kho từ chưa có. Tất cả được giới thiệu trong `node_sg_l2_street_directions`, 8 mục mỗi phiên. Đối chiếu 43 mục `pendingWords` của `assets/reference/world-v1/index.json` theo mục 1:

| Xử lý | Mục |
|---|---|
| Thêm nguyên dạng | bánh kẹo, bình trà, bếp, chén, cây, cửa cuốn, cửa kính, cửa sắt, giao hàng, gánh hàng rong, hủ tiếu, mái hiên, mái ngói, mái nhà, mái tôn, máy may, mía, nón bảo hiểm, nước mía, nồi, quần áo, thau, thuốc, thớt, tạp hóa, tủ thuốc, xe ba gác, xe số, xe tay ga, xe tải, xe đạp, xe đạp điện, xích lô, áo, điện thoại |
| Thêm bằng dạng miền Nam | ô thành `cây dù`; cây cảnh thành `cây kiểng` |
| Gộp vào mục trên | gánh hàng vào `gánh hàng rong` |
| Đã có dưới dạng khác | taxi, xe taxi là `tắc-xi` (`voc_tac_xi_3019e44b`) |
| Không phải cụm cố định | quán phở, tiệm bánh mì, xe bánh mì; thay bằng hai từ dùng chung `tiệm`, `xe đẩy` |

17 mục còn lại là từ chỉ đường và mốc đường: lạc đường, giùm, quẹo phải, quẹo trái, đầu hẻm, cuối hẻm, sát bên, bảng hiệu, góc đường, cây xăng, vòng xoay, đi lố, hẻm cụt, nhắc lại, đèn đỏ, kẹt xe, cột điện. Các từ băng qua, vỉa hè, kênh, cầu, hẻm đã có ID nên không khai sinh lại. `variant_of` nối quẹo phải, quẹo trái, nón bảo hiểm, chén, góc đường và kẹt xe với rẽ phải, rẽ trái, mũ bảo hiểm, bát, góc phố và tắc đường.

## 4. Quy trình và kiểm định

1. Thêm hoặc sửa hình thức từ/cụm theo outcome, quota của node/phiên; đối chiếu catalog trước khi sinh ID. Từ cũ tái sử dụng, không khai sinh lần nữa. Giữ ID đã phát hành; không thay graph hoặc quota tự động.
2. Kiểm tra chọn từ theo chủ đề, nghĩa tiềm năng, độ khó, tần suất và tính tự nhiên; phân biệt dạng vùng, văn phong, từ đơn/ghép/cụm cố định. Danh sách hiện là bản biên soạn cần chuyên gia rà soát; phân bổ phiên theo quota không chứng minh đã phù hợp tuyệt đối với nội dung từng phiên.
3. Kiểm định IPA từng mục, giọng tham chiếu và ngoại lệ; đối chiếu với chuyên gia. Không tự gán `VERIFIED` và không điền `ipa_full` cho bản nháp. Không làm audio trong giai đoạn này.
4. Đã mở giai đoạn soạn bản nháp nghĩa, loại từ, bốn bản dịch và ví dụ theo chỉ đạo ngày 29/12/2026. Cần tách sense theo nghĩa và giữ liên kết variant hợp lệ. Không biến `pending` thành nghĩa giả. Audio tiếp tục hoãn cho tới khi người quản lý dự án chỉ đạo mở lại.
5. Chạy validator offline; kiểm tra trùng ID, trùng hình thức/ý nghĩa, node/cấp/phiên, checkpoint, quota, danh tính thanh, số âm tiết IPA, ký hiệu thanh, trạng thái và URL audio. `--complete` chỉ kiểm tra đầy đủ định lượng; `--publish-ready` vẫn đòi tất cả nghĩa, IPA, audio và review đã nghiệm thu. Không seed bản nháp.
6. Mở rộng bằng phiên bản curriculum được phê duyệt; cập nhật các nguồn định lượng và validator có kiểm soát trước khi thêm node, không tạo lại mục cũ.

```sh
node tools/curriculum/27_validate_vocabulary.mjs
node tools/curriculum/27_validate_vocabulary.mjs --complete
node tools/curriculum/27_validate_vocabulary.mjs --publish-ready
```

Kết quả kiểm tra logic JS trên nội dung CSV với cả hai giọng: `--complete` đạt (4.591 mục, 0 lỗi); `--publish-ready` không đạt đúng dự kiến. Đã chạy bằng Node cục bộ. Không nhập hoặc công bố dữ liệu.

## Danh sách chờ duyệt ngày 29/12/2026

Xuất danh sách biên tập ngay tại phiên bản đang kiểm tra bằng lệnh sau.

```sh
node tools/curriculum/27_validate_vocabulary.mjs --review-queue > /tmp/easy-viet-review.jsonl
```

Chạy riêng từng chế độ. Danh sách chỉ được xuất sau khi qua kiểm tra
định lượng. Thứ tự lấy từ release_phase và access_tier của master 07.
Ưu tiên v1.0 FREE, v1.0 PRO rồi các đợt sau. Giữ thứ tự CSV trong từng nhóm.
Lệnh không thay đổi CSV hay trạng thái duyệt. Mỗi dòng có mã
từ, mã buổi, slide, chủ đề, các nhóm việc còn thiếu và hai mã SHA-256.
Đối chiếu rowSha256 với bản JSON của dòng CSV theo thứ tự cột gốc và
lessonSha256 với byte gốc của bài. Cần đối chiếu lại nếu một mã thay đổi.

Từ B12, mỗi dòng kèm cấp độ, IPA nháp hai miền và dấu thanh trong
`ipaDraft`. Trường `draft` chứa nghĩa, bản dịch, ví dụ và loại từ đã soạn.
Giá trị `null` cho biết chưa có bản thảo nghĩa. Không sao chép lời thoại hay
phương án nhiễu làm bản dịch. Trong 3.942 bản thảo bổ sung, 3.222 mục có dẫn chứng
lời thoại và 720 mục cần đối chiếu tình huống ngoài lời thoại.

| Cấp | Tổng | Có bản thảo nghĩa | Cần biên soạn | Có lời thoại |
|---|---:|---:|---:|---:|
| PRE_A1 | 35 | 35 | 0 | 32 |
| A1 | 500 | 500 | 0 | 433 |
| A2 | 706 | 706 | 0 | 642 |
| B1 | 800 | 800 | 0 | 605 |
| B2 | 850 | 850 | 0 | 587 |
| C1 | 875 | 875 | 0 | 739 |
| C2 | 825 | 825 | 0 | 760 |
| Tổng | 4.591 | 4.591 | 0 | 3.798 |

Ưu tiên lời thoại chứa nguyên từ hoặc cụm từ trong buổi giới thiệu.
Nếu không có lời thoại, ghi vị trí tương tác đầu tiên có từ đích. Có 407
mục trỏ tới lựa chọn, 367 tới đề bài và 19 tới phần tương tác khác. Không
sử dụng câu nhiễu làm ví dụ. Người biên tập cần kiểm tra nghĩa theo ngữ cảnh
kể cả khi có lời thoại.

- [x] Soạn nghĩa, bốn bản dịch và ví dụ cho 3.942 mục còn lại.
- [ ] Đối chiếu “cất bến” với cách dùng tại bến tàu, “hạt nhân” với thuật ngữ
  cà phê và “ví dặm” với tên gọi dân ca ví, giặm. Kiểm tra vai giao tiếp
  của “mệ” và “o” trong bài Huế. Giữ nguyên dạng từ nguồn trong khi chờ duyệt.
- [ ] Chuyên gia rà soát cả 4.591 mục. Chú ý cách gọi tiền ở hai miền,
  sự khác nhau giữa hóa đơn và biên lai, nghĩa của gửi tiền và tiền chẵn.
- [ ] Kiểm định độc lập từng bản IPA Bắc và Nam, lưu hồ sơ duyệt.
- [ ] Audio tiếp tục hoãn. Chỉ xử lý khi có quyết định mở lại.
- [ ] Kiểm tra lại --publish-ready trước khi xem xét chuyển sang runtime.
