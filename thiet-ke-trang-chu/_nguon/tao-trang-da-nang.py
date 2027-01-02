"""Tao trang Van phong ao Da Nang kieu A (uu tien dien thoai) tren ban thu.
Chay: python3 -I thiet-ke-trang-chu/_nguon/tao-trang-da-nang.py <thu-muc-repo-ban-thu>
Ghi de: cho-thue-van-phong-gia-re/cho-thue-van-phong-ao-gia-re/van-phong-ao-da-nang/index.html
(cung URL voi web chinh). tao-ban-thu.py goi lai tep nay sau moi lan dung lai ban thu.
Ban thu: khong GTM, lead-tracking.js va static-forms.js cua ban thu da tat GA4 va form that."""
import os, sys, json, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("nd", os.path.join(HERE, "noi-dung.py"))
nd = importlib.util.module_from_spec(spec); spec.loader.exec_module(nd)
from html import escape as e

ROOT = sys.argv[1]
LIVE = "--web-that" in sys.argv[2:]   # ban cho web chinh (repo saigonicom-clone)
PATH = "cho-thue-van-phong-gia-re/cho-thue-van-phong-ao-gia-re/van-phong-ao-da-nang/"
URL = "https://saigonicom.vn/" + PATH
R = "../../../"
if LIVE:
    IMG = R + "wp-content/uploads/2027/01/van-phong-ao-da-nang/"
    DN = IMG
    FONTS = R + "assets/fonts/be-vietnam-pro/be-vietnam-pro.css"
else:
    IMG = R + "thiet-ke-trang-chu/anh/"
    DN = IMG + "dn/"
    FONTS = R + "thiet-ke-trang-chu/fonts/fonts.css"
GTM_HEAD = """<!-- Google Tag Manager GTM-TJK7LSLV (RIKY) -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM-TJK7LSLV');</script>
<!-- End Google Tag Manager -->
""" if LIVE else ""
GTM_BODY = '<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-TJK7LSLV" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>\n' if LIVE else ""
ROBOTS = "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" if LIVE else "noindex, nofollow"
NOTE = "" if LIVE else '<div class="preview-note">Bản thử, chưa phải web chính. Form không gửi đi đâu.</div>\n'

nd.ICONS["x"] = '<path d="M6.5 6.5l11 11M17.5 6.5l-11 11"/>'
nd.ICONS["mail"] = '<rect x="3.5" y="5.5" width="17" height="13" rx="1.5"/><path d="M4 7l8 6 8-6"/>'
nd.ICONS["alert"] = '<path d="M12 3.5l9 16H3z"/><path d="M12 10v4.5M12 17.2v.3"/>'
icon = nd.icon

TITLE = "Văn phòng ảo Đà Nẵng từ 640.000đ/tháng, 111 Lý Tự Trọng | SAIGONICOM"
DESC = ("Văn phòng ảo Đà Nẵng tại 111 Lý Tự Trọng, Hải Châu, chỉ từ 640.000đ/tháng (chưa VAT). "
        "Địa chỉ đặt trụ sở, mở chi nhánh, hợp đồng rõ ràng. Gọi 0912 442 348.")

INCLUDED = [
    ("building", "Địa chỉ đặt trụ sở tại 111 Lý Tự Trọng",
     "Dùng để đăng ký công ty, chi nhánh, văn phòng đại diện và in trên hóa đơn, danh thiếp."),
    ("file", "Hợp đồng thuê rõ ràng",
     "Kèm giấy tờ cần thiết để nộp hồ sơ đăng ký kinh doanh."),
    ("mail", "Nhận thư hộ",
     "Nhận thư, bưu phẩm và thông báo của cơ quan nhà nước gửi tới địa chỉ, báo lại cho anh/chị."),
    ("stamp", "Hỗ trợ hồ sơ pháp lý",
     "SAIGONICOM làm thủ tục thành lập công ty, mở chi nhánh hoặc đổi địa chỉ trụ sở về Đà Nẵng khi anh/chị cần."),
]
EXCLUDED = [
    ("Chỗ ngồi làm việc cố định", "Gói tại Đà Nẵng là dịch vụ địa chỉ. Anh/chị làm việc ở nơi của mình."),
]
FIT = [
    "Người mới thành lập công ty tại Đà Nẵng, làm việc tại nhà hoặc online, chưa cần mặt bằng.",
    "Doanh nghiệp ở TP.HCM, Hà Nội hoặc tỉnh khác muốn mở chi nhánh, văn phòng đại diện tại Đà Nẵng.",
    "Công ty muốn chuyển trụ sở về Đà Nẵng để thuận tiện giao dịch với khách hàng miền Trung.",
    "Doanh nghiệp ở khu vực Hội An, Quảng Nam cũ (nay thuộc TP Đà Nẵng) cần địa chỉ giao dịch tại trung tâm.",
]
NOT_FIT = [
    "Công ty có vốn đầu tư nước ngoài.",
    "Doanh nghiệp thuộc ngành nghề có điều kiện yêu cầu về giấy tờ pháp lý.",
    "Công ty còn vướng công nợ cũ tại SAIGONICOM.",
    "Người cần chỗ ngồi làm việc hằng ngày tại Đà Nẵng.",
]
STEPS = [
    ("Liên hệ", f"Nhắn Zalo, gọi <span class=\"nw\">{nd.PHONE}</span> hoặc để lại thông tin ở form cuối trang."),
    ("Nhận tư vấn và báo giá", "SAIGONICOM hỏi nhu cầu, kiểm tra ngành nghề và gửi báo giá."),
    ("Ký hợp đồng", "Hai bên ký hợp đồng thuê địa chỉ."),
    ("Làm hồ sơ", "Anh/chị tự nộp hồ sơ, hoặc để SAIGONICOM làm thủ tục đăng ký, đổi địa chỉ, mở chi nhánh."),
]
FAQ = [
    ("Giá thuê văn phòng ảo Đà Nẵng bao nhiêu?",
     "Giá niêm yết 800.000đ/tháng. SAIGONICOM đang giảm 20%, còn 640.000đ/tháng (chưa VAT), "
     "tương đương 8.448.000đ khi thanh toán một năm (đã VAT). Ưu đãi không áp dụng cho các trường hợp nêu ở mục "
     '<a href="#khong-ap-dung">Không áp dụng</a>.'),
    ("Địa chỉ ghi trên hồ sơ là gì?",
     "111 Lý Tự Trọng, Phường Hải Châu, TP Đà Nẵng. Trước khi sắp xếp đơn vị hành chính năm 2025, địa chỉ này ghi là "
     "111 Lý Tự Trọng, Phường Thanh Bình, Quận Hải Châu. Phường Thanh Bình được nhập vào phường Hải Châu theo "
     "Nghị quyết 1659/NQ-UBTVQH15."),
    ("Có chỗ ngồi làm việc không?",
     "Không. Gói tại Đà Nẵng là dịch vụ địa chỉ cùng các hỗ trợ nêu ở mục Gói gồm gì, chưa có chỗ ngồi làm việc."),
    ("Ngành nghề của tôi có dùng được địa chỉ này không?",
     "Một số ngành nghề có điều kiện cần địa điểm kinh doanh thực tế. SAIGONICOM kiểm tra ngành nghề của anh/chị trước khi báo giá."),
    ("Dùng căn hộ chung cư làm trụ sở được không?",
     "Không được dùng căn hộ chung cư để ở làm trụ sở công ty. Địa chỉ văn phòng ảo nên nằm trong tòa nhà có chức năng văn phòng."),
    ("Tôi ở TP.HCM, thuê văn phòng ảo Đà Nẵng được không?",
     "Được. Anh/chị làm việc với SAIGONICOM qua điện thoại, Zalo hoặc email."),
]
NEEDS = ["Thuê địa chỉ đăng ký công ty mới tại Đà Nẵng", "Mở chi nhánh, văn phòng đại diện tại Đà Nẵng",
         "Chuyển trụ sở công ty về Đà Nẵng", "Khác"]
GALLERY = [
    ("g-toa-nha.webp", 522, 392, "Tòa nhà 111 Lý Tự Trọng"),
    ("g-tang-tret.webp", 393, 295, "Tầng trệt tòa nhà"),
    ("g-phong-hop-2.webp", 522, 392, "Phòng họp"),
    ("g-phong-hop-3.webp", 523, 392, "Phòng họp nhìn ra phố"),
]
MAP = "https://www.google.com/maps?q=111+L%C3%BD+T%E1%BB%B1+Tr%E1%BB%8Dng%2C+H%E1%BA%A3i+Ch%C3%A2u%2C+%C4%90%C3%A0+N%E1%BA%B5ng"
CREW = ["ctv1", "c7750", "ctv3", "c7788", "ctv2", "c7590"]
NAV = [("Thành lập công ty tại Đà Nẵng", "dich-vu-thanh-lap-cong-ty-tai-da-nang/"),
       ("Kế toán thuế tại Đà Nẵng", "dich-vu-ke-toan-thue-tai-da-nang/"),
       ("Văn phòng ảo TP.HCM", "cho-thue-van-phong-gia-re/cho-thue-van-phong-ao-gia-re/")]

SCHEMA = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebPage", "@id": URL, "url": URL, "name": "Văn phòng ảo Đà Nẵng, thuê địa chỉ đăng ký kinh doanh",
     "description": DESC, "inLanguage": "vi"},
    {"@type": "Service", "name": "Văn phòng ảo Đà Nẵng", "serviceType": "Cho thuê văn phòng ảo, địa chỉ đăng ký kinh doanh",
     "areaServed": {"@type": "City", "name": "Đà Nẵng"},
     "offers": {"@type": "Offer", "price": "640000", "priceCurrency": "VND",
                "description": "640.000đ/tháng chưa VAT, giá niêm yết 800.000đ/tháng; thanh toán năm 8.448.000đ đã VAT"},
     "availableChannel": {"@type": "ServiceChannel", "serviceLocation": {"@type": "Place",
        "address": {"@type": "PostalAddress", "streetAddress": "111 Lý Tự Trọng, Phường Hải Châu",
                    "addressLocality": "Đà Nẵng", "addressCountry": "VN"},
        "description": "Địa chỉ cũ: 111 Lý Tự Trọng, Phường Thanh Bình, Quận Hải Châu, TP Đà Nẵng", "hasMap": MAP}},
     "provider": {"@type": "ProfessionalService", "@id": "https://saigonicom.vn/#localbusiness", "name": "Saigonicom",
                  "telephone": "+84912442348", "url": "https://saigonicom.vn/"}},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": "https://saigonicom.vn/"},
        {"@type": "ListItem", "position": 2, "name": "Cho thuê văn phòng", "item": "https://saigonicom.vn/cho-thue-van-phong-gia-re/"},
        {"@type": "ListItem", "position": 3, "name": "Văn phòng ảo", "item": "https://saigonicom.vn/cho-thue-van-phong-gia-re/cho-thue-van-phong-ao-gia-re/"},
        {"@type": "ListItem", "position": 4, "name": "Văn phòng ảo Đà Nẵng"}]}]}

CSS = """
:root{--ink:#1F2328;--muted:#59636E;--line:#E3E6EA;--soft:#F5F6F7;--accent:#E8620C;--accent-text:#B84A06;--btn:#C4500A;--warn:#8A5A00;--warn-bg:#FFF7E6}
*,*::before,*::after{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-padding-top:72px}
body{margin:0;font-family:'Be Vietnam Pro',system-ui,sans-serif;font-size:16px;line-height:1.6;color:var(--ink);background:#fff}
img{max-width:100%;height:auto;display:block}a{color:inherit}.nw{white-space:nowrap}
h1,h2,h3{line-height:1.25;letter-spacing:-.01em;margin:0}
.wrap{max-width:1120px;margin:0 auto;padding:0 16px}
.ic{width:22px;height:22px;flex:none}
.preview-note{background:#1F2328;color:#fff;font-size:12px;line-height:1.3;text-align:center;padding:4px 8px}
/* dau trang */
.head{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.97);border-bottom:1px solid var(--line)}
.head-row{display:flex;align-items:center;gap:16px;height:56px}
.logo img{height:34px;width:auto}
.nav{display:none}
.head-phone{display:none}
.mnav{margin-left:auto}
.mnav summary{list-style:none;cursor:pointer;padding:8px;border-radius:8px;display:flex}
.mnav summary::-webkit-details-marker{display:none}
.mnav ul{position:absolute;left:0;right:0;top:56px;background:#fff;border-bottom:1px solid var(--line);box-shadow:0 12px 24px rgba(0,0,0,.08);list-style:none;margin:0;padding:4px 16px 12px}
.mnav li a{display:block;padding:12px 0;text-decoration:none;font-weight:500;border-bottom:1px solid var(--line)}
.mnav li:last-child a{border-bottom:0}
/* man hinh dau */
.hero{padding:14px 0 28px}
.hero h1{font-size:28px;font-weight:700}
.hero .addr{display:flex;gap:6px;align-items:center;margin:4px 0 12px;font-size:17px;font-weight:500;color:var(--muted)}
.hero .addr .ic{width:18px;height:18px;color:var(--accent-text)}
.hero-photo{margin:0 0 14px;position:relative}
.hero-photo img{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:6px}
.hero-photo figcaption{position:absolute;left:8px;bottom:8px;background:rgba(255,255,255,.94);font-size:13px;line-height:1.3;padding:4px 8px;border-radius:4px}
.price{display:grid;grid-template-columns:1.25fr 1fr;border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin:0 0 16px}
.price>div{padding:10px 0}
.price .yr{padding-left:12px;border-left:1px solid var(--line)}
.price .big{font-size:26px;font-weight:700;line-height:1.15;color:var(--ink);white-space:nowrap}
.price .big small{font-size:14px;font-weight:500;color:var(--muted)}
.price .mid{font-size:19px;font-weight:700;line-height:1.25;display:block;white-space:nowrap}
.price .meta{display:block;font-size:14px;line-height:1.4;color:var(--muted)}
.price s{color:var(--muted)}
.price .tag{display:inline-block;font-size:13px;font-weight:600;color:var(--accent-text);background:#FDEBDD;border-radius:4px;padding:0 6px;margin-left:4px}
.ctas{display:grid;gap:10px}
.btn{display:flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 24px;border-radius:8px;background:var(--btn);color:#fff;font-weight:600;font-size:17px;text-decoration:none;border:0;cursor:pointer;font-family:inherit}
.btn:hover{background:#A84408}
.btn2{display:flex;align-items:center;justify-content:center;gap:10px;min-height:48px;padding:0 20px;border-radius:8px;border:1.5px solid var(--ink);color:var(--ink);font-weight:600;font-size:16px;text-decoration:none;background:#fff}
.btn2:hover{background:var(--soft)}
.lede{display:none}
/* khoi chung */
section{padding:44px 0;border-top:1px solid var(--line)}
.sec-title{font-size:24px;margin-bottom:6px}
.sec-sub{margin:0 0 20px;color:var(--muted)}
.soft{background:var(--soft)}
/* goi gom gi */
.inc{display:grid;gap:24px}
.inc h3{font-size:15px;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);margin-bottom:6px}
.items{list-style:none;margin:0;padding:0}
.items li{display:flex;gap:12px;padding:14px 0;border-bottom:1px solid var(--line)}
.items li:last-child{border-bottom:0}
.items .ic{color:var(--accent-text);margin-top:2px}
.items b{display:block;font-size:17px}.items span{color:var(--muted)}
.items.no .ic{color:var(--warn)}
/* anh va ban do */
.gal{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:0}
.gal figure{margin:0}
.gal img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:4px}
.gal figcaption{font-size:14px;color:var(--muted);margin-top:4px;line-height:1.35}
.map{margin-top:20px}
.map iframe{display:block;width:100%;height:280px;border:0;border-radius:6px;background:var(--soft)}
.map p{margin:10px 0 0}.map p b{display:block}
.map .old{color:var(--muted);font-size:15px}
/* ai phu hop */
.fit{display:grid;gap:16px}
.box{border:1px solid var(--line);border-radius:8px;padding:18px 18px 8px}
.box h3{font-size:19px;display:flex;gap:10px;align-items:center;margin-bottom:6px}
.box ul{list-style:none;margin:0;padding:0}
.box li{display:flex;gap:10px;padding:10px 0;border-top:1px solid var(--line)}
.box li .ic{width:20px;height:20px;margin-top:3px}
.box.yes h3 .ic,.box.yes li .ic{color:#1B7F3B}
.box.no{border-color:#E9CF9B;background:var(--warn-bg)}
.box.no h3 .ic,.box.no li .ic{color:var(--warn)}
.box.no li{border-top-color:#F0DDB6}
/* quy trinh */
.steps{list-style:none;margin:0;padding:0;counter-reset:s;display:grid;gap:18px}
.steps li{border-top:2px solid var(--ink);padding-top:14px;counter-increment:s}
.steps li::before{content:"0" counter(s);display:block;font-size:14px;font-weight:600;color:var(--accent-text);margin-bottom:4px}
.steps h3{font-size:18px;margin-bottom:4px}.steps p{margin:0;color:var(--muted)}
/* doi ngu */
.team{display:grid;gap:24px}
.lead-person{margin:0;display:grid;grid-template-columns:120px 1fr;gap:16px;align-items:end}
.lead-person .arch{background:#EDEEF0;border-radius:200px 200px 10px 10px;height:160px;position:relative;overflow:hidden}
.lead-person img{position:absolute;bottom:0;left:50%;transform:translateX(-50%);height:100%;width:auto;max-width:none}
.lead-person figcaption b{display:block;font-size:18px}
.lead-person figcaption>span{display:block;color:var(--muted)}
.lead-person figcaption a{font-weight:600;color:var(--accent-text);text-decoration:none}
.team p.intro{margin:0 0 16px;color:var(--muted)}
.crew{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;list-style:none;margin:0;padding:0}
.crew .face{aspect-ratio:3/4;background:#EDEEF0;border-radius:999px 999px 8px 8px;overflow:hidden;position:relative}
.crew img{position:absolute;inset:0;width:100%;height:100%;max-width:none;object-fit:cover;object-position:50% 0}
.crew .tall img{object-position:50% 8%}
/* hoi dap */
.faq details{border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;list-style:none;padding:16px 36px 16px 0;font-weight:600;font-size:17px;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";position:absolute;right:4px;top:12px;font-size:24px;font-weight:400;color:var(--muted)}
.faq details[open] summary::after{content:"\\2212"}
.faq details p{margin:0 0 16px;color:#3A4048}
.faq a{color:var(--accent-text)}
/* form */
.form-wrap{display:grid;gap:20px}
.lead{display:grid;gap:14px}
.lead label{display:grid;gap:6px;font-size:15px;font-weight:500}
.lead input,.lead select{font:inherit;font-size:16px;padding:12px 14px;border:1px solid #C9CDD2;border-radius:8px;background:#fff;color:var(--ink);width:100%}
.lead input:focus,.lead select:focus{outline:2px solid var(--accent);outline-offset:1px}
.lead .btn{width:100%}
.form-hint{margin:0;font-size:15px;color:var(--muted)}
.form-side p{margin:0 0 8px}
.form-side a{font-weight:600;color:var(--accent-text);text-decoration:none}
/* chan trang */
.foot{background:#23272C;color:#D9D4CF;font-size:15px;padding:32px 0 96px}
.foot a{color:#fff;text-decoration:none}.foot a:hover{text-decoration:underline}
.foot img{height:38px;width:auto;margin-bottom:12px}
.foot p{margin:0 0 10px}.foot .copy{font-size:14px;color:#A9A29B;margin-top:16px}
/* thanh duoi */
.mbar{display:grid;grid-template-columns:1.25fr 1fr;gap:8px;position:fixed;left:0;right:0;bottom:0;z-index:60;padding:8px 12px calc(8px + env(safe-area-inset-bottom));background:#fff;border-top:1px solid var(--line);box-shadow:0 -4px 16px rgba(0,0,0,.06);transition:transform .2s}
.mbar a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:48px;border-radius:10px;font-weight:600;font-size:16px;text-decoration:none}
.mbar .z{background:var(--btn);color:#fff}.mbar .c{border:1.5px solid var(--ink);color:var(--ink)}
.mbar.off{transform:translateY(110%)}
/* may tinh */
@media (min-width:760px){
 .wrap{padding:0 32px}
 section{padding:72px 0}.sec-title{font-size:32px}.sec-sub{font-size:17px;margin-bottom:32px}
 .inc{grid-template-columns:1.6fr 1fr;gap:48px}
 .gal{grid-template-columns:repeat(4,1fr);gap:12px}
 .map{display:grid;grid-template-columns:1.6fr 1fr;gap:32px;align-items:center;margin-top:24px}
 .map iframe{height:320px}
 .fit{grid-template-columns:1.2fr 1fr;gap:24px;align-items:start}
 .steps{grid-template-columns:repeat(4,1fr);gap:28px}
 .team{grid-template-columns:340px 1fr;gap:56px;align-items:center}
 .lead-person{grid-template-columns:1fr;gap:14px}
 .lead-person .arch{height:400px}
 .form-wrap{grid-template-columns:1fr 440px;gap:64px;align-items:start}
 .form-box{border:1px solid var(--line);border-radius:8px;padding:28px}
 .mbar{display:none}
 .foot{padding-bottom:40px}.foot .wrap{display:grid;grid-template-columns:1fr 1fr 1fr;gap:32px}
}
@media (min-width:1000px){
 .head-row{height:72px;gap:28px}.logo img{height:44px}
 .mnav{display:none}
 .nav{display:flex;gap:4px;flex:1;justify-content:center;list-style:none;margin:0;padding:0}
 .nav a{display:block;padding:8px 12px;text-decoration:none;font-weight:500;border-radius:6px;white-space:nowrap}
 .nav a:hover{color:var(--accent-text)}
 .head-phone{display:flex;align-items:center;gap:8px;text-decoration:none;font-weight:700;font-size:18px;color:var(--accent-text);white-space:nowrap}
 .hero{padding:56px 0 72px}
 .hero-grid{display:grid;grid-template-columns:1.15fr .85fr;gap:56px;align-items:center}
 .hero h1{font-size:46px}.hero .addr{font-size:21px;margin:10px 0 18px}
 .lede{display:block;font-size:19px;color:var(--muted);margin:0 0 24px;max-width:540px}
 .hero-grid{grid-template-areas:"h photo" "deal photo";grid-template-rows:auto 1fr;row-gap:0}
 .hero-grid>.h{grid-area:h;align-self:end}.hero-grid>.deal{grid-area:deal}
 .hero-photo{grid-area:photo;margin:0}
 .hero-photo img{aspect-ratio:1/1}
 .hero-photo figcaption{left:12px;bottom:12px;font-size:14px;padding:6px 10px}
 .price{max-width:560px;margin-bottom:28px}.price>div{padding:16px 0}.price .yr{padding-left:24px}
 .price .big{font-size:36px}.price .mid{font-size:26px}.price .meta{font-size:15px}
 .ctas{grid-template-columns:auto auto;justify-content:start;gap:14px}
}
"""

JS = """(function(){var bar=document.querySelector('.mbar');if(!bar||!('IntersectionObserver' in window))return;
var seen=new Set();var io=new IntersectionObserver(function(es){es.forEach(function(x){x.isIntersecting?seen.add(x.target):seen.delete(x.target)});
bar.classList.toggle('off',seen.size>0)});document.querySelectorAll('[data-hide-bar]').forEach(function(el){io.observe(el)});})();"""


def page():
    inc = "".join(f'<li>{icon(i)}<div><b>{t}</b><span>{d}</span></div></li>' for i, t, d in INCLUDED)
    exc = "".join(f'<li>{icon("x")}<div><b>{t}</b><span>{d}</span></div></li>' for t, d in EXCLUDED)
    gal = "".join(f'<figure><img src="{DN}{f}" alt="{e(c)}, SAIGONICOM Đà Nẵng" width="{w}" height="{h}" loading="lazy" decoding="async"><figcaption>{c}</figcaption></figure>'
                  for f, w, h, c in GALLERY)
    fit = "".join(f"<li>{icon('check')}<span>{t}</span></li>" for t in FIT)
    nofit = "".join(f"<li>{icon('x')}<span>{t}</span></li>" for t in NOT_FIT)
    steps = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in STEPS)
    crew = "".join(f'<li><div class="face{" tall" if k.startswith("c7") else ""}"><img src="{IMG}{k}.webp" alt="Chuyên viên SAIGONICOM" loading="lazy" decoding="async"></div></li>' for k in CREW)
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
    needs = "".join(f"<option>{e(n)}</option>" for n in NEEDS)
    nav = "".join(f'<li><a href="{R}{u}">{t}</a></li>' for t, u in NAV)
    return f"""<!DOCTYPE html>
<html lang="vi"><head>
{GTM_HEAD}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="{ROBOTS}">
<title>{e(TITLE)}</title>
<meta name="description" content="{e(DESC)}">
<link rel="canonical" href="{URL}">
<meta property="og:locale" content="vi_VN"><meta property="og:type" content="website">
<meta property="og:title" content="{e(TITLE)}"><meta property="og:description" content="{e(DESC)}">
<meta property="og:url" content="{URL}"><meta property="og:site_name" content="Saigonicom">
<meta property="og:image" content="https://saigonicom.vn/wp-content/uploads/2026/12/van-phong/van-phong-ao-da-nang-chia-se-2.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{R}wp-content/uploads/2026/12/logo-saigonicom.svg">
<link rel="preload" as="image" href="{DN}hero-phong-hop.webp" media="(max-width:999px)">
<link rel="preload" as="image" href="{DN}hero-phong-hop-doc.webp" media="(min-width:1000px)">
<link rel="stylesheet" href="{FONTS}">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(SCHEMA, ensure_ascii=False)}</script>
</head><body>
{GTM_BODY}{NOTE}<header class="head"><div class="wrap head-row">
<a class="logo" href="{R}"><img src="{R}wp-content/uploads/2026/12/logo-saigonicom.svg" alt="SAIGONICOM" width="180" height="50"></a>
<ul class="nav">{nav}</ul>
<a class="head-phone" href="{nd.TEL}">{icon("phone")}{nd.PHONE}</a>
<details class="mnav"><summary aria-label="Mở menu">{icon("menu")}</summary><ul>{nav}<li><a href="{R}">Trang chủ SAIGONICOM</a></li></ul></details>
</div></header>
<main>
<section class="hero" style="border-top:0"><div class="wrap hero-grid">
<div class="h">
<h1>Văn phòng ảo Đà Nẵng</h1>
<p class="addr">{icon("pin")}111 Lý Tự Trọng, Hải Châu</p>
<p class="lede">Địa chỉ đặt trụ sở công ty, chi nhánh, văn phòng đại diện tại trung tâm Đà Nẵng. Hợp đồng rõ ràng, nhận thư hộ, hỗ trợ hồ sơ.</p>
</div>
<figure class="hero-photo"><picture><source media="(min-width:1000px)" srcset="{DN}hero-phong-hop-doc.webp" width="522" height="520">
<img src="{DN}hero-phong-hop.webp" alt="Phòng họp tại văn phòng SAIGONICOM, 111 Lý Tự Trọng, Đà Nẵng" width="522" height="326" fetchpriority="high"></picture>
<figcaption>Ảnh chụp tại 111 Lý Tự Trọng</figcaption></figure>
<div class="deal">
<div class="price">
<div><span class="big">640.000đ<small>/tháng</small></span><span class="meta">chưa VAT</span><span class="meta">Niêm yết <s>800.000đ</s><span class="tag">-20%</span></span></div>
<div class="yr"><span class="meta">Thanh toán năm</span><b class="mid">8.448.000đ</b><span class="meta">đã VAT</span></div>
</div>
<div class="ctas" data-hide-bar>
<a class="btn" href="{nd.ZALO}">{icon("chat")}Nhắn Zalo nhận báo giá</a>
<a class="btn2" href="{nd.TEL}">{icon("phone")}Gọi {nd.PHONE}</a>
</div>
</div>
</div></section>

<section id="goi-gom-gi"><div class="wrap">
<h2 class="sec-title">Gói gồm gì, không gồm gì</h2>
<p class="sec-sub">Giá 640.000đ/tháng (chưa VAT) gồm các mục dưới đây.</p>
<div class="inc">
<div><h3>Gồm</h3><ul class="items">{inc}</ul></div>
<div><h3>Không gồm</h3><ul class="items no">{exc}</ul></div>
</div></div></section>

<section id="hinh-anh" class="soft"><div class="wrap">
<h2 class="sec-title">Tòa nhà, tầng trệt và phòng họp</h2>
<p class="sec-sub">Ảnh chụp thực tế tại 111 Lý Tự Trọng, Phường Hải Châu.</p>
<div class="gal">{gal}</div>
<div class="map"><iframe src="{MAP}&amp;output=embed" title="Bản đồ 111 Lý Tự Trọng, Hải Châu, Đà Nẵng" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
<div><p><b>Địa chỉ mới</b>111 Lý Tự Trọng, Phường Hải Châu, TP Đà Nẵng</p>
<p class="old"><b>Địa chỉ cũ</b>111 Lý Tự Trọng, Phường Thanh Bình, Quận Hải Châu, TP Đà Nẵng</p></div></div>
</div></section>

<section id="ai-phu-hop"><div class="wrap">
<h2 class="sec-title">Ai phù hợp, ai không</h2>
<p class="sec-sub">Đọc kỹ trước khi liên hệ, để anh/chị không mất thời gian.</p>
<div class="fit">
<div class="box yes"><h3>{icon("check")}Phù hợp với</h3><ul>{fit}</ul></div>
<div class="box no" id="khong-ap-dung"><h3>{icon("alert")}Không áp dụng cho</h3><ul>{nofit}</ul></div>
</div></div></section>

<section id="quy-trinh" class="soft"><div class="wrap">
<h2 class="sec-title">Quy trình 4 bước</h2>
<p class="sec-sub">Làm việc qua Zalo, điện thoại hoặc email.</p>
<ol class="steps">{steps}</ol>
</div></section>

<section id="doi-ngu"><div class="wrap team">
<figure class="lead-person"><div class="arch"><img src="{IMG}nguyet.webp" alt="Đoàn Thị Ánh Nguyệt, Giám đốc SAIGONICOM" loading="lazy" decoding="async"></div>
<figcaption><b>Đoàn Thị Ánh Nguyệt</b><span>Giám đốc SAIGONICOM</span><a href="{nd.TEL}">Zalo, hotline <span class="nw">{nd.PHONE}</span></a></figcaption></figure>
<div><h2 class="sec-title">Người làm hồ sơ cho anh/chị</h2>
<p class="intro">Anh/chị trao đổi trực tiếp với chị Nguyệt và đội ngũ SAIGONICOM qua Zalo hoặc điện thoại, từ lúc báo giá đến khi ký hợp đồng và làm hồ sơ.</p>
<ul class="crew">{crew}</ul></div>
</div></section>

<section id="hoi-dap" class="soft"><div class="wrap">
<h2 class="sec-title">Câu hỏi thường gặp</h2>
<div class="faq">{faq}</div>
</div></section>

<section id="bao-gia"><div class="wrap form-wrap">
<div class="form-side"><h2 class="sec-title">Nhận báo giá văn phòng ảo Đà Nẵng</h2>
<p class="sec-sub">Để lại họ tên và số điện thoại, SAIGONICOM gọi lại tư vấn và gửi báo giá trong giờ làm việc.</p>
<p>Cần nhanh hơn? <a href="{nd.ZALO}">Nhắn Zalo</a> hoặc gọi <a class="nw" href="{nd.TEL}">{nd.PHONE}</a>.</p></div>
<div class="form-box" data-hide-bar>
<form class="lead" action="mailto:saigonicom@gmail.com" method="post" enctype="text/plain" novalidate>
<label>Họ tên<input name="ho-ten" autocomplete="name" aria-label="Họ tên" required aria-required="true"></label>
<label>Số điện thoại<input type="tel" name="dien-thoai" inputmode="tel" autocomplete="tel" aria-label="Số điện thoại" required aria-required="true"></label>
<label>Nhu cầu<select name="nhu-cau" aria-label="Nhu cầu">{needs}</select></label>
<button class="btn" type="submit">Gửi để nhận báo giá</button>
<p class="form-hint">SAIGONICOM chỉ dùng số điện thoại để gọi lại tư vấn.</p>
</form></div>
</div></section>
</main>

<footer class="foot"><div class="wrap">
<div><img src="{R}wp-content/uploads/2026/12/logo-saigonicom-trang.svg" alt="SAIGONICOM" width="170" height="47">
<p><b>CÔNG TY TNHH SAIGONICOM</b><br>Mã số thuế: 0316898615<br>Trụ sở: 45 Thạch Thị Thanh, Phường Tân Định, TP.HCM</p></div>
<div><p><b>Văn phòng Đà Nẵng</b><br>111 Lý Tự Trọng, Phường Hải Châu, TP Đà Nẵng<br>Địa chỉ cũ: Phường Thanh Bình, Quận Hải Châu</p></div>
<div><p><a href="{nd.TEL}">{nd.PHONE}</a> Hotline, Zalo<br><a href="mailto:{nd.EMAIL}">{nd.EMAIL}</a></p>
<p><a href="{R}">Trang chủ</a> · <a href="{R}lien-he/">Liên hệ</a> · <a href="{R}chinh-sach-bao-mat/">Chính sách bảo mật</a></p>
<p class="copy">© 2026 SAIGONICOM. Bảo lưu mọi quyền.</p></div>
</div></footer>
<div class="mbar off" aria-label="Liên hệ nhanh"><a class="z" href="{nd.ZALO}">{icon("chat")}Nhắn Zalo</a><a class="c" href="{nd.TEL}">{icon("phone")}Gọi</a></div>
<script>{JS}</script>
<script src="{R}assets/lead-tracking.js" defer></script>
<script src="{R}assets/static-forms.js" defer></script>
</body></html>
"""

out = os.path.join(ROOT, PATH, "index.html")
os.makedirs(os.path.dirname(out), exist_ok=True)
html = page()
assert "[cần bổ sung" not in html
open(out, "w", encoding="utf-8").write(html)
print("ghi", out, len(html.encode()))
