# Noi dung chung cho 2 huong thiet ke trang chu. Gia, dia chi, so dien thoai, duong dan lay nguyen tu web dang chay.
PHONE = "0912 442 348"
TEL = "tel:0912442348"
ZALO = "https://zalo.me/0912442348"
EMAIL = "anhnguyet@saigonicom.com"
EMAIL2 = "saigonicom@gmail.com"
FB = "https://www.facebook.com/saigonicom/"
MISSING = '<mark class="miss">[cần bổ sung]</mark>'
def miss(t=""):
    return f'<mark class="miss">[cần bổ sung{": " + t if t else ""}]</mark>'

NAV = [
  ("Thành lập công ty", "thanh-lap-cong-ty/", [
    ("Thành lập công ty trọn gói TP.HCM", "dich-vu-thanh-lap-cong-ty-tron-goi-tai-tphcm/"),
    ("Thành lập công ty tại Đà Nẵng", "dich-vu-thanh-lap-cong-ty-tai-da-nang/"),
    ("Công ty Việt Nam", "thanh-lap-cong-ty/thanh-lap-cong-ty-viet-nam/"),
    ("Thành lập chi nhánh, VPĐD, địa điểm kinh doanh", "thanh-lap-cong-ty/thanh-lap-cong-ty-viet-nam/thanh-lap-chi-nhanh-vpdd-dia-diem-kinh-doanh/"),
    ("Tư vấn lựa chọn loại hình doanh nghiệp", "thanh-lap-cong-ty/thanh-lap-cong-ty-viet-nam/tu-van-lua-chon-loai-hinh-doanh-nghiep/"),
    ("Thành lập công ty xuất khẩu lao động", "thanh-lap-cong-ty/thanh-lap-cong-ty-viet-nam/thanh-lap-cong-ty-xuat-khau-lao-dong/"),
    ("Thành lập công ty bất động sản", "thanh-lap-cong-ty/thanh-lap-cong-ty-viet-nam/thanh-lap-cong-ty-bat-dong-san/"),
    ("Giải thể công ty Việt Nam", "thanh-lap-cong-ty/thanh-lap-cong-ty-viet-nam/dich-vu-giai-the-cong-ty/"),
    ("Công ty nước ngoài", "thanh-lap-cong-ty/thanh-lap-cong-ty-nuoc-ngoai/"),
    ("Điều chỉnh giấy chứng nhận đầu tư", "thanh-lap-cong-ty/thanh-lap-cong-ty-nuoc-ngoai/dich-vu-dieu-chinh-giay-chung-nhan-dau-tu/"),
    ("Thành lập công ty vốn nước ngoài", "thanh-lap-cong-ty/thanh-lap-cong-ty-nuoc-ngoai/dich-vu-xin-giay-phep-dau-tu-thanh-lap-cong-ty-nuoc-ngoai/"),
    ("Thành lập chi nhánh của công ty nước ngoài", "thanh-lap-cong-ty/thanh-lap-cong-ty-nuoc-ngoai/thanh-lap-chi-nhanh-cua-cong-ty-nuoc-ngoai/"),
    ("Thành lập văn phòng đại diện cho công ty nước ngoài", "thanh-lap-cong-ty/thanh-lap-cong-ty-nuoc-ngoai/thanh-lap-van-phong-dai-dien-cho-cong-ty-nuoc-ngoai/"),
    ("Giải thể công ty vốn nước ngoài", "thanh-lap-cong-ty/thanh-lap-cong-ty-nuoc-ngoai/dich-vu-giai-the-cong-ty/"),
    ("Giấy phép", "thanh-lap-cong-ty/giay-phep/"),
    ("Thành lập trung tâm ngoại ngữ", "thanh-lap-cong-ty/giay-phep/thanh-lap-trung-tam-ngoai-ngu/"),
    ("Gia hạn GP VPĐD thương nhân nước ngoài", "thanh-lap-cong-ty/giay-phep/gia-han-gp-vpdd-thuong-nhan-nuoc-ngoai/"),
    ("Điều chỉnh GP chi nhánh thương nhân nước ngoài", "thanh-lap-cong-ty/giay-phep/dieu-chinh-gp-chi-nhanh-thuong-nhan-nuoc-ngoai/"),
    ("Gia hạn GP chi nhánh thương nhân nước ngoài", "thanh-lap-cong-ty/giay-phep/gia-han-gp-chi-nhanh-thuong-nhan-nuoc-ngoai/"),
    ("Điều chỉnh GP VPĐD thương nhân nước ngoài", "thanh-lap-cong-ty/giay-phep/dieu-chinh-gp-vpdd-thuong-nhan-nuoc-ngoai/"),
  ]),
  ("Kế toán thuế", "ke-toan-va-khai-bao-thue/", [
    ("Kế toán thuế trọn gói doanh nghiệp nhỏ", "dich-vu-ke-toan-thue-tron-goi-cho-doanh-nghiep-nho/"),
    ("Kế toán thuế tại Đà Nẵng", "dich-vu-ke-toan-thue-tai-da-nang/"),
    ("Kế toán, báo cáo thuế tháng", "ke-toan-va-khai-bao-thue/ke-toan-bao-cao-thue-thang/"),
    ("Khai báo thuế ban đầu", "ke-toan-va-khai-bao-thue/khai-bao-thue-ban-dau/"),
    ("Quyết toán thuế, báo cáo tài chính năm", "ke-toan-va-khai-bao-thue/quyet-toan-thue-bao-cao-tai-chinh-nam/"),
    ("Gỡ rối sự cố thuế, hóa đơn", "ke-toan-va-khai-bao-thue/go-roi-su-co-thue-hoa-don/"),
    ("Đăng ký bảo hiểm xã hội – bảo hiểm y tế", "ke-toan-va-khai-bao-thue/dang-ky-bao-hiem-xa-hoi-bao-hiem-y-te/"),
  ]),
  ("Văn phòng ảo", "cho-thue-van-phong-gia-re/", [
    ("Bảng giá văn phòng ảo", "cho-thue-van-phong-gia-re/cho-thue-van-phong-ao-gia-re/"),
    ("Văn phòng ảo Quận 1", "cho-thue-van-phong-gia-re/cho-thue-van-phong-ao-gia-re/cho-thue-van-phong-tai-quan-1/"),
    ("Văn phòng ảo Bình Thạnh", "cho-thue-van-phong-gia-re/cho-thue-van-phong-ao-gia-re/cho-thue-van-phong-tai-quan-binh-thanh/"),
    ("Văn phòng ảo Tân Bình", "cho-thue-van-phong-gia-re/cho-thue-van-phong-ao-gia-re/cho-thue-van-phong-tai-quan-tan-binh/"),
    ("Văn phòng ảo Tân Phú", "cho-thue-van-phong-gia-re/cho-thue-van-phong-ao-gia-re/cho-thue-van-phong-tai-quan-tan-phu/"),
    ("Văn phòng ảo Thủ Đức", "cho-thue-van-phong-gia-re/cho-thue-van-phong-ao-gia-re/cho-thue-van-phong-ao-tai-tp-thu-duc/"),
    ("Văn phòng ảo Đà Nẵng", "cho-thue-van-phong-gia-re/cho-thue-van-phong-ao-gia-re/van-phong-ao-da-nang/"),
  ]),
  ("Thay đổi GPKD", "thay-doi-giay-phep-kinh-doanh/", [
    ("Đổi địa chỉ sau sắp xếp phường, xã", "doi-dia-chi-cong-ty-sau-sap-xep-phuong-xa/"),
    ("Thay đổi tên công ty", "thay-doi-giay-phep-kinh-doanh/thay-doi-ten-cong-ty/"),
    ("Thay đổi địa chỉ trụ sở công ty", "thay-doi-giay-phep-kinh-doanh/thay-doi-dia-chi-tru-so-cong-ty/"),
    ("Thay đổi ngành nghề, vốn, thành viên, đại diện pháp luật", "thay-doi-giay-phep-kinh-doanh/thay-doi-nganh-nghe-von-thanh-vien-dai-dien-phap-luat/"),
    ("Chuyển đổi loại hình doanh nghiệp", "thay-doi-giay-phep-kinh-doanh/chuyen-doi-loai-hinh-cong-ty/"),
    ("Thay đổi chủ doanh nghiệp tư nhân (bán/tặng cho/thừa kế doanh nghiệp)", "thay-doi-giay-phep-kinh-doanh/thay-doi-chu-doanh-nghiep-tu-nhan-ban-tang-cho-thua-ke-doanh-nghiep/"),
  ]),
  ("Dịch vụ khác", "dich-vu-ho-tro-doanh-nghiep/", [
    ("Đăng ký hóa đơn điện tử cho doanh nghiệp", "dich-vu-ho-tro-doanh-nghiep/dat-in-hoa-don-vat-gtgt/"),
    ("Khắc con dấu", "dich-vu-ho-tro-doanh-nghiep/khac-con-dau/"),
    ("Chữ ký số", "dich-vu-ho-tro-doanh-nghiep/chu-ky-so/"),
  ]),
]
TOP_LINKS = [("Giới thiệu", "gioi-thieu/"), ("Tin tức", "tin-tuc/"), ("Tuyển dụng", "tuyen-dung/"), ("Liên hệ", "lien-he/")]

# Bang gia: chi dung con so dang co tren web.
PRICES = [
  dict(icon="building", name="Thành lập công ty", url="thanh-lap-cong-ty/",
       what="Giấy phép kinh doanh, mã số thuế, bố cáo, con dấu. Từ 3 ngày làm việc.",
       price="900.000đ", unit=" (gói A)", note="giá gốc 1.800.000đ, chưa VAT"),
  dict(icon="pin", name="Văn phòng ảo TP.HCM", url="cho-thue-van-phong-gia-re/cho-thue-van-phong-ao-gia-re/",
       what="Địa chỉ đặt trụ sở tại 5 quận, lễ tân nhận thư, phòng họp theo giờ.",
       price="390.000đ", unit="/tháng", note="khoảng 13.000đ/ngày, thanh toán theo năm, chưa VAT"),
  dict(icon="pin", name="Văn phòng ảo Đà Nẵng", url="cho-thue-van-phong-gia-re/cho-thue-van-phong-ao-gia-re/van-phong-ao-da-nang/",
       what="111 Lý Tự Trọng, Phường Hải Châu, TP Đà Nẵng.",
       price="640.000đ", unit="/tháng", note="giá niêm yết 800.000đ/tháng, chưa VAT"),
  dict(icon="calc", name="Kế toán, khai báo thuế", url="ke-toan-va-khai-bao-thue/",
       what="Kê khai thuế tháng, quý, báo cáo tài chính và quyết toán năm.",
       price=None, unit="", note="Báo giá theo số hóa đơn và loại hình, gửi trước khi ký",
       hint="giá từ; web hiện ghi báo cáo tài chính, quyết toán năm từ 300.000đ"),
  dict(icon="file", name="Thay đổi giấy phép kinh doanh", url="thay-doi-giay-phep-kinh-doanh/",
       what="Đổi địa chỉ, tên, vốn, người đại diện, ngành nghề.",
       price=None, unit="", note="Báo giá trước khi làm", hint="giá từ; web hiện chưa ghi phí dịch vụ"),
  dict(icon="stamp", name="Con dấu, hóa đơn điện tử, chữ ký số", url="dich-vu-ho-tro-doanh-nghiep/",
       what="Khắc dấu, đăng ký hóa đơn điện tử, chữ ký số, khai thuế ban đầu.",
       price=None, unit="", note="Báo giá trước khi làm",
       hint="giá từ; web hiện ghi khai thuế ban đầu 1.000.000đ"),
]

# Quy trinh de xuat (anh can xac nhan): bo buoc khao sat tan noi bat buoc.
STEPS = [
  ("Nhắn Zalo hoặc gọi", "Cho chuyên viên biết anh/chị cần gì. Tư vấn miễn phí."),
  ("Nhận báo giá trọn gói", "Báo giá gửi trước khi làm, không phát sinh thêm."),
  ("Ký hợp đồng, gửi giấy tờ", "Gửi qua Zalo, email, hoặc chuyên viên đến nhận tận nơi khi cần."),
  ("Nhận kết quả", "Chuyên viên soạn hồ sơ, nộp và nhận kết quả thay anh/chị."),
]

OFFICES = [
  ("Bình Thạnh", "490A Điện Biên Phủ, Phường Thạnh Mỹ Tây, TP.HCM", "Tel: (028) 3512 2344, Fax: (028) 3512 8588"),
  ("Quận 1", "45 Thạch Thị Thanh, Phường Tân Định, TP.HCM", "Tel: (028) 3846 8666, Fax: (028) 3526 5038"),
  ("Tân Phú", "23 Đường T4A, Phường Tây Thạnh, TP.HCM", "Tel: (028) 3842 7999, Fax: (028) 3849 8089"),
  ("Tân Bình", "182 Cộng Hòa, Phường Bảy Hiền, TP.HCM", "Tel: (028) 3547 0718, Fax: (028) 3547 0719"),
  ("Thủ Đức", "Số 7, Đường số 8, Phường Tăng Nhơn Phú, TP.HCM", ""),
  ("Đà Nẵng", "111 Lý Tự Trọng, Phường Hải Châu, TP Đà Nẵng", "Địa chỉ cũ: Phường Thanh Bình, Quận Hải Châu"),
]

# Y kien khach hang dang co tren web (chi viet day du "cty", "đký"; khong them loi moi).
QUOTES = [
  ("Tôi đã mất khá nhiều thời gian làm thủ tục thành lập công ty. Nhờ bạn bè giới thiệu, tôi biết đến Saigonicom, các bạn đã giúp tôi rất nhiều. Giờ đây tôi chỉ cần kinh doanh tốt, còn lại đã có chuyên gia hỗ trợ rồi.", "Mr. Hoàng Phương - CEO", "Công ty Nụ Cười Vàng"),
  ("Nhờ các bạn chuyên viên tại Saigonicom, các thủ tục khai báo thuế của tôi trở nên đơn giản hơn rất nhiều. Đặc biệt, tôi rất cảm ơn các bạn đã giúp công ty tôi giải quyết thủ tục đăng ký BHXH, BHYT cho nhân viên cực nhanh.", "Mr. Trần Thắng - CEO", "Công ty đầu tư Thắng Lợi"),
  ("Nay đã là năm thứ 2 mình đồng hành cùng Saigonicom. Mình cực kỳ hài lòng với dịch vụ của các bạn. Nhân viên nhiệt tình, tận tâm. Cảm ơn các bạn, mình và công ty nhất định sẽ đồng hành cùng bạn trong nhiều năm tới nữa.", "Mr. Quốc Anh - CEO", "Công ty Sky View Việt Nam"),
]

NEWS = [
  ("Quy tắc đặt tên công ty 2026: tên trùng, gây nhầm lẫn và cách tra cứu", "nhung-luu-y-va-quy-tac-dat-ten-doanh-nghiep-ban-can-biet-theo-quy-dinh-phap-luat-hien-hanh/"),
  ("Thủ tục tăng vốn điều lệ công ty 2026: hình thức, hồ sơ, thời hạn", "thu-tuc-thuc-hien-tang-von-dieu-le-dung-theo-quy-dinh-cua-luat-doanh-nghiep-hien-hanh/"),
  ("Kinh doanh bất động sản vốn dưới 20 tỷ có được không? Quy định 2026", "kinh-doanh-nganh-bat-dong-san-von-duoi-20-ty-co-duoc-khong/"),
  ("Hàng hóa nào được giảm thuế GTGT 8% đến 31/12/2026? Cách tra cứu", "cac-san-pham-dich-vu-nao-duoc-giam-vat-con-8-cach-tra-cuu/"),
  ("Thủ tục giảm vốn điều lệ công ty 2026: điều kiện, hồ sơ, lưu ý", "cong-ty-can-giam-von-thi-lam-nhu-the-nao-va-quy-dinh-phap-luat-hien-nay/"),
  ("Thành lập công ty nên chọn loại hình doanh nghiệp nào? Cập nhật 2026", "khi-thanh-lap-cong-ty-nen-chon-hinh-thuc-doanh-nghiep-nao/"),
  ("Có nên dùng dịch vụ thành lập công ty trọn gói? Lợi ích và cách chọn", "tai-sao-nen-chon-dich-vu-thanh-lap-doanh-nghiep-tron-goi/"),
]
NEWS_DATE = "22/12/2026"

# Mot bo icon net (stroke 1.75), tu ve.
ICONS = {
  "phone": '<path d="M5 4h3l2 5-2.5 1.5a11 11 0 0 0 6 6L15 14l5 2v3a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
  "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
  "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
  "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
  "building": '<path d="M4 21V5l8-2v18M12 8h8v13M4 21h17"/><path d="M7.5 8h1.5M7.5 12h1.5M7.5 16h1.5M15.5 12h1.5M15.5 16h1.5"/>',
  "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
  "calc": '<rect x="5" y="3" width="14" height="18" rx="1.5"/><path d="M8 7h8M8.5 11h.01M12 11h.01M15.5 11h.01M8.5 14.5h.01M12 14.5h.01M15.5 14.5h.01M8.5 18h.01M12 18h3.5"/>',
  "file": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h4"/>',
  "stamp": '<path d="M9 3h6v5l-1.5 4h-3L9 8z"/><path d="M4 16h16v3H4zM6 21h12"/>',
  "shield": '<path d="M12 3l7 3v5c0 5-3.5 8.5-7 10-3.5-1.5-7-5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
  "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
  "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c.6-3.4 3-5.3 6-5.3s5.4 1.9 6 5.3"/><circle cx="17" cy="9" r="2.5"/><path d="M16.5 14.6c2.3.2 4 1.9 4.5 4.6"/>',
}
def icon(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>'
