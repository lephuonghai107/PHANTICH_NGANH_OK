# Gói tri thức ngành ngân hàng (nạp 30/12/2026)

> **Gói tri thức ngân hàng — nạp 30/12/2026** từ 20 file chủ sở hữu cung cấp
> (2 cặp trùng nguyên bản → **18 báo cáo duy nhất, ~352 trang**: 7 báo cáo ngành
> 2023–2027 + 11 báo cáo cập nhật cổ phiếu ACB, BID, BVB, CTG, HDB, MBB, MSB,
> STB, VCB×2, VPB). Đây là **bản chắt lọc** (số liệu, luận điểm, mẫu câu viết
> lại), không phải text toàn văn và không chứa PDF nguồn.
>
> **Quy tắc dùng bắt buộc:** (1) mọi số phải kèm ngày báo cáo, mẫu ngân hàng,
> kỳ và nhãn thực tế/ước tính/dự báo/giả định; (2) khuyến nghị/giá mục tiêu
> trong gói là **tham chiếu đối soát tại mốc báo cáo**, không phải quan điểm
> nhà, không chép thành khuyến nghị ASEANSC; (3) **không nêu tên công ty
> chứng khoán nguồn trên slide/báo cáo xuất bản** — tên nguồn trong gói này
> chỉ để truy vết nội bộ; (4) số ghi `[không chắc]` bị **chặn khỏi sản phẩm
> xuất bản** cho đến khi kiểm chứng lại từ nguồn gốc; (5) số đã khóa của mô
> hình nhà > báo cáo tài chính/công bố thông tin > gói này.

## Vì sao gói này tồn tại

Khắc phục hai lỗi lặp lại khi phân tích ngành ngân hàng: **thiếu dữ liệu**
(viết luận điểm từ trí nhớ, số không rõ ngày/mẫu/định nghĩa) và **giọng văn
chưa giống chuyên viên phân tích** (câu không có số, kết luận không có cơ chế,
ẩn dụ khẩu ngữ). Gói này chắt lọc 18 báo cáo chủ sở hữu cung cấp thành dữ liệu
+ mẫu câu + cổng kiểm tra dùng ngay trong repo, bổ sung cho intake tự động
(`scripts/nganh_intake.py`) chứ không thay thế việc cập nhật số mới.

## Đọc theo thứ tự khi được giao phân tích ngành ngân hàng

1. `03-khung-phan-tich-va-cong-du-lieu.md` — phân tầng độ mới, từ điển chỉ
   số, cầu nối dự báo, định giá, cổng dữ liệu bắt buộc.
2. `01-du-lieu-nganh.md` — dữ liệu ngành theo từng báo cáo (mới nhất trước),
   động lực/rủi ro/chính sách, cảnh báo mâu thuẫn.
3. `04-du-lieu-tung-ngan-hang-tham-chieu.md` — bảng từng mã để so sánh ngang
   và dựng phân hóa trong ngành.
4. `02-giong-van-chuyen-vien-phan-tich.md` — dấu vân tay giọng văn, kiến trúc
   đoạn, mẫu câu theo chức năng; viết theo mẫu này bằng số liệu của mình.
5. `bang-tham-chieu.csv` — khuyến nghị/giá mục tiêu/thị giá tại mốc báo cáo,
   máy đọc được, chỉ để đối soát khoảng tham chiếu.

Sau đó vẫn chạy intake ngành để lấy báo cáo mới hơn gói này và bổ sung nguồn
gốc cho mục còn thiếu trong cổng dữ liệu. Gói cũ hơn kết quả kinh doanh quý
gần nhất thì chỉ còn vai trò nền đối soát, không làm hiện trạng.

## Kiểm kê 18 báo cáo duy nhất

Ngành (7): triển vọng 2027 (23/12/2026, 26 NH) · Q4/2026 (24/12/2026, 13/14
NH) · chiến lược 2026 (số đến 27/11/2025) · ngành 2026 (số đến 25/12/2025,
27 NH) · triển vọng 2025 (Q4/2024) · triển vọng 2024 (số đến T11/2023) ·
triển vọng 2023 (Q1/2023).

Cổ phiếu (11): VCB 29/12/2026 · VCB 17/12/2026 · BVB 18/12/2026 · MBB
11/02/2026 · ACB 22/08/2025 · MSB 08/2025 · BID 08/07/2025 · CTG 20/05/2025 ·
HDB 20/05/2025 · STB 04/2025 · VPB cuối 2024.

Hai file trùng nguyên bản trong 20 file gốc đã khử trùng; hai báo cáo ngành
triển vọng 2025/2023 tên file giống nhau nhưng là hai kỳ khác nhau, giữ cả hai.
