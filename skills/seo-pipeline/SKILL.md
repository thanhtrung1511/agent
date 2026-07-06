---
name: seo-pipeline
description: Quy trình SEO trọn gói "một phát ăn ngay" — đưa vào LINK bài viết có sẵn hoặc TỪ KHÓA, skill tự nhận diện rồi chạy hết vòng: chấm điểm → viết lại (outline → viết bài → làm ảnh) → chấm lại, lặp tới khi đạt chuẩn. Dùng skill này khi user gõ /seo-pipeline hoặc muốn "làm bài chuẩn tới khi đạt điểm", "chấm rồi viết lại cho đạt", "đưa link tự cải thiện bài", "đưa từ khóa tự viết bài hoàn chỉnh có ảnh và chấm điểm", "viết lại bài này cho lên điểm", "làm trọn gói bài SEO", hoặc chỉ dán một URL/đường dẫn file bài viết (hoặc một từ khóa) kèm ý muốn có bài hoàn chỉnh đã chấm điểm. Đây là skill ĐIỀU PHỐI cả vòng — khác với các skill lẻ (content-outline chỉ làm dàn ý, content-score chỉ chấm điểm): dùng skill này khi user muốn CHẠY HẾT một mạch chứ không phải từng khúc.
---

# SEO Pipeline — Quy trình nội dung SEO trọn gói

Skill này **điều phối** 2 agent và các skill lẻ thành một vòng khép kín, để từ một
**link bài** hoặc một **từ khóa**, cho ra **bài viết hoàn chỉnh + ảnh + đã chấm đạt chuẩn**
mà không phải bấm tay từng bước.

Mục tiêu: **tự nhận diện đầu vào, tự chạy hết, hỏi càng ít càng tốt.**

Công cụ dùng (gọi qua tool **Agent**):
- **`seo-auditor`** — chấm điểm bài (checklist nha khoa, thang 100) + soát on-page + chỉ ra mục mất điểm.
- **`seo-writer`** — viết lại/viết mới: outline → bài → ảnh (đã tích hợp skill `content-image`).

Ngưỡng "đạt": **điểm nội dung ≥ 80/100** VÀ không còn lỗi on-page mức FAIL nặng. Lặp **tối đa 3 vòng** viết lại để tránh chạy vô tận.

---

## Bước 0 — Tự nhận diện đầu vào

Nhìn thứ user đưa và tự phân luồng, **không hỏi lại nếu đã đoán được**:

- Có `http://` / `https://`, hoặc là **đường dẫn file** `.md`/`.html`/`.txt` đang tồn tại
  → **LUỒNG A: Cải thiện bài có sẵn** (đã có nội dung để chấm).
- Là **cụm từ ngắn** không phải URL/đường dẫn (ví dụ "niềng răng trong suốt giá bao nhiêu")
  → **LUỒNG B: Viết mới từ từ khóa**.
- Mơ hồ (vừa giống chủ đề vừa có thể là tên file): thử coi có phải file tồn tại không; nếu không,
  coi như từ khóa.

---

## Bước 0.5 — Hỏi gọn TỐI ĐA 1 lần (chỉ khi thật cần)

Gộp mọi thứ còn thiếu vào **một câu hỏi duy nhất**, rồi chạy. Thứ nên biết cho bài nha khoa/YMYL:

```
Cho mình 2 thông tin để chạy (bỏ trống cũng được, mình dùng mặc định):
[1] Tên phòng khám/thương hiệu (dùng cho CTA + chip trên ảnh) — mặc định: "TÊN PHÒNG KHÁM"
[2] Đối tượng đọc — mặc định: người đang tìm hiểu, chưa chuyên môn
```

Nếu user đã cung cấp, hoặc bảo "tự quyết / tự làm" → **không hỏi**, dùng mặc định và ghi chú lại
trong phần bàn giao để user thay sau. Tuyệt đối không hỏi lắt nhắt nhiều lần.

---

## Bước 1 — Chạy vòng

### LUỒNG A — Cải thiện bài có sẵn (link/file)

1. **Chấm điểm gốc.** Spawn `seo-auditor` với đường dẫn/URL bài → lấy: điểm số, danh sách
   **mục mất điểm cụ thể**, và đề xuất viết lại. Ghi lại điểm gốc.
2. **Đã đạt?** Nếu điểm ≥ 80 và không có lỗi FAIL nặng → **dừng**, báo cáo (không cần viết lại,
   khỏi tốn công). Nêu bài đã đạt, kèm vài chỉnh nhỏ nếu có.
3. **Chưa đạt → viết lại.** Spawn `seo-writer`, **truyền kèm danh sách mục mất điểm** để nó vá
   đúng chỗ. Yêu cầu nó làm theo thứ tự: **outline (bám intent + vá điểm yếu) → viết full bài →
   làm ảnh** (thumbnail bám tiêu đề + ảnh minh họa bám nội dung/số liệu trong bài).
4. **Chấm lại.** Spawn `seo-auditor` trên bản mới.
5. **Lặp.** Nếu vẫn chưa đạt và **chưa quá 3 vòng** → quay lại bước 3, lần này nhắm **đúng mục còn
   yếu** mà auditor vừa chỉ (đừng viết lại mù). Đạt hoặc hết vòng thì dừng.

### LUỒNG B — Viết mới từ từ khóa

1. **Viết bài.** Spawn `seo-writer` với từ khóa → outline → viết full bài → làm ảnh.
2. **Chấm điểm.** Spawn `seo-auditor` trên bài vừa viết.
3. **Chưa đạt → sửa.** Spawn `seo-writer` sửa **đúng mục mất điểm** auditor chỉ ra (không viết lại
   từ đầu nếu chỉ thiếu vài phần) → **chấm lại**. Lặp tối đa 3 vòng.
4. Đạt hoặc hết vòng thì dừng.

---

## Nguyên tắc xuyên suốt

- **Thứ tự khi viết lại luôn là: outline → viết bài → CHỐT nội dung → làm ảnh.** Vì infographic/
  bảng so sánh/sơ đồ phải lấy số liệu từ thân bài; làm ảnh trước khi chốt bài sẽ phải làm lại.
  (Thumbnail chỉ cần tiêu đề nên linh hoạt.)
- **Mỗi vòng phải nhắm mục tiêu**, không lặp lại y hệt: đưa cho writer đúng feedback của auditor
  vòng trước, để mỗi lần viết lại thật sự kéo điểm lên.
- **YMYL (nha khoa/y tế):** đảm bảo bài luôn có chống chỉ định, rủi ro, disclaimer y khoa, và nêu
  chẩn đoán phải qua bác sĩ — đây là các mục auditor hay trừ điểm nếu thiếu.
- **Không hỏi vặt.** Đã có đủ để chạy thì chạy; chỉ dừng hỏi khi thiếu thứ sống còn và gộp 1 lần.

---

## Bước 2 — Lưu & bàn giao

- Lưu bài `.md` và thư mục ảnh cạnh nhau, đặt tên theo slug (ví dụ `outputs/<slug>/`).
- Báo cáo cuối gọn gàng:
  - **Điểm: gốc X → cuối Y** (qua mấy vòng).
  - **Title + meta** đã chốt.
  - **Đường dẫn bài** + **danh sách ảnh (PNG) kèm ALT text gợi ý**.
  - Những mục đã vá để lên điểm (để user thấy đã cải thiện gì).
  - Nếu dùng mặc định (tên phòng khám…): nhắc user chỗ cần thay.
