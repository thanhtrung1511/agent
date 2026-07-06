#!/usr/bin/env python3
"""Render an SVG file to a crisp PNG at an exact pixel size.

Tại sao cần script này: trình duyệt/CMS cần ảnh PNG/JPG, không nhận SVG cho
ảnh đại diện. Chrome headless render chữ sắc nét, hỗ trợ web font (Google Fonts)
và đầy đủ CSS/gradient — nên đây là đường chính. Nếu máy không có Chrome thì
rơi về qlmanage (Quick Look có sẵn trên macOS) để vẫn ra được ảnh.

Cách dùng:
    python3 render.py input.svg output.png            # scale 2x (retina, mặc định)
    python3 render.py input.svg output.png --scale 1  # xuất đúng kích thước gốc
    python3 render.py in.svg out.png --bg white        # nền trắng (hợp JPG/OG image)

Kích thước ảnh lấy từ viewBox của SVG (hoặc width/height). Output = W*scale × H*scale.
"""
import os
import re
import sys
import time
import shutil
import signal
import argparse
import tempfile
import subprocess

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Google Chrome Canary.app/Contents/MacOS/Google Chrome Canary",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    shutil.which("google-chrome") or "",
    shutil.which("chromium") or "",
    shutil.which("chromium-browser") or "",
]

# Font hỗ trợ tiếng Việt tốt: Be Vietnam Pro (body) + Montserrat (heading).
FONT_LINK = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?'
    'family=Be+Vietnam+Pro:wght@400;500;600;700;800&'
    'family=Montserrat:wght@600;700;800;900&display=swap" rel="stylesheet">'
)


def get_dims(svg):
    m = re.search(
        r'viewBox\s*=\s*["\']\s*[-\d.]+\s+[-\d.]+\s+([\d.]+)\s+([\d.]+)', svg)
    if m:
        return float(m.group(1)), float(m.group(2))
    w = re.search(r'\bwidth\s*=\s*["\']([\d.]+)', svg)
    h = re.search(r'\bheight\s*=\s*["\']([\d.]+)', svg)
    if w and h:
        return float(w.group(1)), float(h.group(1))
    return 1200.0, 630.0


def find_chrome():
    for c in CHROME_CANDIDATES:
        if c and os.path.exists(c):
            return c
    return None


def _spawn_and_watch(cmd, out, cap=45):
    """Chạy Chrome rồi canh file ảnh.

    Chrome headless trên macOS thường GHI ảnh xong nhưng KHÔNG tự thoát —
    nếu ngồi đợi tiến trình exit sẽ treo cả phút. Nên: thấy file ảnh xuất
    hiện là kill ngay. Trả về True nếu ra ảnh trong 'cap' giây.
    """
    if os.path.exists(out):
        os.remove(out)
    p = subprocess.Popen(cmd, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, start_new_session=True)
    deadline = time.time() + cap
    try:
        while time.time() < deadline:
            if os.path.exists(out) and os.path.getsize(out) > 0:
                time.sleep(0.25)  # đợi ghi xong hẳn
                return True
            if p.poll() is not None:  # Chrome tự thoát
                return os.path.exists(out) and os.path.getsize(out) > 0
            time.sleep(0.3)
        return os.path.exists(out) and os.path.getsize(out) > 0
    finally:
        if p.poll() is None:
            try:
                os.killpg(os.getpgid(p.pid), signal.SIGKILL)
            except Exception:  # noqa
                p.kill()


def render_chrome(svg, out, scale, bg):
    chrome = find_chrome()
    if not chrome:
        return False, "Chrome không tìm thấy"
    w, h = get_dims(svg)
    iw, ih = int(round(w)), int(round(h))
    # Ép <svg> lấp đầy đúng khung để screenshot không bị lệch.
    svg2 = re.sub(
        r'<svg\b',
        '<svg style="display:block;width:%dpx;height:%dpx" ' % (iw, ih),
        svg, count=1)
    page_bg = "transparent" if bg in (None, "transparent") else bg

    def build_html(with_fonts):
        head = FONT_LINK if with_fonts else ""
        return (
            '<!doctype html><html><head><meta charset="utf-8">' + head +
            '<style>*{margin:0;padding:0;box-sizing:border-box}'
            'html,body{background:%s}</style></head><body>%s</body></html>'
            % (page_bg, svg2))

    with tempfile.TemporaryDirectory() as td:
        def make_cmd(html, flag):
            hp = os.path.join(td, "in.html")
            with open(hp, "w", encoding="utf-8") as f:
                f.write(html)
            cmd = [chrome, flag, "--disable-gpu", "--hide-scrollbars",
                   "--no-sandbox", "--no-first-run", "--no-default-browser-check",
                   "--user-data-dir=" + os.path.join(td, "prof"),
                   "--force-device-scale-factor=%s" % scale,
                   "--window-size=%d,%d" % (iw, ih),
                   "--virtual-time-budget=6000",
                   "--screenshot=%s" % out, "file://" + hp]
            if bg in (None, "transparent"):
                cmd.insert(2, "--default-background-color=00000000")
            return cmd

        # Ưu tiên có web font (đẹp). Nếu mạng chậm/offline làm treo → thử lại
        # KHÔNG font (dùng font hệ thống, vẫn có dấu tiếng Việt), rất nhanh.
        # Chrome mới dùng --headless=new; bản cũ dùng --headless.
        attempts = [
            (build_html(True), "--headless=new", 40, "chrome + web font"),
            (build_html(False), "--headless=new", 25, "chrome (font hệ thống)"),
            (build_html(False), "--headless", 25, "chrome (font hệ thống)"),
        ]
        for html, flag, cap, label in attempts:
            try:
                if _spawn_and_watch(make_cmd(html, flag), out, cap):
                    return True, label
            except Exception as e:  # noqa
                last = str(e)
                continue
    return False, "Chrome chạy nhưng không tạo được ảnh"


def render_qlmanage(svg_path, out, scale):
    if not shutil.which("qlmanage"):
        return False, "qlmanage không có"
    with open(svg_path, "r", encoding="utf-8") as f:
        w, _ = get_dims(f.read())
    px = int(round(w * scale))
    with tempfile.TemporaryDirectory() as td:
        try:
            subprocess.run(
                ["qlmanage", "-t", "-s", str(px), "-o", td, svg_path],
                capture_output=True, text=True, timeout=90)
        except Exception as e:  # noqa
            return False, "qlmanage lỗi: %s" % e
        made = os.path.join(td, os.path.basename(svg_path) + ".png")
        if os.path.exists(made):
            shutil.move(made, out)
            return True, "qlmanage (fallback — không có web font/nền trong suốt)"
    return False, "qlmanage không tạo được ảnh"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("svg")
    ap.add_argument("out")
    ap.add_argument("--scale", default="2",
                    help="Bội số độ phân giải (2 = retina, mặc định)")
    ap.add_argument("--bg", default="transparent",
                    help="Màu nền: transparent (mặc định) hoặc white/#hex")
    a = ap.parse_args()

    if not os.path.exists(a.svg):
        sys.exit("Không thấy file SVG: " + a.svg)
    with open(a.svg, "r", encoding="utf-8") as f:
        svg = f.read()
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)

    ok, how = render_chrome(svg, a.out, a.scale, a.bg)
    if not ok:
        ok, how = render_qlmanage(a.svg, a.out, a.scale)
    if not ok:
        sys.exit("Render thất bại: " + how)

    w, h = get_dims(svg)
    print("✓ %s  (%d×%d @%sx = %d×%d px, %s)" % (
        a.out, int(w), int(h), a.scale,
        int(w) * int(float(a.scale)), int(h) * int(float(a.scale)), how))


if __name__ == "__main__":
    main()
