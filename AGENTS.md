# AGENTS.md — quy tắc làm việc với repo này

Repo này là **chuẩn đầu ra** của báo cáo phân tích ngành: skill, quy chuẩn
hành văn/thiết kế/biểu đồ, flow báo cáo và mẫu trang. **Đầu vào** (báo cáo
ngành của các công ty chứng khoán, dữ liệu trích xuất, giọng văn phân tích)
lấy từ repo
[lephuonghai107/vn-equity-report-intelligence](https://github.com/lephuonghai107/vn-equity-report-intelligence)
qua lớp tích hợp trong `intelligence/` và `scripts/nganh_intake.py`.
Hai repo bổ trợ nhau: intelligence lo tải/trích xuất/học giọng, repo này lo
luận điểm, trình bày và cổng phát hành. Không trộn lẫn vai trò, không chép
code crawler sang đây (nó sẽ cũ); luôn chạy bản intelligence mới nhất.

## Khi được giao phân tích một ngành

1. **Intake trước, viết sau.** Chạy intake của ngành đó và đọc đầu ra của nó
   trước khi dựng Sector Profile hay viết bất kỳ trang nào:

   ```bash
   python scripts/nganh_intake.py --sector <id-ngành-hoặc-tên-ngành>
   # ví dụ: --sector ngan-hang | --sector "bán lẻ" | --sector dien-tien-ich
   python scripts/nganh_intake.py --list-sectors
   ```

   Script tự clone/pull repo intelligence vào `.cache/`, kiểm kê kho báo
   cáo ngành đã có trước: **dữ liệu đã có thì sử dụng lại, không tải mới
   (chốt 30/12/2026)** — đủ `--max-reports` thì bỏ qua crawl, thiếu mới
   crawl bổ sung (mặc định Vietstock + CafeF, mở rộng bằng `--sources`;
   `--refresh` mới quét lại tìm báo cáo mới hơn và báo cáo đã biết vẫn
   không tải lại), trích xuất dữ liệu, học giọng văn và sinh
   `.cache/intake/<sector>/SECTOR_BRIEF.md` cùng `intake_manifest.json`.
   Chi tiết, hợp đồng đầu ra và cách xử lý khi không có báo cáo:
   `intelligence/README.md`.
2. Đọc `SECTOR_BRIEF.md`, hồ sơ giọng văn ngành
   (`.cache/intake/<sector>/knowledge/<sector>/VOICE_PROFILE.md`) và
   `VOICE_PROFILE_TONG.md` của repo intelligence. Brief cho biết báo cáo
   nguồn đã có, tín hiệu động lực/rủi ro, dòng dự phóng tham chiếu và thiếu
   dữ kiện.
3. Thiếu dữ kiện trong brief phải bổ sung từ nguồn gốc (báo cáo tài chính,
   công bố thông tin, thống kê ngành, mô hình nhà) — không lấp bằng suy
   đoán, không viết luận điểm ngành từ trí nhớ khi intake ra 0 báo cáo.
4. Dựng báo cáo theo `skills/investment_research_report_revision/SKILL.md`,
   quy chuẩn trong `standards/` (bắt buộc `standards/05-chuan-trinh-bay-va-giong-van-theo-mau.md`: giống mẫu Giấy/Bán lẻ là mạnh, khác mẫu là yếu; wording giọng phân tích CTCK, cấm ẩn dụ khẩu ngữ) và flow trong `standards/04-flow-bao-cao.md`
   (intake là bước 0 của flow). Viết theo giọng đã học nhưng bằng số liệu
   của mình: kết luận có số ở đầu, chuỗi hiện tượng → nguyên nhân → số liệu
   → hệ quả → ngưỡng theo dõi, YoY kèm mọi dự phóng, rủi ro ở phần riêng
   với ngưỡng kích hoạt cụ thể.
5. Chạy lại intake mỗi quý, khi có kết quả kinh doanh/sự kiện ngành mới,
   hoặc khi brief đã cũ so với ngày báo cáo nguồn mới nhất trong manifest,
   thêm `--refresh` để kiểm tra báo cáo mới hơn. Kho đã có được sử dụng
   lại toàn bộ; chỉ báo cáo chưa từng có mới tải và trích xuất.

## Gói tri thức ngân hàng trong repo — bắt buộc khi phân tích ngành ngân hàng

Từ 30/12/2026 repo chứa gói chắt lọc từ 18 báo cáo ngân hàng chủ sở hữu cung
cấp (7 báo cáo ngành 2023–2027 + 11 báo cáo cập nhật cổ phiếu) tại
`knowledge/ngan-hang/`: dữ liệu ngành, dữ liệu từng ngân hàng, hồ sơ giọng văn
chuyên viên phân tích đo được kèm mẫu câu, khung phân tích và cổng dữ liệu.
Khi được giao phân tích **ngành ngân hàng**, đọc gói này theo thứ tự trong
`knowledge/ngan-hang/README.md` **trước khi viết**, đồng thời vẫn chạy intake
để lấy báo cáo mới hơn gói. Gói khắc phục thiếu dữ liệu/giọng văn khi intake
chưa có báo cáo, nhưng không thay thế số mới: phân tầng độ mới T1–T4 và cổng
dữ liệu trong `knowledge/ngan-hang/03-khung-phan-tich-va-cong-du-lieu.md` là
bắt buộc; số `[không chắc]` bị chặn khỏi sản phẩm xuất bản; khuyến nghị/giá
mục tiêu trong gói chỉ là tham chiếu đối soát tại mốc báo cáo.

## Ranh giới không được vượt

- Không sao chép nguyên văn đoạn văn, tiêu đề hay cấu trúc độc quyền của báo
  cáo nguồn. Học cách viết, viết lại bằng số liệu của mình.
- Không lấy khuyến nghị/giá mục tiêu của nguồn làm quan điểm nhà. Khuyến
  nghị ghi nhận trong brief chỉ để đối soát và giải thích độ lệch của định
  giá nhà.
- Không nêu tên công ty chứng khoán nguồn trên slide/báo cáo xuất bản.
  Truy vết nguồn trong brief/manifest chỉ để dùng nội bộ.
- Không commit PDF/DOCX báo cáo của bên thứ ba, text toàn văn, brief intake
  hay `.cache/` vào git (đã có trong `.gitignore`). Ngoại lệ duy nhất: gói
  chắt lọc `knowledge/ngan-hang/` chủ sở hữu duyệt nạp 30/12/2026 (số liệu,
  luận điểm, mẫu câu viết lại; không text toàn văn, không PDF nguồn).
- Không bịa số. Trường trích xuất trống nghĩa là chưa đọc được: ghi rõ thiếu
  dữ kiện, đề xuất cách lấy, không tự điền.
- Phân biệt thực tế / dự phóng / giả định / chưa kiểm chứng trong mọi đầu ra.
- Chỉ tải tài liệu công khai với delay hợp lý qua cơ chế của repo
  intelligence; không vượt CAPTCHA, đăng nhập, paywall hay cơ chế chống truy
  cập. Nguồn lỗi/giới hạn tốc độ thì dừng nguồn đó, dùng nguồn còn lại và
  ghi rõ giới hạn trong bàn giao.
- Sửa cơ chế crawl/trích xuất/học giọng thì sửa ở repo intelligence, không
  sửa bản clone trong `.cache/` của repo này.

## Orchestra company 5 agents

Khi chủ sở hữu yêu cầu chia orchestra company thành 5 agents tự phản biện và bàn giao các phương án để chốt, dùng nguyên văn prompt và cách vận hành trong `templates/prompt-orchestra-5-agents.md`: 5 vai phản biện, phản biện chéo qua coordinator, bàn giao các phương án hoàn chỉnh và thuyết phục, không note lý do, không thuyết minh, không giải trình, không ghi chú gì hết.

Phần phân tích bắt buộc trình bày thành đoạn văn phân tích chuyên sâu, có cơ sở, không sáo rỗng, insights lồng ghép tự nhiên trong nội dung và không ghi từ "insights" vào sản phẩm, áp dụng cho tất cả các slide từ trang bìa đến trang khuyến cáo, theo mục 5 của `standards/05-chuan-trinh-bay-va-giong-van-theo-mau.md`.

Mọi báo cáo bắt buộc dùng logo ASEANSC chính thức trong `assets/`, hài hòa với nền: bản trắng trên nền xanh đậm, bản đen/xanh đậm trên nền trắng, nền trong suốt, theo mục 6 của `standards/05-chuan-trinh-bay-va-giong-van-theo-mau.md`.

Header mọi slide bắt buộc theo chuẩn mẫu mục 7 của `standards/05-chuan-trinh-bay-va-giong-van-theo-mau.md`: logo và title chính phía trên vạch vàng, breadcrumb nhỏ in hoa xanh đậm bên trái, logo ASEAN SECURITIES nhỏ bên phải cùng hàng, tiêu đề kết luận lớn và phụ đề phía trên vạch vàng ngăn cách với phần phân tích, chân trang nguồn trái và số trang x/tổng phải.

Trang cuối mọi báo cáo bắt buộc dùng mẫu khuyến cáo sử dụng ASEANSC theo mục 8 của `standards/05-chuan-trinh-bay-va-giong-van-theo-mau.md`: thông tin liên hệ trên nền trắng, logo đen góc trên phải, khối xanh đậm cắt chéo, đoạn khuyến cáo nguyên văn căn justify, "ĐIỀU KHOẢN SỬ DỤNG" góc dưới phải, không số trang.

Ảnh nền bìa và trang nối chương bắt buộc blur dần ở phần text theo mục 9 của `standards/05-chuan-trinh-bay-va-giong-van-theo-mau.md`: gradient mượt hài hòa tổng thể, không viền cứng, text đọc rõ.

## Hồ sơ giọng văn 10 ngành — nạp bắt buộc trước khi viết (chốt 01/01/2027)

Repo chứa mục lục và 10 hồ sơ giọng văn ngành tại `knowledge/giong-van-10-nganh/`
(mỗi hồ sơ học từ 50 báo cáo ngành, đủ bảy phần: giọng văn, wording, logic,
trình bày, tư duy, insights lồng ghép không ghi nhãn, dữ liệu trọng yếu):
ngân hàng, thép, bất động sản, bất động sản khu công nghiệp, công nghệ, cảng
biển, chứng khoán, bán lẻ, điện, dầu khí. Trước khi viết báo cáo một trong 10
ngành này, **bắt buộc** đọc `knowledge/giong-van-10-nganh/MUC_LUC.md` để chọn
đúng hồ sơ, rồi đọc hồ sơ của ngành đó và viết theo giọng, wording, logic,
trình bày, tư duy của hồ sơ, đồng thời vẫn chạy intake để lấy báo cáo mới hơn;
chỉ nạp hồ sơ ngành đang viết, không trộn wording và mật độ kết luận chủ động
giữa các ngành (họ cầm mô hình ngân hàng, thép khác họ biến số bên ngoài tám
ngành còn lại). Số liệu đồng thuận trong hồ sơ là mốc tham chiếu có ngày của
báo cáo nguồn, không phải quan điểm nhà; giá mục tiêu, khuyến nghị của nguồn
không chép thành quan điểm nhà và không nêu tên công ty chứng khoán nguồn trên
sản phẩm.
