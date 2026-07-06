---
name: onpage-check
description: Kiểm tra sức khỏe SEO on-page kỹ thuật của một URL bất kỳ (title, meta, H1/H2, ALT ảnh, canonical, robots, mobile, Open Graph, internal link…) và chấm PASS/WARN/FAIL. Dùng skill này khi user gõ /onpage-check hoặc muốn "audit on-page", "kiểm tra SEO kỹ thuật", "check on-page", "soát lỗi SEO trang", "trang này SEO ổn chưa", "kiểm tra title meta thẻ heading", "audit kỹ thuật URL", hoặc đưa một URL và muốn biết các lỗi SEO kỹ thuật cơ bản. Khác với content-score-nganhnhakhoa (chấm CHẤT LƯỢNG NỘI DUNG theo checklist nha khoa), skill này soát YẾU TỐ KỸ THUẬT on-page cho mọi loại website.
---

# Onpage Check — Audit SEO on-page kỹ thuật cho URL bất kỳ

Khi user gọi `/onpage-check` hoặc đưa URL cần soát kỹ thuật, thực hiện theo workflow dưới đây. Kết quả là một **scorecard PASS/WARN/FAIL** cho các yếu tố on-page chuẩn, kèm khuyến nghị sửa.

Skill này bổ trợ cho `content-score-nganhnhakhoa`: cái kia chấm **chất lượng nội dung** (YMYL, E-E-A-T), còn cái này soát **kỹ thuật on-page** (thẻ meta, heading, index, mobile…). Dùng cả hai để có bức tranh đầy đủ.

---

## Bước 1 — Đầu vào

Nếu user đã đưa URL thì chạy luôn. Nếu thiếu, hỏi:

```
[1] URL cần kiểm tra (bắt buộc)
[2] Keyword chính (tuỳ chọn — để kiểm tra keyword có trong Title/H1 không)
```

---

## Bước 2 — Chạy audit (kết nối tới URL ngoài)

Chạy script có sẵn — nó tải HTML trực tiếp từ website và trả về scorecard:

```bash
python3 scripts/onpage_audit.py "<URL>" "<keyword>"
```

Script kiểm 12 mục: Title (độ dài), Meta description (độ dài), số H1 (nên đúng 1), H2, keyword trong Title/H1, độ dài nội dung, % ảnh có ALT, internal/external link, canonical, meta robots (cảnh báo noindex), viewport (mobile), Open Graph. Mỗi mục gắn PASS/WARN/FAIL.

Nếu script không chạy được, fallback dùng `WebFetch` và kiểm thủ công các mục trên.

---

## Bước 3 — Diễn giải & khuyến nghị

Đừng chỉ in lại scorecard. Với mỗi mục **WARN/FAIL**, giải thích ngắn *tại sao quan trọng* và *cách sửa*:

- **Title 50–60 ký tự**: dài hơn bị Google cắt đuôi trên SERP; ngắn quá thì phí không gian hiển thị.
- **Meta description 140–160**: quá dài bị cắt; nên chứa keyword + CTA để tăng CTR.
- **Chỉ 1 H1**: nhiều H1 làm loãng chủ đề chính Google hiểu về trang.
- **noindex**: nghiêm trọng — trang sẽ không lên Google; kiểm tra ngay có phải vô tình không.
- **ALT ảnh thấp**: mất cơ hội SEO ảnh + hại accessibility.
- **Thiếu canonical / viewport / OG**: rủi ro trùng lặp, trải nghiệm mobile, và hiển thị khi share mạng xã hội.

Kết bằng danh sách **việc cần làm ưu tiên** (FAIL trước, rồi WARN theo mức tác động).

---

## Lưu ý

- Đây là audit **on-page** ở mức HTML, không đo tốc độ tải (PageSpeed) hay backlink.
- Với **nhiều URL**: chạy lần lượt và cuối cùng in bảng tổng hợp số PASS/WARN/FAIL mỗi trang.
- Trung thực: nếu trang chặn tải (403) hoặc render bằng JS (HTML rỗng), báo rõ là không soát được đầy đủ.
