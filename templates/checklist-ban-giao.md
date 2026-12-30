# Checklist bàn giao báo cáo

Chạy trên chính file xuất sẽ gửi (PDF/PPTX/model), không chỉ file nguồn hay log build.
Không bàn giao khi còn dòng áp dụng được mà trống hoặc chưa đạt.

## Nội dung

- [ ] Intake ngành đã chạy (`scripts/nganh_intake.py --sector <ngành>`), sector brief
      và hồ sơ giọng văn đã đọc, manifest còn đủ mới so với sự kiện ngành gần nhất.
- [ ] Số trọng yếu đối soát với nguồn gốc; khuyến nghị/dự phóng của báo cáo nguồn
      không thành quan điểm nhà; thiếu dữ kiện trong brief đã bổ sung hoặc ghi rõ.
- [ ] Đúng phiên bản kế thừa, bản cũ giữ nguyên để đối chiếu.
- [ ] Kết luận trước; quan điểm, giá trị, dư địa, điều kiện giữ quan điểm rõ ở trang đầu.
- [ ] Phân biệt dữ liệu thực tế / giả định / dự báo trong chữ và hình.
- [ ] Năm chưa kết thúc là năm dự phóng ở model, biểu đồ và văn bản.
- [ ] Mỗi số liệu/ý một trang chủ; không trùng lặp ý/số liệu giữa các trang.
- [ ] Bullet tối đa 4/trang thân bài, một ý chính, không lặp số trong biểu đồ,
      không lặp ý sau dấu chấm phẩy, hành văn mượt.
- [ ] Thuật ngữ chuẩn, giải thích khi xuất hiện lần đầu, không viết tắt cấm.
- [ ] Không nguồn công ty chứng khoán khác trên slide; nguồn/kỳ ở footer.
- [ ] Giả định đã chốt còn áp đủ; mâu thuẫn giả định đã đệ trình duyệt.
- [ ] Bậc bằng chứng hợp đồng dự án nêu đúng mức đã có và điều khoản còn thiếu.
- [ ] Xác suất dự án áp đối xứng; CAPEX năm cuối kiểm tra trước giá trị cuối kỳ.
- [ ] Trạng thái phát hành đúng cổng bằng chứng; không tự nhận khuyến nghị/giá mục tiêu chính thức.

## Thiết kế và biểu đồ

- [ ] Một trang một thông điệp; chữ trên, hai biểu đồ cân đối dưới (trừ trang chuyên biệt).
- [ ] Nền trắng, không đổ bóng/viền/lưới/họa tiết thừa; bullet đen đơn.
- [ ] Header/footer đúng chuẩn, tiêu đề và logo căn giữa dọc, số trang khớp mục lục.
- [ ] Biểu đồ: tiêu đề câu ý nghĩa 8–14 từ, trục gốc 0, nhãn trực tiếp, nhãn đơn vị đúng vị trí,
      không trộn đơn vị/mẫu số/kỳ, thực tế/dự phóng phân biệt rõ.
- [ ] Không đè khung, chồng chữ, khoảng trắng lớn, hàng dữ liệu lệch, mất đường phân cách footer.
- [ ] Phóng to nhãn trục cuối kỳ ở kích thước thật trong PDF và PowerPoint.
- [ ] Contact sheet toàn bộ đã kiểm tra nhịp thị giác.

## Model và đồng bộ

- [ ] Model tính lại không lỗi công thức; sheet kiểm toán/checks đạt.
- [ ] Số liệu báo cáo/slide/tóm tắt khớp model và khớp nhau.
- [ ] Nhật ký thay đổi so với bản trước, ghi chú kiểm toán, điểm chưa xác nhận nêu rõ.
- [ ] Bộ bàn giao đầy đủ: PDF/DOCX, PPTX/slide PDF, tóm tắt, model, contact sheet, zip.

- [ ] Đối chiếu từng trang với chuẩn mẫu `standards/05-chuan-trinh-bay-va-giong-van-theo-mau.md`: bìa ảnh, mục lục chương, trang ngăn La Mã, chữ dày hai cột, hai đồ thị, chân trang x/tổng; trang khác mẫu là trang yếu.
- [ ] Quét wording khẩu ngữ/ẩn dụ theo danh sách cấm trong chuẩn 05, kết quả bằng 0; giọng văn CTCK: chúng tôi kỳ vọng/dự báo/ưa thích, svck, hỗ trợ bởi/tuy nhiên/ngược lại.

- [ ] Mọi slide từ bìa đến khuyến cáo đều là đoạn văn phân tích chuyên sâu có cơ sở, không sáo rỗng, insights lồng ghép tự nhiên, không ghi từ "insights" vào sản phẩm (chuẩn 05 mục 5).

## Riêng ngành ngân hàng (gói tri thức 30/12/2026)

- [ ] Đã đọc `knowledge/ngan-hang/` theo thứ tự README của gói và chạy intake
      cập nhật số mới hơn gói; phân tầng độ mới T1–T4 đã áp, số T3/T4 không
      làm hiện trạng.
- [ ] Cổng dữ liệu ngân hàng đủ mục (tín dụng/hạn mức, huy động/CASA, lãi
      suất, NIM, thu ngoài lãi, CIR, NPL/bao phủ/dự phòng, CAR/tăng vốn,
      cầu nối LNST, định giá P/B–ROE–Ke, chính sách, ngưỡng rủi ro) hoặc mục
      thiếu đã ghi rõ ngoài báo cáo và hạ mức kết luận.
- [ ] Mọi số kèm ngày, mẫu ngân hàng, kỳ, định nghĩa (đặc biệt ba khái niệm
      LDR không trộn); số `[không chắc]` không xuất hiện trong sản phẩm.
- [ ] Giọng văn đạt hồ sơ đo được: ≥3/4 câu có số, đoạn đủ kết luận–bằng
      chứng–cơ chế–hệ quả–ngưỡng, không ẩn dụ khẩu ngữ, không tên CTCK nguồn.
