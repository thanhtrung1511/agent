# agent

Bộ **Claude Code skills** phục vụ quy trình SEO & nội dung.

## Skills

| Skill | Chức năng |
|---|---|
| [`seo-pipeline`](skills/seo-pipeline) | **Trọn gói:** đưa link bài cũ hoặc từ khóa → tự nhận diện → chấm/viết → viết lại (outline → bài → ảnh) → chấm lại, lặp tới khi đạt chuẩn |
| [`content-outline`](skills/content-outline) | Dựng dàn ý bài viết chuẩn SEO từ một từ khóa chính |
| [`meta-writer`](skills/meta-writer) | Viết title tag + meta description chuẩn SEO |
| [`content-image`](skills/content-image) | Thiết kế ảnh bài viết (thumbnail, infographic, sơ đồ…) bằng SVG rồi xuất PNG sắc nét — miễn phí, không cần API |
| [`content-score-nganhnhakhoa`](skills/content-score-nganhnhakhoa) | Chấm điểm bài viết nha khoa theo checklist chuẩn (thang 100) |
| [`onpage-check`](skills/onpage-check) | Kiểm tra SEO on-page kỹ thuật của một URL (title, meta, heading, ALT…) |
| [`keyword`](skills/keyword) | Gom nhóm / phân loại keyword SEO |

## Agents

| Agent | Chức năng |
|---|---|
| [`seo-writer`](agents/seo-writer.md) | Sáng tạo nội dung SEO: outline + title/meta + **thiết kế ảnh** (dùng skills `content-outline`, `meta-writer`, `content-image`) |
| [`seo-auditor`](agents/seo-auditor.md) | Kiểm định & chấm điểm bài nha khoa + soát on-page (dùng skills `content-score-nganhnhakhoa`, `onpage-check`) |

## Cài đặt

Copy thư mục skill vào `~/.claude/skills/` và file agent vào `~/.claude/agents/` là dùng được. Trong Claude Code gọi bằng
`/<tên-skill>` hoặc nói yêu cầu tương ứng, ví dụ *"lên dàn ý bài về X"*, *"làm thumbnail cho bài"*.

## Yêu cầu

- Một số skill dùng Python 3 cho script phụ trợ.
- `content-image` render SVG→PNG bằng Google Chrome (fallback `qlmanage` trên macOS).

## workspace/

Nội dung công việc đi kèm (độc lập, không liên kết repo khác):

- `Webpetshop/` — website petshop "Bố của Bông" (đã tách khỏi repo gốc).
- `ho-xuong-ham-co-nieng-rang-duoc-khong.md` — bài viết SEO mẫu.
- `bao-cao-aio-traffic-2026.html`, `Dinh-huong-SEO-Nhua-Viet-Nam-2026.xlsx`, `output/` — báo cáo & dữ liệu SEO.
