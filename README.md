# Báo cáo phân tích ngành — Skill, quy chuẩn và mẫu thiết kế

Bộ quy chuẩn dùng để dựng và cải tiến báo cáo nghiên cứu đầu tư tiếng Việt
(báo cáo ngành, báo cáo cổ phiếu, slide trình bày, mô hình định giá, sơ đồ
độc lập) theo chuẩn institutional brokerage.

Đầu vào của phân tích ngành — báo cáo ngành của các công ty chứng khoán, dữ
liệu trích xuất và giọng văn phân tích — lấy từ repo
[vn-equity-report-intelligence](https://github.com/lephuonghai107/vn-equity-report-intelligence)
qua lớp tích hợp trong `intelligence/` và `scripts/nganh_intake.py`: mỗi lần
được giao phân tích một ngành, chạy intake của ngành đó trước để crawl báo
cáo ngành, trích xuất dữ liệu, học giọng văn và sinh sector brief, rồi mới
dựng báo cáo theo chuẩn của repo này.

## Cấu trúc

| Thư mục | Nội dung |
|---|---|
| `AGENTS.md` | Quy tắc làm việc: intake ngành là bước bắt buộc trước khi viết |
| `intelligence/` | Tích hợp vn-equity-report-intelligence: kiến trúc, hợp đồng đầu ra, xử lý khi thiếu báo cáo |
| `scripts/` | `nganh_intake.py` (+ bản `.bat` cho Windows): crawl/trích xuất/học giọng/sinh sector brief theo ngành |
| `skills/investment_research_report_revision/` | Skill cải tiến báo cáo: `SKILL.md`, `skill.yaml`, checklist kiểm tra trước bàn giao |
| `standards/` | Quy chuẩn hành văn, thiết kế, biểu đồ và flow báo cáo |
| `templates/` | Mẫu cấu trúc trang/slide, checklist, bảng đối chiếu flow–giao diện, mẫu đối soát sector brief |
| `tests/` | Kiểm thử offline cho script intake |
| `knowledge/ngan-hang/` | Gói tri thức ngân hàng nạp 30/12/2026 từ 18 báo cáo chủ sở hữu cung cấp: dữ liệu ngành/từng mã, giọng văn chuyên viên + mẫu câu, khung phân tích và cổng dữ liệu bắt buộc |

## Nguyên tắc gốc

- Kế thừa dữ liệu và công thức đã được kiểm chứng; giữ nguyên phiên bản cũ để đối chiếu.
- Không tự tạo dữ liệu thực tế hoặc nguồn tham khảo.
- Phân biệt rõ dữ liệu thực tế, giả định và dự báo trong cả chữ và hình.
- Ưu tiên cải tiến có giá trị đối với quyết định đầu tư.
- Tiếng Việt, văn phong phân tích chuyên nghiệp, kết luận trước.
- Một trang một thông điệp; mỗi số liệu/ý chỉ có một trang chủ.
- Học phương pháp và phong cách từ tài liệu mẫu, không sao chép số liệu,
  nhận định hay nhận diện của tài liệu mẫu.

## Cách dùng

1. **Ngành ngân hàng:** đọc gói `knowledge/ngan-hang/README.md` trước (dữ
   liệu, giọng văn, cổng dữ liệu), rồi chạy intake để cập nhật số mới hơn gói.
   **Intake ngành trước:** `python scripts/nganh_intake.py --sector <ngành>`
   (ví dụ `ngan-hang`, `"bán lẻ"`, `dien-tien-ich`; `--list-sectors` để xem
   đủ 20 ngành). Đọc `.cache/intake/<sector>/SECTOR_BRIEF.md` và hồ sơ giọng
   văn ngành sinh ra. Chi tiết: `intelligence/README.md`.
2. Đọc `skills/investment_research_report_revision/SKILL.md` trước khi sửa báo cáo.
3. Áp quy chuẩn trong `standards/` cho hành văn, thiết kế, biểu đồ, flow.
4. Dùng mẫu trong `templates/` để dựng trang/slide và đối chiếu tuân thủ.
5. Chạy checklist trước bàn giao trên chính file xuất, không chỉ trên file nguồn.

> Repo này chứa skill, quy chuẩn, mẫu thiết kế, lớp tích hợp đầu vào dạng
> code/text và gói chắt lọc `knowledge/ngan-hang/` (chủ sở hữu duyệt nạp
> 30/12/2026; số liệu tham chiếu kèm ngày/mẫu, không text toàn văn). Báo cáo
> nguồn tải về, text toàn văn, sector brief và bản clone repo intelligence
> nằm trong `.cache/` ở máy chạy, không commit. Repo không chứa dữ liệu
> riêng tư, số liệu định giá nội bộ đã khóa, model, credential hay logo
> thương hiệu của bên thứ ba.
