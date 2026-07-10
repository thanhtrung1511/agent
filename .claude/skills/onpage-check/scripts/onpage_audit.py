#!/usr/bin/env python3
"""
onpage_audit.py — Kiểm tra sức khỏe SEO on-page CƠ BẢN của một URL bất kỳ
(không giới hạn ngành nha khoa). Kết nối tới website ngoài qua HTTP để lấy HTML,
sau đó chấm PASS / WARN / FAIL theo các yếu tố on-page chuẩn.

Chỉ dùng thư viện chuẩn của Python.

Cách dùng:
    python3 onpage_audit.py <URL> [keyword]
"""
import sys, re, urllib.request, urllib.error
from html import unescape

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/120 Safari/537.36"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("latin-1", errors="ignore")


def first(pattern, html, flags=re.I):
    m = re.search(pattern, html, flags)
    return unescape(m.group(1)).strip() if m else ""


def tags(html, tag):
    out = []
    for m in re.finditer(rf"<{tag}[^>]*>(.*?)</{tag}>", html, re.S | re.I):
        t = unescape(re.sub(r"<[^>]+>", "", m.group(1)))
        t = re.sub(r"\s+", " ", t).strip()
        if t:
            out.append(t)
    return out


def check(label, status, detail):
    icon = {"PASS": "✅", "WARN": "⚠️ ", "FAIL": "❌"}[status]
    return status, f"{icon} {label}: {detail}"


def main():
    if len(sys.argv) < 2:
        print("Dùng: python3 onpage_audit.py <URL> [keyword]")
        sys.exit(1)
    url = sys.argv[1]
    kw = sys.argv[2].lower() if len(sys.argv) > 2 else None
    domain = re.sub(r"^https?://", "", url).split("/")[0].replace("www.", "")

    try:
        html = fetch(url)
    except Exception as e:
        print(f"❌ Không tải được trang: {e}")
        sys.exit(2)

    title = (tags(html, "title") or [""])[0]
    mdesc = first(r'<meta[^>]*name=["\']description["\'][^>]*content=["\']([^"\']*)', html)
    canonical = first(r'<link[^>]*rel=["\']canonical["\'][^>]*href=["\']([^"\']*)', html)
    robots = first(r'<meta[^>]*name=["\']robots["\'][^>]*content=["\']([^"\']*)', html)
    og = bool(re.search(r'property=["\']og:', html, re.I))
    viewport = bool(re.search(r'name=["\']viewport["\']', html, re.I))
    h1 = tags(html, "h1")
    h2 = tags(html, "h2")
    imgs = re.findall(r"<img[^>]*>", html, re.I)
    alt_ok = sum(1 for i in imgs if re.search(r'alt=["\'][^"\']+["\']', i, re.I))
    hrefs = re.findall(r'href=["\'](https?://[^"\']+)["\']', html, re.I)
    internal = len({h for h in hrefs if domain in h})
    external = len({h for h in hrefs if domain not in h})
    body = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S | re.I)
    words = len(unescape(re.sub(r"<[^>]+>", " ", body)).split())

    results = []
    # Title
    if not title:
        results.append(check("Title tag", "FAIL", "không có thẻ title"))
    elif 40 <= len(title) <= 65:
        results.append(check("Title tag", "PASS", f"{len(title)} ký tự"))
    else:
        results.append(check("Title tag", "WARN", f"{len(title)} ký tự (nên 50–60)"))
    # Meta desc
    if not mdesc:
        results.append(check("Meta description", "FAIL", "không có"))
    elif 120 <= len(mdesc) <= 165:
        results.append(check("Meta description", "PASS", f"{len(mdesc)} ký tự"))
    else:
        results.append(check("Meta description", "WARN", f"{len(mdesc)} ký tự (nên 140–160)"))
    # H1
    if len(h1) == 1:
        results.append(check("Thẻ H1", "PASS", f"1 H1: \"{h1[0][:50]}\""))
    elif len(h1) == 0:
        results.append(check("Thẻ H1", "FAIL", "không có H1"))
    else:
        results.append(check("Thẻ H1", "WARN", f"{len(h1)} thẻ H1 (nên chỉ 1)"))
    # H2
    results.append(check("Thẻ H2", "PASS" if h2 else "WARN", f"{len(h2)} thẻ H2"))
    # Keyword in title/H1
    if kw:
        int = kw in title.lower()
        inh1 = any(kw in x.lower() for x in h1)
        st = "PASS" if (int and inh1) else ("WARN" if (int or inh1) else "FAIL")
        results.append(check(f"Keyword '{kw}' trong Title/H1", st,
                             f"Title={'có' if int else 'không'}, H1={'có' if inh1 else 'không'}"))
    # Word count
    if words >= 600:
        results.append(check("Độ dài nội dung", "PASS", f"~{words} từ"))
    else:
        results.append(check("Độ dài nội dung", "WARN", f"~{words} từ (mỏng, nên ≥600)"))
    # ALT
    pct = alt_ok * 100 // max(1, len(imgs))
    st = "PASS" if pct >= 80 else ("WARN" if pct >= 40 else "FAIL")
    results.append(check("ALT ảnh", st, f"{alt_ok}/{len(imgs)} ảnh có ALT ({pct}%)"))
    # Links
    results.append(check("Internal / External link", "PASS" if internal else "WARN",
                         f"{internal} internal, {external} external"))
    # Canonical
    results.append(check("Canonical", "PASS" if canonical else "WARN",
                         canonical or "không có thẻ canonical"))
    # Robots
    if "noindex" in robots.lower():
        results.append(check("Meta robots", "FAIL", f"'{robots}' → trang bị chặn index!"))
    else:
        results.append(check("Meta robots", "PASS", robots or "index (mặc định)"))
    # Mobile + OG
    results.append(check("Viewport (mobile)", "PASS" if viewport else "WARN",
                         "có" if viewport else "thiếu meta viewport"))
    results.append(check("Open Graph (social)", "PASS" if og else "WARN",
                         "có og: tags" if og else "thiếu og: tags"))

    npass = sum(1 for s, _ in results if s == "PASS")
    nwarn = sum(1 for s, _ in results if s == "WARN")
    nfail = sum(1 for s, _ in results if s == "FAIL")

    print("=" * 60)
    print(f"ON-PAGE SEO AUDIT — {url}")
    print("=" * 60)
    for _, line in results:
        print(line)
    print("-" * 60)
    print(f"TỔNG: {npass} PASS | {nwarn} WARN | {nfail} FAIL  "
          f"(trên {len(results)} mục)")
    print("=" * 60)


if __name__ == "__main__":
    main()
