# agent

Một **dự án Claude Code** minh họa mô hình **agent điều phối sub-agent** cho quy trình SEO nội dung.

Agent và skill được đặt ở **cấp dự án** — nằm trong `.claude/` ngay tại gốc repo. Khi mở thư mục
dự án này bằng Claude Code, toàn bộ agent + skill **tự động nạp theo phạm vi dự án**, không cần copy
đi đâu, không đụng tới cấu hình cá nhân của máy.

## Cấu trúc

```
agent/
├── .claude/
│   ├── agents/        # 2 sub-agent chuyên môn hóa (cấp dự án)
│   │   ├── seo-writer.md
│   │   └── seo-auditor.md
│   └── skills/        # 7 skill (cấp dự án)
│       ├── seo-pipeline/           # điều phối cả vòng
│       ├── content-outline/
│       ├── meta-writer/
│       ├── content-image/
│       ├── content-score-nganhnhakhoa/
│       ├── onpage-check/
│       └── keyword/
├── outputs/           # KẾT QUẢ CHẠY thật của một lần điều phối
└── workspace/         # tài liệu/dữ liệu đi kèm (Webpetshop, báo cáo SEO…)
```

## Cách dùng (cấp dự án — không cần cài vào máy)

1. Clone repo này về máy.
2. Mở **thư mục dự án** bằng Claude Code (làm việc ngay trong thư mục repo).
3. Claude Code tự nhận `.claude/agents` và `.claude/skills` ở phạm vi dự án — gọi ngay được, ví dụ
   `/seo-pipeline`, hoặc giao việc cho agent `seo-writer` / `seo-auditor`.

> Không copy vào thư mục cá nhân của máy. Đặt ở cấp dự án giúp agent/skill đi theo repo, ai clone về
> cũng chạy được y hệt.

## Mô hình điều phối agent

```
        ┌──────────────────────────────────────┐
        │   Claude Code (agent ĐIỀU PHỐI)       │
        │   dùng skill: seo-pipeline            │
        └───────────────┬──────────────────────┘
             giao việc ↓        ↓ giao việc
     ┌──────────────────┐   ┌──────────────────────┐
     │   seo-writer     │   │     seo-auditor      │
     │ (sáng tạo)       │   │ (kiểm định+viết lại) │
     ├──────────────────┤   ├──────────────────────┤
     │ content-outline  │   │ content-score-...    │
     │ meta-writer      │   │ onpage-check         │
     │ content-image    │   │                      │
     └──────────────────┘   └──────────────────────┘
```

- **Agent điều phối** (Claude Code) tự phân rã việc, giao cho 2 sub-agent, rồi tổng hợp.
- Mỗi **sub-agent** chỉ dùng đúng bộ skill của vai trò mình → chuyên môn hóa.
- Chỉ agent điều phối mới có quyền spawn sub-agent; sub-agent không gọi agent khác.

## Agents

| Agent | Vai trò | Skills |
|---|---|---|
| [`seo-writer`](.claude/agents/seo-writer.md) | Sáng tạo nội dung + thiết kế ảnh | `content-outline`, `meta-writer`, `content-image` |
| [`seo-auditor`](.claude/agents/seo-auditor.md) | Kiểm định, chấm điểm, đề xuất viết lại | `content-score-nganhnhakhoa`, `onpage-check` |

## Skills

| Skill | Chức năng |
|---|---|
| [`seo-pipeline`](.claude/skills/seo-pipeline) | **Điều phối trọn gói:** link/từ khóa → chấm/viết → viết lại (outline → bài → ảnh) → chấm lại, lặp tới khi đạt |
| [`content-outline`](.claude/skills/content-outline) | Dựng dàn ý bài viết chuẩn SEO |
| [`meta-writer`](.claude/skills/meta-writer) | Viết title + meta description |
| [`content-image`](.claude/skills/content-image) | Thiết kế ảnh bài viết (SVG→PNG): thumbnail, infographic, sơ đồ… |
| [`content-score-nganhnhakhoa`](.claude/skills/content-score-nganhnhakhoa) | Chấm điểm bài nha khoa theo checklist (thang 100) |
| [`onpage-check`](.claude/skills/onpage-check) | Soát SEO on-page kỹ thuật của một URL |
| [`keyword`](.claude/skills/keyword) | Gom nhóm / phân loại keyword |

## Kết quả chạy

Output thật của một lần agent điều phối chạy trọn vòng (đề "mất răng số 6/7 — răng hàm nghiêng
vào trong", pipeline đạt **88,7/100**):

- Bài + ảnh: [`workspace/output/mat-rang-so-6-7-rang-ham-nghieng-vao-trong/`](workspace/output/mat-rang-so-6-7-rang-ham-nghieng-vao-trong)
  — bài `.md`, thumbnail, infographic cơ chế, bảng so sánh giải pháp, card số liệu (đủ PNG + SVG gốc).
- Log phiên chạy: [`workspace/conversations/`](workspace/conversations).

## Yêu cầu

- Python 3 cho vài script phụ trợ.
- `content-image` render SVG→PNG bằng Google Chrome (fallback `qlmanage` trên macOS).
