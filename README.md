# Bản web thử của saigonicom.vn

Đây KHÔNG phải web chính. Web chính nằm ở repo SalesHearS/saigonicom-clone (tên miền saigonicom.vn).

Bản thử dùng để xem thay đổi trước khi đưa lên saigonicom.vn:

1. Thay đổi được làm trên một nhánh của repo saigonicom-clone (chưa gộp vào main, nên web chính chưa đổi).
2. Chạy `python3 -I _ban-thu/tao-ban-thu.py <repo saigonicom-clone ở nhánh đó> <repo này>`, rồi `python3 -I _ban-thu/thay-anh-moi.py` (ảnh mới, đợt 02/01/2027, chưa có trên web chính), rồi đẩy lên main của repo này.
3. Xem bản thử. Khi duyệt xong, gộp nhánh đó vào main của saigonicom-clone để lên web chính.

Khác với web chính: không CNAME, không tệp xác minh Search Console, không sitemap; mọi trang gắn noindex;
không GTM/GA4/Google Ads; form không gửi đi đâu; có dải chữ "BẢN THỬ" ở cuối màn hình.

Thư mục `thiet-ke-trang-chu/` chứa 2 bản thiết kế thử trang chủ (A tinh gọn, B ấm áp), tạo bằng `_nguon/tao-trang.py`.
`tao-ban-thu.py` giữ nguyên thư mục này khi dựng lại bản thử.
