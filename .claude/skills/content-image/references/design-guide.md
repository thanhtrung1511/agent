# Design Guide — Ảnh cho bài viết SEO

Tài liệu này chứa: kích thước chuẩn, bảng màu, thang chữ, và **mẫu SVG copy-paste** cho từng
loại ảnh. Đọc phần bạn cần rồi tùy biến chữ/màu — không cần dựng lại từ số 0.

Nguyên tắc chung để ảnh trông "pro":
- **Chữ là chữ thật** (`<text>`), không bẻ thành ảnh — sắc nét ở mọi kích thước, đọc được, nhẹ.
- **Ít chữ, to, thoáng.** Thumbnail chỉ nên có 4–9 từ. Đừng nhồi.
- **1 màu nhấn duy nhất** cho mỗi ảnh; còn lại là nền trung tính + trắng. Nhiều màu = rối, nghiệp dư.
- **Lề an toàn:** chừa padding ≥ 6% mỗi cạnh, chữ quan trọng không sát mép (mạng xã hội hay bo góc/cắt).
- **Tương phản đủ:** chữ trên nền tối phải sáng, trên nền sáng phải đậm. Ngành y tế = sạch, tin cậy, không lòe loẹt.

---

## 1. Kích thước chuẩn (viewBox)

| Mục đích | viewBox | Ghi chú |
|---|---|---|
| Thumbnail / ảnh đại diện / OG image | `0 0 1200 630` | Chuẩn Facebook/Zalo/Google. Dùng cái này cho featured image. |
| Ảnh ngang chèn trong bài | `0 0 1200 675` (16:9) | Ảnh minh họa, diagram, ảnh mở đầu mục. |
| Infographic dọc (Pinterest/mobile) | `0 0 1080 1350` (4:5) | Nhồi nhiều bước/số liệu theo chiều dọc. |
| Ảnh vuông (feed/mạng xã hội) | `0 0 1080 1080` | Callout, quote, 1 con số nổi bật. |

Xuất PNG: `python3 scripts/render.py file.svg out.png` (mặc định 2x = nét gấp đôi).
Ảnh đại diện muốn nền trắng chắc ăn thì thêm `--bg white`.

---

## 2. Bảng màu (theme)

Mặc định dùng theme **"Medical Teal"** — sạch, đáng tin, hợp nha khoa/y tế. Nếu user cho màu
thương hiệu thì thay `--accent` bằng màu đó.

```
Medical Teal (mặc định, nha khoa/y tế)
  --ink      #0F2E3D   (chữ đậm / nền tối)
  --accent   #0FB6A6   (màu nhấn: nút, gạch chân, icon)
  --accent2  #0A7C8A   (nhấn phụ, gradient)
  --soft     #E8F6F5   (nền card nhạt)
  --paper    #F7FAFB   (nền tổng)
  --muted    #5B7683   (chữ phụ)

Trust Blue (y tế/tài chính/công nghệ)
  --ink #10233F  --accent #2F6BFF  --accent2 #1B44B8  --soft #EAF0FF  --paper #F5F8FF  --muted #5B6B85

Warm Care (thú cưng/mẹ & bé/đời sống)
  --ink #3A2A22  --accent #FF7A45  --accent2 #E0532A  --soft #FFF0E8  --paper #FFF8F4  --muted #8A6F62

Fresh Green (sức khỏe/dinh dưỡng/thiên nhiên)
  --ink #14311F  --accent #2FB56B  --accent2 #1C864C  --soft #E7F7EE  --paper #F4FBF6  --muted #5A7364
```

Gradient nhấn thường dùng: từ `--accent` → `--accent2` (chéo 135°).

---

## 3. Thang chữ & font

Font: **Montserrat** (heading/số to) + **Be Vietnam Pro** (chữ thường, hỗ trợ dấu tiếng Việt tốt).
Script render đã tự nạp 2 font này từ Google Fonts. Trong SVG cứ khai báo:

```
font-family: 'Montserrat','Be Vietnam Pro',system-ui,sans-serif;   /* tiêu đề, số */
font-family: 'Be Vietnam Pro',system-ui,sans-serif;                /* chữ thường, nhãn */
```

Cỡ chữ gợi ý (trên khung 1200 rộng):
- Tiêu đề thumbnail: 62–84px, `font-weight:800`, `line-height` ~1.1 (giãn dòng thủ công bằng nhiều `<tspan x=".." dy="1.15em">`).
- Nhãn/eyebrow (dòng nhỏ phía trên tiêu đề): 24–28px, `font-weight:700`, `letter-spacing:2px`, viết HOA.
- Body/mô tả: 26–32px, `font-weight:500`.
- Số liệu nổi bật: 90–160px, `font-weight:900`.

Tiếng Việt xuống dòng: tự chia cụm theo nghĩa, mỗi dòng ≤ ~22 ký tự cho tiêu đề lớn.

---

## 4. Defs dùng lại (dán vào `<defs>`)

```xml
<defs>
  <linearGradient id="accent" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#0FB6A6"/><stop offset="1" stop-color="#0A7C8A"/>
  </linearGradient>
  <linearGradient id="dark" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#0F2E3D"/><stop offset="1" stop-color="#0A3A44"/>
  </linearGradient>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
    <feDropShadow dx="0" dy="10" stdDeviation="18" flood-color="#0F2E3D" flood-opacity="0.18"/>
  </filter>
</defs>
```

---

## 5. Mẫu A — Thumbnail / ảnh đại diện (1200×630)

Bố cục: dải nhấn bên trái, eyebrow → tiêu đề lớn → 1 dòng phụ, chip thương hiệu góc dưới, khối trang trí góc phải.

```xml
<svg viewBox="0 0 1200 630" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0FB6A6"/><stop offset="1" stop-color="#0A7C8A"/>
    </linearGradient>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="10" stdDeviation="18" flood-color="#0F2E3D" flood-opacity="0.18"/>
    </filter>
  </defs>
  <rect width="1200" height="630" fill="#F7FAFB"/>
  <!-- khối trang trí góc phải -->
  <circle cx="1120" cy="90" r="220" fill="#E8F6F5"/>
  <circle cx="1150" cy="560" r="140" fill="#E8F6F5"/>
  <!-- dải nhấn trái -->
  <rect x="0" y="0" width="14" height="630" fill="url(#accent)"/>
  <!-- eyebrow -->
  <text x="80" y="150" font-family="'Be Vietnam Pro',sans-serif" font-size="26"
        font-weight="700" letter-spacing="3" fill="#0FB6A6">NHA KHOA · KIẾN THỨC</text>
  <!-- tiêu đề (mỗi dòng 1 tspan) -->
  <text x="78" y="250" font-family="'Montserrat','Be Vietnam Pro',sans-serif"
        font-size="76" font-weight="800" fill="#0F2E3D">
    <tspan x="78" dy="0">Hô xương hàm có</tspan>
    <tspan x="78" dy="1.12em">niềng răng được không?</tspan>
  </text>
  <!-- dòng phụ -->
  <text x="80" y="470" font-family="'Be Vietnam Pro',sans-serif" font-size="30"
        font-weight="500" fill="#5B7683">Bác sĩ chỉnh nha giải đáp theo từng mức độ</text>
  <!-- chip thương hiệu -->
  <g filter="url(#shadow)">
    <rect x="80" y="520" width="300" height="64" rx="32" fill="#0F2E3D"/>
  </g>
  <circle cx="116" cy="552" r="16" fill="#0FB6A6"/>
  <text x="146" y="561" font-family="'Montserrat',sans-serif" font-size="26"
        font-weight="700" fill="#FFFFFF">TÊN PHÒNG KHÁM</text>
</svg>
```

Biến thể **nền tối** (chữ trắng nổi hơn, hợp bài "cảnh báo/quan trọng"): đổi `#F7FAFB`→`url(#dark)`,
tiêu đề `fill="#FFFFFF"`, dòng phụ `fill="#BFE9E4"`, khối tròn trang trí dùng `fill="#12414E"`.

---

## 6. Mẫu B — Bảng so sánh (1200×675)

Dùng cho "hô do răng vs hô do xương", "niềng vs bọc sứ"... 2 cột, header màu nhấn.

```xml
<svg viewBox="0 0 1200 675" xmlns="http://www.w3.org/2000/svg">
  <rect width="1200" height="675" fill="#F7FAFB"/>
  <text x="600" y="80" text-anchor="middle" font-family="'Montserrat',sans-serif"
        font-size="46" font-weight="800" fill="#0F2E3D">Hô do răng vs Hô do xương hàm</text>
  <!-- 2 thẻ cột -->
  <g>
    <rect x="70" y="130" width="510" height="480" rx="24" fill="#FFFFFF" stroke="#E2ECEF"/>
    <rect x="70" y="130" width="510" height="86" rx="24" fill="#0FB6A6"/>
    <rect x="70" y="180" width="510" height="36" fill="#0FB6A6"/>
    <text x="325" y="185" text-anchor="middle" font-family="'Montserrat',sans-serif"
          font-size="34" font-weight="800" fill="#FFFFFF">HÔ DO RĂNG</text>
  </g>
  <g>
    <rect x="620" y="130" width="510" height="480" rx="24" fill="#FFFFFF" stroke="#E2ECEF"/>
    <rect x="620" y="130" width="510" height="86" rx="24" fill="#0F2E3D"/>
    <rect x="620" y="180" width="510" height="36" fill="#0F2E3D"/>
    <text x="875" y="185" text-anchor="middle" font-family="'Montserrat',sans-serif"
          font-size="34" font-weight="800" fill="#FFFFFF">HÔ DO XƯƠNG HÀM</text>
  </g>
  <!-- các dòng nội dung: lặp lại, mỗi dòng cách 84px -->
  <g font-family="'Be Vietnam Pro',sans-serif" font-size="27" fill="#0F2E3D">
    <text x="105" y="285">• Răng cửa chìa ra trước</text>
    <text x="655" y="285">• Cả khối hàm nhô ra</text>
    <text x="105" y="369">• Xương hàm bình thường</text>
    <text x="655" y="369">• Sai lệch nền xương</text>
    <text x="105" y="453">• Niềng răng xử lý tốt</text>
    <text x="655" y="453">• Nặng cần phẫu thuật hàm</text>
    <text x="105" y="537">• Chi phí thấp hơn</text>
    <text x="655" y="537">• Điều trị phức tạp hơn</text>
  </g>
</svg>
```

---

## 7. Mẫu C — Sơ đồ quy trình / các bước (1200×675)

Dãy bước đánh số, mũi tên nối. Dùng cho "quy trình niềng 5 bước", "các bước chăm sóc"...

```xml
<svg viewBox="0 0 1200 675" xmlns="http://www.w3.org/2000/svg">
  <rect width="1200" height="675" fill="#0F2E3D"/>
  <text x="600" y="90" text-anchor="middle" font-family="'Montserrat',sans-serif"
        font-size="44" font-weight="800" fill="#FFFFFF">Quy trình niềng răng hô</text>
  <!-- 1 bước = 1 group; nhân bản và dịch x. Ở đây 4 bước, cách nhau 280px -->
  <g font-family="'Be Vietnam Pro',sans-serif">
    <!-- bước 1 -->
    <circle cx="180" cy="330" r="70" fill="#0FB6A6"/>
    <text x="180" y="352" text-anchor="middle" font-family="'Montserrat',sans-serif"
          font-size="60" font-weight="900" fill="#0F2E3D">1</text>
    <text x="180" y="450" text-anchor="middle" font-size="26" font-weight="700" fill="#FFFFFF">Khám &amp; chụp phim</text>
    <text x="180" y="486" text-anchor="middle" font-size="22" fill="#9FC7CC">Đánh giá xương/răng</text>
    <!-- bước 2 -->
    <circle cx="460" cy="330" r="70" fill="#0FB6A6"/>
    <text x="460" y="352" text-anchor="middle" font-family="'Montserrat',sans-serif"
          font-size="60" font-weight="900" fill="#0F2E3D">2</text>
    <text x="460" y="450" text-anchor="middle" font-size="26" font-weight="700" fill="#FFFFFF">Lên phác đồ</text>
    <text x="460" y="486" text-anchor="middle" font-size="22" fill="#9FC7CC">Chọn khí cụ</text>
    <!-- bước 3 -->
    <circle cx="740" cy="330" r="70" fill="#0FB6A6"/>
    <text x="740" y="352" text-anchor="middle" font-family="'Montserrat',sans-serif"
          font-size="60" font-weight="900" fill="#0F2E3D">3</text>
    <text x="740" y="450" text-anchor="middle" font-size="26" font-weight="700" fill="#FFFFFF">Gắn mắc cài</text>
    <text x="740" y="486" text-anchor="middle" font-size="22" fill="#9FC7CC">Tái khám định kỳ</text>
    <!-- bước 4 -->
    <circle cx="1020" cy="330" r="70" fill="#0FB6A6"/>
    <text x="1020" y="352" text-anchor="middle" font-family="'Montserrat',sans-serif"
          font-size="60" font-weight="900" fill="#0F2E3D">4</text>
    <text x="1020" y="450" text-anchor="middle" font-size="26" font-weight="700" fill="#FFFFFF">Tháo niềng</text>
    <text x="1020" y="486" text-anchor="middle" font-size="22" fill="#9FC7CC">Đeo hàm duy trì</text>
    <!-- mũi tên nối -->
    <g stroke="#0FB6A6" stroke-width="4" fill="none">
      <path d="M250 330 H390"/><path d="M530 330 H670"/><path d="M810 330 H950"/>
    </g>
  </g>
</svg>
```

---

## 8. Mẫu D — Card số liệu / callout (1080×1080 hoặc 1200×630)

Nổi bật 1 con số hoặc 1 thông điệp. Hợp chèn giữa bài để "nghỉ mắt".

```xml
<svg viewBox="0 0 1080 1080" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0FB6A6"/><stop offset="1" stop-color="#0A7C8A"/>
    </linearGradient>
  </defs>
  <rect width="1080" height="1080" fill="url(#accent)"/>
  <text x="540" y="360" text-anchor="middle" font-family="'Be Vietnam Pro',sans-serif"
        font-size="40" font-weight="600" fill="#DFFcf8">Thời gian niềng răng hô trung bình</text>
  <text x="540" y="620" text-anchor="middle" font-family="'Montserrat',sans-serif"
        font-size="240" font-weight="900" fill="#FFFFFF">18–24</text>
  <text x="540" y="720" text-anchor="middle" font-family="'Montserrat',sans-serif"
        font-size="64" font-weight="800" fill="#FFFFFF">tháng</text>
  <text x="540" y="880" text-anchor="middle" font-family="'Be Vietnam Pro',sans-serif"
        font-size="30" fill="#EAFBF9">*Tùy mức độ hô và độ tuổi điều trị</text>
</svg>
```

---

## 9. Mẫu E — Checklist / danh sách dấu hiệu (1200×675)

Danh sách có icon tick. Hợp "dấu hiệu cần đi khám", "khi nào cần phẫu thuật".

```xml
<svg viewBox="0 0 1200 675" xmlns="http://www.w3.org/2000/svg">
  <rect width="1200" height="675" fill="#F7FAFB"/>
  <rect x="0" y="0" width="1200" height="120" fill="#0F2E3D"/>
  <text x="80" y="78" font-family="'Montserrat',sans-serif" font-size="42"
        font-weight="800" fill="#FFFFFF">Dấu hiệu nên đi khám chỉnh nha</text>
  <!-- mỗi mục: 1 group, cách nhau 108px -->
  <g font-family="'Be Vietnam Pro',sans-serif" font-size="30" fill="#0F2E3D" font-weight="500">
    <g transform="translate(90,190)">
      <circle cx="26" cy="0" r="26" fill="#0FB6A6"/>
      <path d="M15 0 l8 9 l16 -18" stroke="#fff" stroke-width="5" fill="none"
            stroke-linecap="round" stroke-linejoin="round"/>
      <text x="76" y="10">Răng cửa hàm trên chìa rõ ra trước</text>
    </g>
    <g transform="translate(90,298)">
      <circle cx="26" cy="0" r="26" fill="#0FB6A6"/>
      <path d="M15 0 l8 9 l16 -18" stroke="#fff" stroke-width="5" fill="none"
            stroke-linecap="round" stroke-linejoin="round"/>
      <text x="76" y="10">Môi khó khép kín, phải cố mới ngậm được</text>
    </g>
    <g transform="translate(90,406)">
      <circle cx="26" cy="0" r="26" fill="#0FB6A6"/>
      <path d="M15 0 l8 9 l16 -18" stroke="#fff" stroke-width="5" fill="none"
            stroke-linecap="round" stroke-linejoin="round"/>
      <text x="76" y="10">Cằm lẹm, mặt nhìn nghiêng bị "gãy"</text>
    </g>
    <g transform="translate(90,514)">
      <circle cx="26" cy="0" r="26" fill="#0FB6A6"/>
      <path d="M15 0 l8 9 l16 -18" stroke="#fff" stroke-width="5" fill="none"
            stroke-linecap="round" stroke-linejoin="round"/>
      <text x="76" y="10">Khớp cắn lệch, nhai khó hoặc mỏi hàm</text>
    </g>
  </g>
</svg>
```

---

## 10. Lỗi hay gặp — tránh

- **Chữ tràn khung:** tiếng Việt dài hơn tiếng Anh ~30%. Ước lượng bề rộng ≈ số ký tự × cỡ chữ × 0.55; nếu vượt vùng an toàn, giảm cỡ hoặc tách dòng.
- **Emoji trong `<text>`:** Chrome render được nhưng dễ lệch/đen — hạn chế, ưu tiên icon vẽ bằng path.
- **Quá nhiều chi tiết trong 1 ảnh:** tách thành nhiều ảnh nhỏ, mỗi ảnh 1 ý.
- **Màu nhấp nhem:** đừng để chữ xám nhạt trên nền nhạt. Kiểm tra tương phản trước khi render.
- **Quên lề an toàn:** OG image bị nền tảng bo góc — đừng đặt chữ/logo sát mép.
