---
name: content-image
description: Thiết kế ảnh cho bài viết bằng SVG rồi xuất PNG sắc nét — ảnh thumbnail/đại diện (OG image) và ảnh minh họa chèn trong bài (infographic, bảng so sánh, sơ đồ quy trình, card số liệu, checklist). Dùng skill này khi user gõ /content-image hoặc muốn "thiết kế ảnh", "làm thumbnail", "ảnh đại diện bài viết", "ảnh bìa bài", "ảnh featured", "OG image", "ảnh minh họa trong bài", "infographic", "ảnh cho bài SEO", "vẽ sơ đồ cho bài", "bảng so sánh dạng ảnh", "banner bài viết", hoặc đưa một bài viết/tiêu đề và muốn có ảnh đi kèm để đăng blog/mạng xã hội. Kể cả khi user chỉ nói "làm cho tôi cái ảnh bìa" hay "cần ảnh chèn bài" mà không nói chữ SEO/thiết kế, nếu mục đích là ảnh minh họa cho bài viết thì dùng skill này.
---

# Content Image — Thiết kế ảnh cho bài viết

Skill này tạo ảnh cho bài viết mà **không cần API sinh ảnh, không tốn phí**: viết đồ họa bằng
**SVG** (chữ thật, sắc nét, dễ sửa) rồi dùng script render sang **PNG** cho blog/mạng xã hội.

Kết quả: một hoặc nhiều file PNG sẵn sàng đăng, kèm file SVG gốc để sửa lại sau này.

Hợp nhất với: ảnh **thumbnail/đại diện** (OG image) và **ảnh minh họa chèn trong bài**
(infographic, bảng so sánh, sơ đồ quy trình, card số liệu, checklist). SVG mạnh ở đồ họa có
chữ/số/khối. Nếu user cần **ảnh chân thực như chụp** (người thật, cảnh vật), báo rõ giới hạn
này và gợi ý dùng ảnh stock hoặc công cụ AI sinh ảnh riêng — SVG không làm được ảnh photorealistic.

---

## Bước 1 — Hiểu cần ảnh gì

Nếu user đã nói rõ thì bỏ qua. Nếu thiếu, hỏi gọn 3 điều (hỏi 1 lượt, ngắn):

```
=== CONTENT IMAGE ===
Cho mình vài thông tin để thiết kế ảnh:

[1] Ảnh cho bài nào / chủ đề gì?  (dán tiêu đề, từ khóa, hoặc đường dẫn file bài viết)
[2] Cần loại ảnh nào?
    - Thumbnail / ảnh đại diện (1 ảnh bìa đầu bài)
    - Ảnh chèn trong bài (infographic / bảng so sánh / sơ đồ / card số liệu / checklist)
    - Cả hai
[3] Màu thương hiệu? (mã màu hoặc tên — nếu không có, mình dùng theme Medical Teal sạch, hợp y tế)
```

**Nếu user đưa đường dẫn file bài viết** (ví dụ file `.md` vừa viết): đọc file đó, tự rút ra
tiêu đề (H1), các mục H2 chính, và số liệu nổi bật. Từ đó **chủ động đề xuất bộ ảnh** thay vì
bắt user nghĩ — ví dụ: 1 thumbnail + 1 bảng so sánh (từ mục so sánh) + 1 sơ đồ (từ mục quy trình).
Nêu ngắn gọn kế hoạch rồi làm luôn.

---

## Bước 2 — Đọc design guide và chọn mẫu

Đọc `references/design-guide.md`. File đó có: kích thước chuẩn, bảng màu các theme, thang chữ,
và **mẫu SVG copy-paste cho từng loại ảnh** (A: thumbnail, B: bảng so sánh, C: sơ đồ quy trình,
D: card số liệu, E: checklist).

Chọn mẫu hợp với loại ảnh cần làm rồi tùy biến. Không cần thuộc lòng SVG — lấy mẫu, thay nội dung.

Ghi nhớ nguyên tắc "pro" (chi tiết trong guide): chữ ít & to & thoáng, 1 màu nhấn duy nhất, chừa
lề an toàn, tương phản đủ, ngành y tế thì sạch sẽ tin cậy chứ không lòe loẹt.

---

## Bước 3 — Viết SVG

Với mỗi ảnh, tạo 1 file `.svg`. Bám mẫu trong design guide và lưu ý:

- **viewBox đúng mục đích**: thumbnail/OG `0 0 1200 630`; ảnh chèn ngang `0 0 1200 675`;
  infographic dọc `0 0 1080 1350`; ảnh vuông `0 0 1080 1080`.
- **Font đã có sẵn** (script tự nạp): `'Montserrat'` cho tiêu đề/số, `'Be Vietnam Pro'` cho chữ thường.
  Luôn để fallback `,system-ui,sans-serif`.
- **Tiếng Việt xuống dòng thủ công**: tách tiêu đề dài thành nhiều `<tspan x=".." dy="1.12em">`.
  Nhớ tiếng Việt dài hơn tiếng Anh — ước lượng bề rộng để chữ không tràn khung (công thức trong guide).
- **Chữ luôn là `<text>`**, không convert thành path. Icon đơn giản vẽ bằng `<path>`/`<circle>`.
- Escape ký tự đặc biệt trong text: `&` → `&amp;`, `<` → `&lt;`.

---

## Bước 4 — Render SVG → PNG

Chạy script (đã lo sẵn Chrome headless, fallback qlmanage):

```bash
python3 scripts/render.py <file.svg> <file.png>            # mặc định 2x, nền trong suốt
python3 scripts/render.py <file.svg> <file.png> --bg white # ảnh đại diện nên nền trắng chắc ăn
```

- Mặc định xuất **2x** (retina) cho nét. Muốn đúng kích thước gốc: thêm `--scale 1`.
- **Ảnh đại diện/OG image**: nên `--bg white` (một số nền tảng không nhận PNG trong suốt, ra nền đen).
- Ảnh chèn trong bài: để trong suốt (mặc định) nếu muốn hòa nền, hoặc `--bg white` nếu nền bài trắng.

Sau khi render, **kiểm tra lại**: mở/đọc ảnh PNG kiểm chứng chữ không tràn, không đè, tương phản ổn.
Nếu lệch thì sửa SVG rồi render lại — đừng giao ảnh lỗi.

---

## Bước 5 — Lưu và bàn giao

Lưu tất cả vào một thư mục cạnh bài viết, ví dụ `images/` hoặc `<ten-bai>-images/`. Giữ cả `.svg`
(để sửa sau) lẫn `.png` (để đăng). Đặt tên file theo nội dung: `thumbnail.png`,
`bang-so-sanh-ho-rang-ho-xuong.png`, `so-do-quy-trinh-nieng.png`...

Báo cáo cho user:
- Danh sách file đã tạo (đường dẫn PNG + kích thước px).
- Ảnh nào dùng ở đâu (thumbnail đầu bài / chèn ở mục nào).
- Gợi ý ALT text ngắn cho mỗi ảnh (tốt cho SEO) — bám từ khóa bài viết.

---

## Ghi chú

- **Sửa nhanh**: muốn đổi chữ/màu, sửa thẳng file `.svg` rồi chạy lại Bước 4 — không phải làm lại từ đầu.
- **Bộ ảnh đồng bộ**: khi làm nhiều ảnh cho cùng 1 bài, dùng chung 1 theme màu + 1 font để trông cùng bộ.
- **Giới hạn**: SVG hợp đồ họa chữ/số/khối/sơ đồ. Cần ảnh người/cảnh chân thực thì đây không phải công cụ đúng.
