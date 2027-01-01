#!/usr/bin/env python3
"""Tạo bản web thử từ mã nguồn saigonicom.vn.

Cách dùng: python3 -I _ban-thu/tao-ban-thu.py <thư mục repo saigonicom-clone> <thư mục repo saigonicom-staging>

Bản thử khác web chính ở những điểm sau:
- Không có CNAME, tệp xác minh Search Console (googlee*.html) và sitemap.xml.
- Mọi trang có <meta name="robots" content="noindex, nofollow"> để Google không lập chỉ mục.
- Không tải GTM, GA4, Google Ads: không đếm lượt truy cập thật.
- Form không gửi đi đâu (không vào Google Sheet, không mở email), chỉ báo "bản thử".
- Dải chữ "BẢN THỬ" ở đầu mỗi trang.
- Link tuyệt đối https://saigonicom.vn/... trong thẻ <a> đổi thành link tương đối để bấm vẫn ở bản thử.
"""
import os, re, shutil, sys

src, dst = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
KEEP_IN_DST = {".git", "_ban-thu", "README.md", "robots.txt", "thiet-ke-trang-chu"}
SKIP_FROM_SRC = {".git", "CNAME", "sitemap.xml", "README.md", "robots.txt"}

# 1. Xóa bản cũ (trừ .git và thư mục công cụ), chép bản mới.
for name in os.listdir(dst):
    if name in KEEP_IN_DST:
        continue
    p = os.path.join(dst, name)
    shutil.rmtree(p) if os.path.isdir(p) and not os.path.islink(p) else os.remove(p)
for name in os.listdir(src):
    if name in SKIP_FROM_SRC or re.fullmatch(r"google[0-9a-f]+\.html", name):
        continue
    s, d = os.path.join(src, name), os.path.join(dst, name)
    shutil.copytree(s, d, symlinks=True) if os.path.isdir(s) else shutil.copy2(s, d)

NOINDEX = '<meta name="robots" content="noindex, nofollow">'
BANNER = ('<div id="sgc-ban-thu" style="position:fixed;left:0;right:0;bottom:0;z-index:2147483647;'
          'background:#b00020;color:#fff;font:600 13px/1.4 Arial,sans-serif;text-align:center;padding:4px 8px;'
          'pointer-events:none;opacity:.92">BẢN THỬ, không phải web chính saigonicom.vn. '
          'Form không gửi đi đâu.</div>')
GTM_BLOCK = re.compile(r"<!-- Google Tag Manager[^\n]*-->\s*<script async src=\"https://www\.googletagmanager\.com/gtm\.js\?id=[^\"]+\"></script>\s*<script>.*?</script>\s*", re.S)
GTM_ANY = re.compile(r"<script[^>]*googletagmanager\.com/gtm\.js[^>]*></script>\s*")
GTM_NOSCRIPT = re.compile(r"<noscript><iframe[^>]*googletagmanager\.com[^>]*></iframe></noscript>\s*")
ROBOTS = re.compile(r"[ \t]*<meta\s+name=[\"']robots[\"'][^>]*>\s*\n?", re.I)
ABS_A = re.compile(r"(<a\b[^>]*?\shref=\")https?://(?:www\.)?saigonicom\.vn/([^\"]*)\"")

pages = 0
for root, dirs, files in os.walk(dst):
    dirs[:] = [x for x in dirs if x not in (".git", "_ban-thu", "thiet-ke-trang-chu")]
    for f in files:
        if not f.endswith(".html"):
            continue
        p = os.path.join(root, f)
        html = open(p, encoding="utf-8").read()
        html = GTM_BLOCK.sub("", html)
        html = GTM_ANY.sub("", html)
        html = GTM_NOSCRIPT.sub("", html)
        html = ROBOTS.sub("", html)
        html, n = re.subn(r"<head>", "<head>\n" + NOINDEX, html, count=1)
        assert n == 1, "không thấy <head> trong " + p
        html = re.sub(r"(<body\b[^>]*>)", r"\1" + BANNER, html, count=1)
        rel = os.path.relpath(dst, root).replace(os.sep, "/")
        prefix = "" if rel == "." else rel + "/"
        html = ABS_A.sub(lambda m: m.group(1) + (prefix + m.group(2) if (prefix + m.group(2)) else "./") + '"', html)
        open(p, "w", encoding="utf-8").write(html)
        pages += 1

# 2. Tắt GA4 và form thật.
lt = os.path.join(dst, "assets", "lead-tracking.js")
js = open(lt, encoding="utf-8").read()
js2 = re.sub(r'ga4Id:\s*"[^"]*"', 'ga4Id: ""', js, count=1)
js2 = re.sub(r'adsId:\s*"[^"]*"', 'adsId: ""', js2, count=1)
js2 = re.sub(r'formEndpoint:\s*"[^"]*"', 'formEndpoint: "",\n  banThu: true', js2, count=1)
assert "banThu: true" in js2 and "G-ZZ" not in js2 and "AKfycb" not in js2
open(lt, "w", encoding="utf-8").write(js2)

sf = os.path.join(dst, "assets", "static-forms.js")
js = open(sf, encoding="utf-8").read()
anchor = '    if (typeof window.saigonicomTrackLead === "function") window.saigonicomTrackLead("form_submit");'
assert anchor in js
js = js.replace(anchor, '    if (cfg.banThu) {\n'
    '      showMessage(form, "Đây là BẢN THỬ: form hợp lệ nhưng không gửi đi đâu (không vào Google Sheet, không mở email).", true);\n'
    '      return;\n    }\n' + anchor, 1)
open(sf, "w", encoding="utf-8").write(js)
print("Đã xử lý", pages, "trang")

# 3. Trang thiết kế mới chỉ có trên bản thử: dựng lại sau khi chép (ghi đè bản chép từ web chính).
import runpy
for gen in ["tao-trang-da-nang.py"]:
    g = os.path.join(dst, "thiet-ke-trang-chu", "_nguon", gen)
    if os.path.exists(g):
        sys.argv = [g, dst]
        runpy.run_path(g, run_name="__main__")
