# Flow báo cáo phân tích

Flow và giao diện bám chuẩn tham chiếu đã duyệt 100% ở mức quy trình/cấu trúc/trình bày;
nội dung, số liệu và nhận định luôn là của báo cáo đang dựng.

## Flow đọc đã duyệt (bản 38 trang)

1. Bìa
2. Snapshot/tóm tắt 2 trang (viết cuối, đặt đầu)
3. Mục lục
4. Tổng quan doanh nghiệp/ngành
5. Vị thế / thị trường / mô hình kinh doanh
6. Yếu tố dẫn dắt / tài chính / dự phóng
7. Luận điểm đầu tư T1–T4
8. Định giá / kịch bản / chất xúc tác / rủi ro / hành động
9. Triển vọng ngành
10. Phụ lục dự phóng và tra cứu

## Flow dựng báo cáo

0. **Intake ngành từ vn-equity-report-intelligence:** chạy
   `python scripts/nganh_intake.py --sector <ngành>` để crawl báo cáo ngành,
   trích xuất dữ liệu, học giọng văn và sinh `SECTOR_BRIEF.md` (chi tiết ở
   `intelligence/README.md`). Đọc brief, hồ sơ giọng văn ngành và manifest
   trước mọi bước sau; thiếu dữ kiện trong brief bổ sung từ nguồn gốc, không
   viết luận điểm ngành từ trí nhớ khi intake chưa có báo cáo nào. Riêng
   ngành ngân hàng: đọc thêm gói `knowledge/ngan-hang/` trong repo (dữ liệu
   18 báo cáo nạp 30/12/2026, giọng văn, cổng dữ liệu) trước khi viết; gói là
   nền đối soát, intake/nguồn gốc mới hơn vẫn thắng.
1. **Kiểm toán trước khi sửa:** xác định phiên bản kế thừa, phần đã khóa, số phiên bản mới;
   giữ bản cũ nguyên vẹn để quay lại.
2. **Sector Profile trước:** hồ sơ ngành/doanh nghiệp (quy mô, chuỗi giá trị, động lực,
   rủi ro, chỉ số theo dõi) trước khi viết từng trang, dựng từ sector brief
   đã đối soát với nguồn gốc theo mẫu `templates/mau-sector-brief.md`;
   khuyến nghị/dự phóng của báo cáo nguồn chỉ là tham chiếu đối soát, giọng
   văn học theo hồ sơ giọng ngành nhưng viết bằng số liệu của mình.
3. **Slide Plan / Visual Design Plan:** mỗi slide trả lời tám câu hỏi — thông điệp,
   bằng chứng, loại trang, biểu đồ/bảng, số liệu trang chủ, cơ chế, hệ quả đầu tư, rủi ro.
4. **Phân loại trang theo cấu trúc dữ liệu** (13 loại trang A–M tham chiếu):
   bìa, tóm tắt/quyết định, mục lục, tổng quan, vị thế, chuỗi giá trị, động lực,
   tài chính, dự phóng, luận điểm, định giá/kịch bản, rủi ro/hành động, phụ lục.
5. **Viết snapshot cuối cùng, đặt đầu báo cáo** sau khi thân bài đã chốt.
6. **QA hai lớp từng trang:** Design QA (bố cục, chữ, biểu đồ, header/footer)
   và Financial QA (số liệu, công thức, kỳ, mẫu số, đồng bộ model).
7. **Contact sheet toàn bộ** để kiểm tra nhịp thị giác và trùng lặp.
8. **Bàn giao bộ đầy đủ:** báo cáo PDF/DOCX, slide PPTX/PDF, tóm tắt điều hành,
   model Excel, contact sheet, nhật ký thay đổi, ghi chú kiểm toán, checklist, gói zip.

## Quy tắc phiên bản

- “Tiếp tục cải tiến” = kế thừa bản mới nhất đã kiểm tra, kiểm toán trước, ưu tiên yếu tố
  ảnh hưởng trọng yếu đến dòng tiền/định giá hoặc nội dung/hành văn còn yếu,
  nâng phiên bản và giải thích thay đổi so với bản trước.
- Không nâng phiên bản chỉ để có phiên bản mới.
- Thay đổi cấu trúc/thẩm mỹ/biểu đồ/header/rút chữ diện rộng: trình phương án/demo
  một hoặc vài slide đại diện, chờ duyệt rồi mới áp chính thức.
- Demo chưa duyệt không thành chuẩn bố cục; người dùng chuyển việc không phải phê duyệt.
- Demo bị bác bỏ, kể cả không kèm chi tiết: đổi hướng trình bày rõ rệt ở vòng sau,
  không bảo vệ bản cũ, không hỏi dồn lý do.
- Thu hẹp phạm vi một slide thì chỉ sửa slide đó.
- Sửa một lỗi mà các slide khác cũng vậy: rà soát và sửa toàn bộ trường hợp tương tự.
- Gửi lại ảnh demo đã sửa bằng tên file mới để tránh hiển thị bản cũ do trùng tên/cache.

## Cổng phát hành

- Trạng thái chưa phát hành (NOT RELEASED) giữ nguyên tới khi bằng chứng/chính sách
  hội đồng đóng các điểm chặn; phân biệt giá trị kiểm thử/điều kiện với giá mục tiêu/
  khuyến nghị chính thức.
- Cổng bằng chứng chặn khuyến nghị/giá mục tiêu/nhãn phát hành, không chặn việc
  dự phóng trên giả định đã ghi rõ.
- Giả định đã chốt thì áp dụng và ghi rõ là giả định, không dựng lại thành cổng chặn
  hay xin lại dữ liệu đã được cung cấp.
- Giả định giữa các nguồn mâu thuẫn trọng yếu: đệ trình duyệt trước khi cập nhật.
- Bậc bằng chứng hợp đồng dự án: lễ khởi công/bàn giao mặt bằng/MOU/thỏa thuận khung
  chỉ đổi cách diễn đạt; chỉ hợp đồng ký kết nêu sản lượng, giá/phí và cam kết mua
  tối thiểu mới nâng giả định bao tiêu/headline.
- Xác suất dự án áp đối xứng: chi phí, doanh thu, biên, khấu hao, vốn lưu động,
  vay, lợi ích cổ đông thiểu số và cổ tức cùng một xác suất theo từng dự án.
- Năm dự phóng cuối trước giá trị cuối kỳ phải kiểm tra CAPEX so với khấu hao/doanh thu;
  chuẩn hóa CAPEX duy trì là quyết định chính sách, trình độ nhạy theo đồng/cp,
  không tự đổi headline.
