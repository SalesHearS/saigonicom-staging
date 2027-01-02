"""Tao 2 trang thiet ke thu: thiet-ke-trang-chu/a/ va /b/ trong repo ban thu.
Chay: python3 -I tao-trang.py <thu-muc-repo-ban-thu>"""
import os, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("nd", os.path.join(HERE, "noi-dung.py"))
nd = importlib.util.module_from_spec(spec); spec.loader.exec_module(nd)
from html import escape as e
icon, miss = nd.icon, nd.miss

OUT = os.path.join(sys.argv[1], "thiet-ke-trang-chu")
R = "../../"          # duong dan ve goc web tu /thiet-ke-trang-chu/a/
IMG = "../anh/"
FONTS = "../fonts/fonts.css"

def head(title, css, other):
    return f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(title)}</title>
<link rel="stylesheet" href="{FONTS}">
<link rel="icon" href="{R}wp-content/uploads/2026/12/logo-saigonicom.svg">
<style>{css}</style></head><body>
<div class="preview-note">Bản thiết kế thử, chưa phải web chính. Form không gửi đi đâu. <a href="../{other[0]}/">Xem {other[1]}</a></div>
"""

def nav_html(cls):
    items = []
    for label, url, subs in nd.NAV:
        sub = "".join(f'<li><a href="{R}{u}">{e(t)}</a></li>' for t, u in subs)
        items.append(f'<li class="has-sub"><a href="{R}{url}">{e(label)}</a><ul class="sub">{sub}</ul></li>')
    items.append(f'<li><a href="{R}tin-tuc/">Tin tức</a></li>')
    return f'<nav class="{cls}" aria-label="Menu chính"><ul>{"".join(items)}</ul></nav>'

def header(cls_extra=""):
    return f"""<header class="site-head {cls_extra}"><div class="wrap head-row">
<a class="logo" href="{R}"><img src="{R}wp-content/uploads/2026/12/logo-saigonicom.svg" alt="SAIGONICOM" width="180" height="50"></a>
{nav_html("main-nav")}
<a class="head-phone" href="{nd.TEL}">{icon("phone")}<span><small>Hotline, Zalo</small><b>{nd.PHONE}</b></span></a>
<details class="mnav"><summary aria-label="Mở menu">{icon("menu")}</summary>
{nav_html("mnav-list")}
<ul class="mnav-top">{"".join(f'<li><a href="{R}{u}">{t}</a></li>' for t,u in nd.TOP_LINKS)}</ul></details>
</div></header>"""

def sticky_bar():
    return f"""<div class="mbar" role="navigation" aria-label="Liên hệ nhanh">
<a class="mbar-zalo" href="{nd.ZALO}">{icon("chat")}Nhắn Zalo</a>
<a class="mbar-call" href="{nd.TEL}">{icon("phone")}Gọi ngay</a></div>"""

def price_value(p):
    if p["price"]:
        return f'<span class="from">từ</span> <b>{p["price"]}</b><span class="unit">{p["unit"]}</span>'
    return miss(p.get("hint", "giá từ"))

def lead_form(btn_cls):
    opts = "".join(f"<option>{e(p['name'])}</option>" for p in nd.PRICES)
    return f"""<form class="lead" onsubmit="event.preventDefault();this.querySelector('.ok').hidden=false">
<label>Họ tên<input name="ten" autocomplete="name" placeholder="Nguyễn Văn A"></label>
<label>Số điện thoại hoặc Zalo<input name="sdt" inputmode="tel" autocomplete="tel" placeholder="09xx xxx xxx" required></label>
<label>Cần tư vấn<select name="nhucau"><option value="">Chọn dịch vụ (không bắt buộc)</option>{opts}</select></label>
<button class="{btn_cls}" type="submit">Nhờ chuyên viên gọi lại</button>
<p class="ok" hidden>Bản thử: form chưa gửi đi đâu.</p>
<p class="form-hint">Chỉ cần số điện thoại. Chuyên viên gọi lại {miss("trong bao lâu")}.</p></form>"""

def footer(cls=""):
    cols = ""
    for label, url, subs in nd.NAV:
        cols += f'<div><h3><a href="{R}{url}">{e(label)}</a></h3><ul>' + "".join(f'<li><a href="{R}{u}">{e(t)}</a></li>' for t, u in subs[:8]) + "</ul></div>"
    offices = "".join(f"<li><b>Văn phòng {n}</b><br>{a}{'<br>'+t if t else ''}</li>" for n, a, t in nd.OFFICES)
    return f"""<footer class="site-foot {cls}"><div class="wrap">
<div class="foot-top">
<div class="foot-co"><img src="{R}wp-content/uploads/2026/12/logo-saigonicom-trang.svg" alt="SAIGONICOM" width="170" height="47">
<p><b>CÔNG TY TNHH SAIGONICOM</b><br>Mã số thuế: 0316898615<br>Trụ sở: 45 Thạch Thị Thanh, Phường Tân Định, TP.HCM</p>
<p><a href="{nd.TEL}">{nd.PHONE}</a> Hotline, Zalo, chăm sóc khách hàng<br><a href="mailto:{nd.EMAIL}">{nd.EMAIL}</a><br><a href="mailto:{nd.EMAIL2}">{nd.EMAIL2}</a><br><a href="{nd.FB}">Facebook SAIGONICOM</a></p>
<ul class="foot-links">{"".join(f'<li><a href="{R}{u}">{t}</a></li>' for t,u in [("Trang chủ","")]+nd.TOP_LINKS+[("Chính sách bảo mật","chinh-sach-bao-mat/")])}</ul></div>
<div class="foot-cols">{cols}</div></div>
<h3 class="foot-h">Hệ thống văn phòng</h3><ul class="foot-offices">{offices}</ul>
<p class="copy">© 2026 <b>SAIGONICOM</b>. Bảo lưu mọi quyền.</p></div></footer>"""

def news_list():
    return "".join(f'<li><a href="{R}{u}">{e(t)}</a><time>{nd.NEWS_DATE}</time></li>' for t, u in nd.NEWS)

COMMON_CSS = """
*,*::before,*::after{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font-family:'Be Vietnam Pro',system-ui,sans-serif;font-size:17px;line-height:1.6;color:var(--ink);background:var(--bg)}
img{max-width:100%;height:auto;display:block}a{color:inherit}
.wrap{max-width:1200px;margin:0 auto;padding:0 32px}
.ic{width:22px;height:22px;flex:none}
mark.miss{background:#FFF3B0;color:#6B4E00;padding:0 .25em;border-radius:3px;font-weight:500;font-size:.92em}
.preview-note{background:#1F2328;color:#fff;font-size:13px;text-align:center;padding:6px 12px}
.preview-note a{color:#FFC89A}
.site-head{position:sticky;top:0;z-index:50;background:var(--head-bg);border-bottom:1px solid var(--line)}
.head-row{display:flex;align-items:center;gap:24px;height:76px}
.logo img{height:46px;width:auto}
.main-nav{flex:1}.main-nav>ul{display:flex;gap:4px;list-style:none;margin:0;padding:0;justify-content:center}
.main-nav>ul>li{position:relative}
.main-nav>ul>li>a{display:block;padding:10px 12px;text-decoration:none;font-size:16px;font-weight:500;white-space:nowrap;border-radius:6px}
.main-nav>ul>li>a:hover{color:var(--accent-text)}
.main-nav .sub{display:none;position:absolute;left:0;top:100%;min-width:320px;max-height:70vh;overflow:auto;background:#fff;border:1px solid var(--line);border-radius:8px;box-shadow:0 12px 32px rgba(0,0,0,.1);list-style:none;margin:0;padding:8px}
.main-nav li:hover>.sub,.main-nav li:focus-within>.sub{display:block}
.main-nav .sub a{display:block;padding:8px 12px;font-size:15px;text-decoration:none;border-radius:6px;color:var(--ink)}
.main-nav .sub a:hover{background:var(--soft)}
.head-phone{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--accent-text)}
.head-phone small{display:block;font-size:12px;color:var(--muted);line-height:1.2}.head-phone b{font-size:18px;line-height:1.2;white-space:nowrap}
.mnav{display:none}
.mbar{display:none}
.mbar.off{transform:translateY(110%)}.mbar{transition:transform .2s}
.lead{display:grid;gap:14px}
.lead label{display:grid;gap:6px;font-size:15px;font-weight:500}
.lead input,.lead select{font:inherit;font-size:16px;padding:12px 14px;border:1px solid #C9CDD2;border-radius:8px;background:#fff;color:var(--ink);width:100%}
.lead input:focus,.lead select:focus{outline:2px solid var(--accent);outline-offset:1px}
.form-hint{margin:0;font-size:14px;color:var(--muted)}.ok{margin:0;color:#1B7F3B;font-weight:500}
.site-foot{background:var(--foot-bg);color:#E9E3DD;font-size:15px;padding:56px 0 96px}
.site-foot a{color:#fff;text-decoration:none}.site-foot a:hover{text-decoration:underline}
.foot-top{display:grid;grid-template-columns:320px 1fr;gap:48px}
.foot-co img{height:44px;width:auto;margin-bottom:16px}
.foot-links{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:6px 16px}
.foot-cols{display:grid;grid-template-columns:repeat(5,1fr);gap:24px}
.foot-cols h3,.foot-h{font-size:15px;margin:0 0 10px;color:#fff}
.foot-cols ul{list-style:none;margin:0;padding:0;display:grid;gap:6px;font-size:14px}
.foot-cols li a{color:#D9D1CA}
.foot-h{margin-top:40px}
.foot-offices{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(3,1fr);gap:16px 32px;font-size:14px;line-height:1.55}
.copy{margin:32px 0 0;font-size:13px;color:#B9AFA6}
@media (max-width:1180px){.main-nav,.head-phone small{display:none}
 .mnav{display:block;margin-left:4px}.mnav summary{list-style:none;cursor:pointer;padding:10px;border-radius:8px}
 .mnav summary::-webkit-details-marker{display:none}
 .mnav[open]>nav,.mnav[open]>.mnav-top{display:block}
 .mnav-list,.mnav-top{display:none;position:absolute;left:0;right:0;background:#fff}
 .mnav-list{top:76px;max-height:calc(100vh - 140px);overflow:auto;border-top:1px solid var(--line);padding:8px 24px 0}
 .mnav-list ul{list-style:none;margin:0;padding:0}
 .mnav-list>ul>li>a{display:block;padding:12px 0;font-weight:600;text-decoration:none;border-bottom:1px solid var(--line)}
 .mnav-list .sub{list-style:none;padding:4px 0 8px 12px}.mnav-list .sub a{display:block;padding:6px 0;font-size:15px;text-decoration:none;color:var(--muted)}
 .mnav-top{display:none!important}
 .head-phone{margin-left:auto}}
@media (max-width:760px){
 body{font-size:16px}.wrap{padding:0 20px}
 .head-row{height:64px;gap:12px}.logo img{height:38px}.head-phone b{font-size:15px}.head-phone .ic{display:none}
 .mnav-list{top:64px}
 .mbar{display:grid;grid-template-columns:1.2fr 1fr;gap:8px;position:fixed;left:0;right:0;bottom:0;z-index:60;padding:8px 12px calc(8px + env(safe-area-inset-bottom));background:#fff;border-top:1px solid var(--line);box-shadow:0 -4px 16px rgba(0,0,0,.06)}
 .mbar a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:48px;border-radius:10px;font-weight:600;font-size:16px;text-decoration:none}
 .mbar-zalo{background:var(--btn);color:#fff}.mbar-call{border:1.5px solid var(--ink);color:var(--ink)}
 .foot-top{grid-template-columns:1fr;gap:32px}.foot-cols{grid-template-columns:1fr 1fr}.foot-offices{grid-template-columns:1fr}
 .site-foot{padding-bottom:110px}}
"""

# ------------------------------------------------------------------ HUONG A
CSS_A = """
:root{--ink:#1F2328;--muted:#59636E;--line:#E3E6EA;--bg:#fff;--soft:#F5F6F7;--accent:#E8620C;--accent-text:#B84A06;--btn:#C4500A;--head-bg:rgba(255,255,255,.97);--foot-bg:#23272C}
h1,h2,h3{line-height:1.25;letter-spacing:-.01em;margin:0}
.btn{display:inline-flex;align-items:center;gap:10px;min-height:52px;padding:0 26px;border-radius:8px;background:var(--btn);color:#fff;font-weight:600;font-size:17px;text-decoration:none;border:0;cursor:pointer;font-family:inherit}
.btn:hover{background:#A84408}
.link{font-weight:600;color:var(--ink);text-decoration:none;display:inline-flex;align-items:center;gap:8px;border-bottom:1.5px solid var(--line);padding-bottom:2px}
.link:hover{border-color:var(--ink)}
.eyebrow{font-size:14px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--accent-text);margin:0 0 14px}
section{padding:88px 0}
.sec-head{display:flex;justify-content:space-between;align-items:end;gap:32px;margin-bottom:40px}
.sec-head h2{font-size:34px;max-width:640px}
.sec-head p{margin:0;color:var(--muted);max-width:440px}
/* hero */
.hero{padding:56px 0 64px;border-bottom:1px solid var(--line)}
.hero-grid{display:grid;grid-template-columns:1.3fr .7fr;gap:56px;align-items:center}
.hero h1{font-size:46px;font-weight:700;margin-bottom:20px}
.hero h1 em{font-style:normal;color:var(--accent-text)}
.hero .lede{font-size:19px;color:var(--muted);margin:0 0 28px;max-width:560px}
.prices{display:grid;grid-template-columns:repeat(3,auto);justify-content:start;gap:0;margin:0 0 32px;padding:0;list-style:none;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.prices li{padding:14px 28px 14px 0;margin-right:28px;border-right:1px solid var(--line)}
.prices li:last-child{border-right:0;margin-right:0}
.prices small{display:block;font-size:14px;color:var(--muted)}
.prices b{font-size:22px}.prices span{font-size:15px;color:var(--muted)}
.cta-row{display:flex;align-items:center;gap:28px;flex-wrap:wrap}
.trust{display:flex;gap:8px 20px;flex-wrap:wrap;margin:28px 0 0;padding:0;list-style:none;font-size:15px;color:var(--muted)}
.trust li{display:flex;gap:8px;align-items:center}.trust .ic{width:18px;height:18px;color:#1B7F3B}
.hero-photo{position:relative;background:var(--soft);border-radius:4px;aspect-ratio:4/4.4;overflow:hidden}
.hero-photo::before{content:"";position:absolute;left:0;top:0;bottom:0;width:6px;background:var(--accent)}
.hero-photo img{position:absolute;bottom:0;left:50%;transform:translateX(-50%);height:96%;width:auto;max-width:none}
.hero-photo figcaption{position:absolute;left:24px;bottom:20px;background:#fff;padding:10px 14px;font-size:14px;border-radius:4px;box-shadow:0 4px 16px rgba(0,0,0,.08)}
.hero-photo figcaption b{display:block;font-size:15px}
/* bang gia */
.price-table{width:100%;border-collapse:collapse}
.price-table th{font-size:13px;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);text-align:left;font-weight:600;padding:0 16px 12px;border-bottom:1px solid var(--ink)}
.price-table td{padding:22px 16px;border-bottom:1px solid var(--line);vertical-align:top}
.price-table td:first-child{width:34%}
.svc{display:flex;gap:14px;align-items:flex-start;font-weight:600;font-size:18px;text-decoration:none}
.svc .ic{color:var(--accent-text);margin-top:3px}
.price-table .what{color:var(--muted);font-size:16px}
.price-table .val{white-space:nowrap;text-align:right;width:22%}
.val .from{font-size:14px;color:var(--muted)}.val b{font-size:22px}.val .unit{font-size:15px;color:var(--muted)}
.val small{display:block;font-size:13px;color:var(--muted);white-space:normal}
.price-table .go{text-align:right;width:60px}
.go a{display:inline-flex;width:40px;height:40px;align-items:center;justify-content:center;border:1px solid var(--line);border-radius:50%;color:var(--ink)}
.go a:hover{border-color:var(--ink)}
.note-small{font-size:14px;color:var(--muted);margin:16px 0 0}
/* quy trinh */
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:32px;list-style:none;margin:0;padding:0;counter-reset:s}
.steps li{border-top:2px solid var(--ink);padding-top:20px;counter-increment:s}
.steps li::before{content:"0" counter(s);display:block;font-size:14px;font-weight:600;color:var(--accent-text);margin-bottom:10px}
.steps h3{font-size:19px;margin-bottom:8px}.steps p{margin:0;color:var(--muted);font-size:16px}
.proc-note{margin-top:32px;padding:16px 20px;background:var(--soft);font-size:15px;border-left:3px solid var(--accent)}
/* doi ngu */
.soft{background:var(--soft)}
.team-grid{display:grid;grid-template-columns:1.3fr .7fr;gap:56px;align-items:center}
.team-grid img{border-radius:4px}
.facts{list-style:none;margin:0;padding:0}
.facts li{padding:18px 0;border-bottom:1px solid var(--line);display:flex;gap:14px}
.facts li:first-child{padding-top:0}
.facts .ic{color:var(--accent-text);margin-top:2px}
.facts b{display:block;font-size:18px}
.facts span{color:var(--muted);font-size:16px}
/* y kien */
.quotes{display:grid;grid-template-columns:repeat(3,1fr);gap:40px}
.quotes blockquote{margin:0;padding-left:20px;border-left:2px solid var(--accent)}
.quotes p{margin:0 0 16px;font-size:16px}
.quotes cite{font-style:normal;font-size:15px;color:var(--muted)}.quotes cite b{color:var(--ink);display:block}
.q-note{font-size:14px;color:var(--muted);margin-top:24px}
/* van phong + form */
.two{display:grid;grid-template-columns:1fr 420px;gap:64px}
.off-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:0 40px}
.off-list li{padding:16px 0;border-bottom:1px solid var(--line);font-size:16px}
.off-list b{display:block}.off-list span{color:var(--muted);font-size:15px}
.form-box{border:1px solid var(--line);border-radius:8px;padding:28px}
.form-box h3{font-size:22px;margin-bottom:6px}.form-box>p{margin:0 0 20px;color:var(--muted)}
.btn-ghost{min-height:52px;border-radius:8px;border:1.5px solid var(--ink);background:#fff;color:var(--ink);font:inherit;font-weight:600;cursor:pointer}
/* tin tuc */
.news{list-style:none;margin:0;padding:0;columns:2;column-gap:48px}
.news li{break-inside:avoid;padding:14px 0;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;gap:16px}
.news a{text-decoration:none;font-weight:500}.news a:hover{color:var(--accent-text)}
.news time{font-size:14px;color:var(--muted);white-space:nowrap}
/* cta cuoi */
.end{padding:72px 0;text-align:center;border-top:1px solid var(--line)}
.end h2{font-size:34px;margin-bottom:12px}.end p{color:var(--muted);margin:0 0 28px}
.end .cta-row{justify-content:center}
@media (max-width:1180px){.hero h1{font-size:40px}.hero-grid{grid-template-columns:1fr 300px;gap:40px}}
@media (max-width:960px){.hero-grid,.team-grid,.two{grid-template-columns:1fr}.hero-photo{max-width:420px;aspect-ratio:1/1}
 .steps{grid-template-columns:1fr 1fr}.quotes{grid-template-columns:1fr}}
@media (max-width:760px){
 section{padding:56px 0}.hero{padding:28px 0 40px}
 .hero h1{font-size:30px}.hero .lede{font-size:17px;margin-bottom:20px}
 .prices{grid-template-columns:1fr;border:0}.prices li{border-right:0;border-bottom:1px solid var(--line);margin:0;padding:10px 0;display:flex;gap:12px;align-items:baseline}.prices li small{flex:1}.prices b{font-size:20px}
 .prices li small{display:inline}
 .cta-row{gap:16px}.cta-row .btn{width:100%;justify-content:center}
 .hero-photo{aspect-ratio:16/11;max-width:none;margin-top:8px}.hero-photo img{height:100%}.hero-grid{gap:28px}
 .sec-head{display:block;margin-bottom:24px}.sec-head h2{font-size:26px;margin-bottom:8px}
 .price-table thead{display:none}.price-table tr{display:grid;grid-template-columns:1fr auto;border-bottom:1px solid var(--line);padding:16px 0}
 .price-table td{border:0;padding:0}.price-table td:first-child{width:auto;grid-column:1/-1}
 .price-table .what{grid-column:1/-1;padding:6px 0 8px 36px;font-size:15px}
 .price-table .val{text-align:left;padding-left:36px;width:auto}.price-table .go{width:auto}
 .steps{grid-template-columns:1fr;gap:20px}
 .off-list{grid-template-columns:1fr}.news{columns:1}.news li{display:block}.news time{display:block}
 .end h2{font-size:26px}}
"""

def page_a():
    rows = ""
    for p in nd.PRICES:
        note = f'<small>{p["note"]}</small>'
        rows += f"""<tr><td><a class="svc" href="{R}{p['url']}">{icon(p['icon'])}{e(p['name'])}</a></td>
<td class="what">{e(p['what'])}</td><td class="val">{price_value(p)}{note}</td>
<td class="go"><a href="{R}{p['url']}" aria-label="Xem {e(p['name'])}">{icon('arrow')}</a></td></tr>"""
    steps = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in nd.STEPS)
    quotes = "".join(f"<blockquote><p>“{q}”</p><cite><b>{n}</b>{c}</cite></blockquote>" for q, n, c in nd.QUOTES)
    offs = "".join(f"<li><b>Văn phòng {n}</b>{a}<br><span>{t}</span></li>" for n, a, t in nd.OFFICES)
    body = f"""{header()}
<main>
<section class="hero"><div class="wrap hero-grid">
<div>
<p class="eyebrow">TP.HCM và Đà Nẵng</p>
<h1>Thành lập công ty, kế toán thuế và <em>văn phòng ảo</em> trọn gói</h1>
<p class="lede">Báo giá trọn gói trước khi làm, không phát sinh thêm. Chuyên viên soạn hồ sơ, nộp và nhận kết quả thay anh/chị.</p>
<ul class="prices">
<li><small>Thành lập công ty, gói A</small><b>900.000đ</b></li>
<li><small>Văn phòng ảo TP.HCM</small><b>390.000đ</b><span>/tháng</span></li>
<li><small>Văn phòng ảo Đà Nẵng</small><b>640.000đ</b><span>/tháng</span></li>
</ul>
<div class="cta-row"><a class="btn" href="{nd.ZALO}">{icon("chat")}Nhắn Zalo tư vấn</a>
<a class="link" href="{nd.TEL}">{icon("phone")}Gọi {nd.PHONE}</a></div>
<ul class="trust"><li>{icon("check")}Tư vấn miễn phí</li><li>{icon("check")}6 văn phòng tại TP.HCM và Đà Nẵng</li><li>{icon("check")}MST 0316898615</li></ul>
</div>
<figure class="hero-photo"><img src="{IMG}nguyet.webp" alt="Đoàn Thị Ánh Nguyệt, Giám đốc SAIGONICOM" width="700" height="1158" fetchpriority="high">
<figcaption><b>Đoàn Thị Ánh Nguyệt</b>Giám đốc SAIGONICOM</figcaption></figure>
</div></section>

<section id="bang-gia"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Bảng giá</p><h2>Giá niêm yết, biết trước khi gọi</h2></div>
<p>Giá chưa gồm VAT. Anh/chị nhận báo giá chi tiết trước khi làm, không phát sinh thêm.</p></div>
<table class="price-table"><thead><tr><th>Dịch vụ</th><th>Gồm</th><th style="text-align:right">Giá</th><th></th></tr></thead><tbody>{rows}</tbody></table>
</div></section>

<section class="soft"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Quy trình</p><h2>4 bước, làm việc qua Zalo là đủ</h2></div>
<p>Không cần hẹn khảo sát trước khi báo giá. Chuyên viên chỉ đến tận nơi khi anh/chị cần.</p></div>
<ol class="steps">{steps}</ol>
</div></section>

<section><div class="wrap team-grid">
<img src="{IMG}doi-ngu-toan-cong-ty.jpg" alt="Đội ngũ SAIGONICOM, ảnh chụp tháng 12/2026" width="1185" height="789" loading="lazy">
<div><p class="eyebrow">Đội ngũ</p><h2 style="font-size:32px;margin-bottom:24px">Người thật theo sát từng hồ sơ</h2>
<ul class="facts">
<li>{icon("users")}<div><b>Chuyên viên tư vấn, kế toán và pháp lý</b><span>Theo sát từ lúc báo giá đến khi bàn giao giấy tờ.</span></div></li>
<li>{icon("building")}<div><b>6 văn phòng</b><span>Bình Thạnh, Quận 1, Tân Phú, Tân Bình, Thủ Đức và Đà Nẵng.</span></div></li>
<li>{icon("shield")}<div><b>{miss("số năm hoạt động")}</b><span>{miss("số doanh nghiệp đã hỗ trợ")}</span></div></li>
</ul></div>
</div></section>

<section class="soft"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Khách hàng nói</p><h2>Ý kiến khách hàng</h2></div></div>
<div class="quotes">{quotes}</div>
</div></section>

<section><div class="wrap two">
<div><p class="eyebrow">Hệ thống văn phòng</p><h2 style="font-size:32px;margin-bottom:20px">Ghé trực tiếp hoặc dùng làm địa chỉ đặt trụ sở</h2>
<ul class="off-list">{offs}</ul></div>
<div class="form-box"><h3>Chưa tiện nhắn Zalo?</h3><p>Để lại số, chuyên viên gọi lại tư vấn miễn phí.</p>{lead_form("btn-ghost")}</div>
</div></section>

<section class="soft"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Tin tức</p><h2>Cập nhật thủ tục, thuế 2026</h2></div><a class="link" href="{R}tin-tuc/">Xem tất cả {icon("arrow")}</a></div>
<ul class="news">{news_list()}</ul>
</div></section>

<section class="end"><div class="wrap">
<h2>Cần báo giá cho trường hợp của anh/chị?</h2>
<p>Nhắn Zalo {nd.PHONE}, chuyên viên trả lời {miss("trong bao lâu, giờ làm việc")}.</p>
<div class="cta-row"><a class="btn" href="{nd.ZALO}">{icon("chat")}Nhắn Zalo tư vấn</a><a class="link" href="{nd.TEL}">{icon("phone")}Gọi {nd.PHONE}</a></div>
</div></section>
</main>
{footer()}
{sticky_bar()}
<script>(function(){{var b=document.querySelector('.mbar'),c=document.querySelector('.hero .cta-row');if(!b||!c||!('IntersectionObserver' in window))return;
new IntersectionObserver(function(e){{b.classList.toggle('off',e[0].isIntersecting)}}).observe(c)}})();</script>
</body></html>"""
    return head("Thiết kế A: tinh gọn | SAIGONICOM", COMMON_CSS + CSS_A, ("b", "thiết kế B")) + body

# ------------------------------------------------------------------ HUONG B
CSS_B = """
:root{--ink:#2A211B;--muted:#6B5B4F;--line:#E8DDD0;--bg:#FBF6EF;--soft:#F4EADF;--accent:#E8620C;--accent-text:#A94507;--btn:#C4500A;--head-bg:rgba(251,246,239,.97);--foot-bg:#3A2A20}
h1,h2,h3{font-family:'Lora',Georgia,serif;font-weight:600;line-height:1.2;margin:0}
.btn{display:inline-flex;align-items:center;gap:10px;min-height:54px;padding:0 28px;border-radius:999px;background:var(--btn);color:#fff;font-weight:600;font-size:17px;text-decoration:none;border:0;cursor:pointer;font-family:inherit;box-shadow:0 6px 18px rgba(196,80,10,.25)}
.btn:hover{background:#A84408}
.link{font-weight:600;color:var(--ink);text-decoration:underline;text-decoration-color:var(--accent);text-underline-offset:4px;display:inline-flex;gap:8px;align-items:center}
section{padding:96px 0}
.kicker{font-size:15px;color:var(--accent-text);font-weight:600;margin:0 0 12px}
/* hero */
.hero{padding:40px 0 72px}
.hero-grid{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.hero h1{font-size:44px;margin-bottom:20px}
.hero .lede{font-size:19px;color:var(--muted);margin:0 0 28px}
.hero-photo{position:relative}
.hero-photo img{border-radius:20px 20px 20px 120px;box-shadow:0 24px 48px rgba(58,42,32,.18)}
.hero-photo .tag{position:absolute;right:24px;bottom:-22px;background:#fff;border-radius:14px;padding:12px 18px;font-size:14px;box-shadow:0 10px 30px rgba(58,42,32,.14);max-width:300px}
.hero-photo .tag b{display:block;font-size:15px}
.menu-mini{list-style:none;margin:0 0 30px;padding:0;display:grid;gap:10px;max-width:460px}
.menu-mini li{display:flex;align-items:baseline;gap:10px;font-size:17px}
.menu-mini li::after{content:"";order:2;flex:1;border-bottom:2px dotted #CDB9A5;transform:translateY(-4px)}
.menu-mini span{order:1}.menu-mini b{order:3;white-space:nowrap}
.cta-row{display:flex;align-items:center;gap:24px;flex-wrap:wrap}
/* nguoi phu trach */
.people{background:#fff}
.people-grid{display:grid;grid-template-columns:380px 1fr;gap:64px;align-items:end}
.lead-person{position:relative;background:linear-gradient(#fff,#fff) padding-box;}
.lead-person .arch{background:var(--soft);border-radius:200px 200px 16px 16px;height:480px;position:relative;overflow:hidden}
.lead-person img{position:absolute;bottom:0;left:50%;transform:translateX(-50%);height:100%;width:auto;max-width:none}
.lead-person p{margin:16px 0 0;font-size:16px}.lead-person b{font-size:18px}
.people h2{font-size:38px;margin-bottom:16px}
.people .intro{color:var(--muted);margin:0 0 32px;max-width:560px}
.crew{display:grid;grid-template-columns:repeat(6,1fr);gap:16px;list-style:none;margin:0;padding:0}
.crew li{text-align:center;font-size:13px;color:var(--muted)}.crew-note{margin:14px 0 0;font-size:14px}
.crew .face{aspect-ratio:3/4;background:var(--soft);border-radius:999px 999px 12px 12px;overflow:hidden;position:relative;margin-bottom:8px}
.crew img{position:absolute;top:0;left:50%;transform:translateX(-50%);width:100%;height:auto;max-width:none}
.crew .tall img{width:160%;top:0}
/* gia kieu thuc don */
.menu-sec{background:var(--bg)}
.menu-grid{display:grid;grid-template-columns:1fr 1fr;gap:0 72px}
.menu-item{padding:24px 0;border-bottom:1px solid var(--line)}
.menu-item .line{display:flex;align-items:baseline;gap:12px}
.menu-item .line::after{content:"";order:2;flex:1;border-bottom:2px dotted #CDB9A5;transform:translateY(-5px)}
.menu-item h3{order:1;font-size:21px}.menu-item h3 a{text-decoration:none}
.menu-item .p{order:3;white-space:nowrap;font-size:16px}.menu-item .p b{font-size:21px;font-family:'Lora',serif}
.menu-item p{margin:6px 0 0;color:var(--muted);font-size:16px}
.menu-item small{color:var(--muted);font-size:14px}
.sec-title{font-size:38px;margin-bottom:12px}.sec-sub{color:var(--muted);margin:0 0 40px;max-width:620px}
/* quy trinh */
.proc{background:var(--soft)}
.proc-grid{display:grid;grid-template-columns:1fr 1fr;gap:64px;align-items:center}
.proc-grid img{border-radius:16px}
.timeline{list-style:none;margin:0;padding:0;counter-reset:s}
.timeline li{position:relative;padding:0 0 28px 64px;counter-increment:s}
.timeline li::before{content:counter(s);position:absolute;left:0;top:0;width:42px;height:42px;border-radius:50%;background:#fff;border:2px solid var(--accent);display:grid;place-items:center;font-family:'Lora',serif;font-weight:600;color:var(--accent-text)}
.timeline li:not(:last-child)::after{content:"";position:absolute;left:20px;top:46px;bottom:4px;width:2px;background:#E2CDB8}
.timeline h3{font-size:20px;margin-bottom:4px;padding-top:7px}.timeline p{margin:0;color:var(--muted)}
/* van phong */
.mosaic{display:grid;grid-template-columns:1.4fr 1fr 1fr;grid-template-rows:260px 260px;gap:14px}
.mosaic figure{margin:0;position:relative;overflow:hidden;border-radius:14px}
.mosaic figure:first-child{grid-row:1/3}
.mosaic img{width:100%;height:100%;object-fit:cover}
.mosaic figcaption{position:absolute;left:10px;bottom:10px;right:10px;background:rgba(255,255,255,.94);border-radius:10px;padding:8px 12px;font-size:13px;line-height:1.4}
.mosaic figcaption b{display:block;font-size:14px}
.off-more{margin-top:24px;display:grid;grid-template-columns:repeat(3,1fr);gap:12px 32px;list-style:none;padding:0;font-size:15px}
.off-more b{display:block}.off-more span{color:var(--muted);font-size:14px}
/* y kien */
.voice{background:#fff}
.voice-grid{display:grid;grid-template-columns:1.2fr 1fr;gap:56px}
.big-q{margin:0;font-family:'Lora',serif;font-size:26px;line-height:1.45}
.big-q::before{content:"“";display:block;font-size:80px;line-height:.6;color:var(--accent)}
.big-q cite{display:block;margin-top:18px;font-family:'Be Vietnam Pro',sans-serif;font-style:normal;font-size:16px;color:var(--muted)}
.big-q cite b{color:var(--ink)}
.small-q{margin:0 0 28px;padding:0 0 24px;border-bottom:1px solid var(--line)}
.small-q p{margin:0 0 10px}.small-q cite{font-style:normal;font-size:15px;color:var(--muted)}.small-q cite b{color:var(--ink)}
/* form + tin */
.duo{display:grid;grid-template-columns:1fr 1fr;gap:64px}
.card-form{background:#fff;border-radius:20px;padding:32px;box-shadow:0 10px 30px rgba(58,42,32,.08)}
.card-form h3{font-size:26px;margin-bottom:8px}.card-form>p{color:var(--muted);margin:0 0 20px}
.btn-soft{min-height:52px;border-radius:999px;border:1.5px solid var(--ink);background:transparent;color:var(--ink);font:inherit;font-weight:600;cursor:pointer}
.news{list-style:none;margin:0;padding:0}
.news li{padding:14px 0;border-bottom:1px solid var(--line)}
.news a{text-decoration:none;font-weight:500;display:block}.news a:hover{color:var(--accent-text)}
.news time{font-size:14px;color:var(--muted)}
.end{text-align:center;padding:80px 0;background:var(--soft)}
.end h2{font-size:38px;margin-bottom:12px}.end p{color:var(--muted);margin:0 0 28px}.end .cta-row{justify-content:center}
@media (max-width:1180px){.hero h1{font-size:40px}.crew{grid-template-columns:repeat(3,1fr)}}
@media (max-width:960px){.hero-grid,.people-grid,.proc-grid,.voice-grid,.duo,.menu-grid{grid-template-columns:1fr}
 .hero-photo{order:-1}.lead-person{max-width:360px}.mosaic{grid-template-columns:1fr 1fr;grid-template-rows:auto}.mosaic figure{aspect-ratio:4/3}.mosaic figure:first-child{grid-row:auto;grid-column:1/-1}
 .off-more{grid-template-columns:1fr 1fr}}
@media (max-width:760px){
 section{padding:56px 0}.hero{padding:16px 0 48px}
 .hero h1{font-size:30px}.hero .lede{font-size:17px}
 .hero-photo img{border-radius:14px 14px 14px 48px;aspect-ratio:16/9;object-fit:cover;width:100%}.hero-photo .tag{display:none}.kicker{font-size:14px}
 .cta-row .btn{width:100%;justify-content:center}
 .people h2,.sec-title,.end h2{font-size:28px}.lead-person .arch{height:380px}
 .crew{grid-template-columns:repeat(3,1fr)}
 .mosaic{grid-template-columns:1fr}.off-more{grid-template-columns:1fr}
 .big-q{font-size:21px}}
"""

def page_b():
    menu = ""
    for p in nd.PRICES:
        val = f'<span class="p">từ <b>{p["price"]}</b>{p["unit"]}</span>' if p["price"] else f'<span class="p">{miss(p.get("hint", "giá từ"))}</span>'
        menu += f"""<div class="menu-item"><div class="line"><h3><a href="{R}{p['url']}">{e(p['name'])}</a></h3>{val}</div>
<p>{e(p['what'])}</p><small>{p['note']}</small></div>"""
    steps = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in nd.STEPS)
    crew = "".join(f'<li><div class="face{" tall" if k.startswith("c7") else ""}"><img src="{IMG}{k}.webp" alt="Chuyên viên SAIGONICOM" loading="lazy"></div></li>' for k in ["ctv1", "c7750", "ctv3", "c7788", "ctv2", "c7590"])
    q0, q1, q2 = nd.QUOTES
    pics = [("vp-binh-thanh.jpg", "Văn phòng Bình Thạnh", "490A Điện Biên Phủ, Phường Thạnh Mỹ Tây"),
            ("le-tan.jpg", "Quầy lễ tân", miss("chi nhánh nào")),
            ("vp-da-nang.jpg", "Văn phòng Đà Nẵng", "111 Lý Tự Trọng, Phường Hải Châu"),
            ("vp-tan-binh.jpg", "Văn phòng Tân Bình", "182 Cộng Hòa, Phường Bảy Hiền"),
            ("phong-cho.jpg", "Phòng chờ", miss("chi nhánh nào"))]
    mosaic = "".join(f'<figure><img src="{IMG}{f}" alt="{e(t)}" loading="lazy"><figcaption><b>{t}</b>{c}</figcaption></figure>' for f, t, c in pics)
    offs = "".join(f"<li><b>Văn phòng {n}</b>{a}<br><span>{t}</span></li>" for n, a, t in nd.OFFICES)
    body = f"""{header()}
<main>
<section class="hero"><div class="wrap hero-grid">
<div>
<p class="kicker">Thành lập công ty · Kế toán thuế · Văn phòng ảo</p>
<h1>Đội ngũ SAIGONICOM lo giấy tờ doanh nghiệp cho anh/chị</h1>
<p class="lede">Tại TP.HCM và Đà Nẵng. Báo giá trọn gói trước khi làm, không phát sinh thêm.</p>
<ul class="menu-mini"><li><span>Thành lập công ty</span><b>từ 900.000đ</b></li>
<li><span>Văn phòng ảo TP.HCM</span><b>từ 390.000đ/tháng</b></li>
<li><span>Văn phòng ảo Đà Nẵng</span><b>từ 640.000đ/tháng</b></li></ul>
<div class="cta-row"><a class="btn" href="{nd.ZALO}">{icon("chat")}Nhắn Zalo cho chúng tôi</a>
<a class="link" href="{nd.TEL}">{icon("phone")}Gọi {nd.PHONE}</a></div>
</div>
<figure class="hero-photo" style="margin:0"><img src="{IMG}doi-ngu-cat.jpg" alt="Đội ngũ SAIGONICOM, ảnh chụp tháng 12/2026" width="1042" height="624" fetchpriority="high">
<figcaption class="tag"><b>Đội ngũ SAIGONICOM</b>Ảnh chụp tháng 12/2026</figcaption></figure>
</div></section>

<section class="people"><div class="wrap people-grid">
<figure class="lead-person" style="margin:0"><div class="arch"><img src="{IMG}nguyet.webp" alt="Đoàn Thị Ánh Nguyệt, Giám đốc SAIGONICOM" loading="lazy"></div>
<p><b>Đoàn Thị Ánh Nguyệt</b> · Giám đốc<br>Zalo, hotline {nd.PHONE}</p></figure>
<div><p class="kicker">Người làm hồ sơ cho anh/chị</p>
<h2>Anh/chị nói chuyện với người thật, không phải tổng đài</h2>
<p class="intro">Chuyên viên tư vấn, kế toán và pháp lý theo sát từng hồ sơ, từ lúc báo giá đến khi bàn giao giấy tờ.</p>
<ul class="crew">{crew}</ul><p class="crew-note">{miss("tên và vai trò từng người, nếu muốn ghi dưới ảnh")}</p></div>
</div></section>

<section class="menu-sec"><div class="wrap">
<h2 class="sec-title">Bảng giá rõ ràng</h2>
<p class="sec-sub">Giá chưa gồm VAT. Anh/chị nhận báo giá chi tiết trước khi làm, không phát sinh thêm.</p>
<div class="menu-grid">{menu}</div>
</div></section>

<section class="proc"><div class="wrap proc-grid">
<div><h2 class="sec-title">Làm việc qua Zalo là đủ</h2>
<p class="sec-sub">Không cần hẹn khảo sát trước khi báo giá. Chuyên viên chỉ đến tận nơi khi anh/chị cần.</p>
<ol class="timeline">{steps}</ol></div>
<img src="{IMG}le-tan.jpg" alt="Quầy lễ tân SAIGONICOM" loading="lazy" width="1400" height="933">
</div></section>

<section><div class="wrap">
<h2 class="sec-title">Văn phòng thật, ảnh chụp thật</h2>
<p class="sec-sub">6 văn phòng tại TP.HCM và Đà Nẵng. Anh/chị có thể ghé trực tiếp hoặc dùng làm địa chỉ đặt trụ sở.</p>
<div class="mosaic">{mosaic}</div>
<ul class="off-more">{offs}</ul>
</div></section>

<section class="voice"><div class="wrap voice-grid">
<blockquote class="big-q">{q0[0]}<cite><b>{q0[1]}</b>, {q0[2]}</cite></blockquote>
<div>{"".join(f'<blockquote class="small-q"><p>“{q}”</p><cite><b>{n}</b>, {c}</cite></blockquote>' for q,n,c in (q1,q2))}</div>
</div></section>

<section><div class="wrap duo">
<div class="card-form"><h3>Chưa tiện nhắn Zalo?</h3><p>Để lại số, chuyên viên gọi lại tư vấn miễn phí.</p>{lead_form("btn-soft")}</div>
<div><h2 class="sec-title" style="font-size:30px">Tin tức, thủ tục mới</h2><ul class="news">{news_list()}</ul>
<p><a class="link" href="{R}tin-tuc/">Xem tất cả tin tức</a></p></div>
</div></section>

<section class="end"><div class="wrap">
<h2>Kể cho chúng tôi nghe việc anh/chị cần làm</h2>
<p>Nhắn Zalo {nd.PHONE}, chuyên viên trả lời {miss("trong bao lâu, giờ làm việc")}.</p>
<div class="cta-row"><a class="btn" href="{nd.ZALO}">{icon("chat")}Nhắn Zalo cho chúng tôi</a><a class="link" href="{nd.TEL}">{icon("phone")}Gọi {nd.PHONE}</a></div>
</div></section>
</main>
{footer()}
{sticky_bar()}
<script>(function(){{var b=document.querySelector('.mbar'),c=document.querySelector('.hero .cta-row');if(!b||!c||!('IntersectionObserver' in window))return;
new IntersectionObserver(function(e){{b.classList.toggle('off',e[0].isIntersecting)}}).observe(c)}})();</script>
</body></html>"""
    return head("Thiết kế B: ấm áp, đội ngũ thật | SAIGONICOM", COMMON_CSS + CSS_B, ("a", "thiết kế A")) + body

for name, fn in (("a", page_a), ("b", page_b)):
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(fn())
print("ok")
