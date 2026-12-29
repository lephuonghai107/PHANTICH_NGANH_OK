# Tích hợp vn-equity-report-intelligence — đầu vào cho phân tích ngành

Repo [lephuonghai107/vn-equity-report-intelligence](https://github.com/lephuonghai107/vn-equity-report-intelligence)
là **đầu vào** của quy trình phân tích ngành trong repo này: nó crawl báo cáo
phân tích doanh nghiệp và báo cáo ngành từ CafeF, Vietstock và các công ty
chứng khoán (registry 30 nguồn, mỗi nguồn một môi trường crawl riêng), trích
xuất thông tin/dữ liệu thành JSON, học giọng văn phân tích và tạo brief.
Repo PHANTICH_NGANH_OK là **đầu ra**: skill, quy chuẩn và flow dựng báo cáo
ngành. Lớp tích hợp ở đây nối hai repo lại để mỗi lần được giao phân tích một
ngành, agent lấy thông tin, dữ liệu và giọng văn từ repo intelligence trước,
rồi mới viết theo chuẩn của repo này.

Không chép code crawler sang repo này: bản chép sẽ cũ ngay khi repo
intelligence sửa nguồn/cơ chế tải. Thay vào đó script intake luôn clone/pull
bản intelligence mới nhất vào `.cache/` (không commit) và chạy chính CLI của
nó. Sửa cơ chế crawl/trích xuất/học giọng thì sửa ở repo intelligence.

## Chạy intake một ngành

```bash
python scripts/nganh_intake.py --list-sectors
python scripts/nganh_intake.py --sector ngan-hang
python scripts/nganh_intake.py --sector "bán lẻ" --max-reports 20
python scripts/nganh_intake.py --sector dien-tien-ich --sources vietstock,cafef,ssi,hsc
python scripts/nganh_intake.py --sector ngan-hang --skip-crawl   # dùng kho đã tải
```

Trên Windows: `scripts\nganh_intake.bat --sector ngan-hang`.

`--sector` nhận id ngành (`ngan-hang`, `ban-le-tieu-dung`, `dien-tien-ich`,
`thep-vat-lieu`, … đủ 20 ngành trong `config/sectors.yaml` của repo
intelligence), tên ngành có dấu hoặc từ khóa (“Ngân hàng”, “bán lẻ”, “điện”).
Script tự:

1. Clone/pull repo intelligence vào `.cache/vn-equity-report-intelligence`
   (hoặc dùng checkout sẵn có qua `--intel-dir` / biến môi trường
   `VN_EQUITY_INTEL_DIR`; `--no-pull` để chạy offline với bản đã có).
2. Tạo venv `.cache/intel-venv` và cài `requirements.txt` của repo
   intelligence nếu Python hiện tại thiếu thư viện crawl/trích xuất.
3. Crawl báo cáo **ngành** (`--category industry --sectors <id>`) từ các
   nguồn đã chọn. Mặc định `vietstock,cafef` — hai nguồn tổng hợp đã kiểm
   chứng đường báo cáo ngành. Mở rộng bằng `--sources` sang các nguồn seed
   đã kiểm chứng trong registry intelligence (`ssi`, `hsc`, `vndirect`,
   `vcbs`, và phần công khai của `vietcap`, `tcbs`); nguồn `candidate_seed`
   chỉ dùng khi đã probe bằng `sources doctor` ở repo intelligence. Một
   nguồn lỗi/giới hạn tốc độ không dừng các nguồn còn lại. Ứng viên báo cáo
   ngành crawl mới thấy trang chi tiết (`detail_only` — thường gặp vì ngân
   sách trang listing bị ăn vào trang chi tiết doanh nghiệp) được script tự
   nạp tiếp vào discovery bundle của repo intelligence để tải PDF từ chính
   URL chi tiết đó (Vietstock `/downloadedoc/{id}`, CafeF trích PDF mediacdn
   trong HTML trang report; không đoán URL, không lách đăng nhập/paywall).
4. Trích xuất các PDF ngành vừa tải thành JSON (khuyến nghị ghi nhận, dòng
   dự phóng, tín hiệu động lực/rủi ro, cấu trúc mục, thiếu dữ kiện) vào
   `.cache/intake/<sector>/knowledge/<sector>/reports/`, không ghi đè kho
   kiến thức chung của repo intelligence.
5. Học giọng văn từ text đã trích: hồ sơ giọng ngành
   `knowledge/<sector>/VOICE_PROFILE.md` và hồ sơ tổng `VOICE_PROFILE_TONG.md`
   trong thư mục intake.
6. Sinh `SECTOR_BRIEF.md` và `intake_manifest.json` (ngành, commit
   intelligence đã dùng, nguồn đã thử, mã thoát từng bước, số báo cáo, đường
   dẫn đầu ra) để lần sau biết brief được sinh từ dữ kiện nào, lúc nào.

Mã thoát: `0` có ít nhất một báo cáo ngành đã trích xuất; `3` intake chạy
xong nhưng chưa có báo cáo nào cho ngành đó (brief vẫn được sinh và nêu cách
mở rộng); `2` lỗi nhận diện ngành/clone/thư viện.

## Hợp đồng đầu ra — agent dùng thế nào

| Đầu ra trong `.cache/intake/<sector>/` | Dùng vào bước nào của flow báo cáo |
|---|---|
| `SECTOR_BRIEF.md` mục 1 (danh mục báo cáo nguồn, ngày, khuyến nghị ghi nhận) | Kiểm tra độ mới và độ phủ trước Sector Profile; khuyến nghị nguồn chỉ để đối soát, không phải quan điểm nhà |
| `SECTOR_BRIEF.md` mục 2–3 (tín hiệu động lực/rủi ro) | Nguyên liệu thô cho động lực ngành, luận điểm T1–T4 và phần rủi ro; phải đối soát với nguồn gốc và viết lại, không chép câu chữ |
| `SECTOR_BRIEF.md` mục 4 (dòng dự phóng trích xuất) | Đối soát dự phóng nhà với mặt bằng dự phóng của thị trường; ghi rõ giả định nào khác và vì sao |
| `SECTOR_BRIEF.md` mục 5 (cấu trúc mục thường gặp) | Tham chiếu trình tự lập luận khi lập Slide Plan; cấu trúc trang vẫn theo `standards/04-flow-bao-cao.md` |
| `SECTOR_BRIEF.md` mục 6 (thiếu dữ kiện) | Danh sách việc bổ sung từ nguồn gốc trước khi viết; chưa bổ sung được thì ghi rõ chưa kiểm chứng |
| `knowledge/<sector>/VOICE_PROFILE.md`, `VOICE_PROFILE_TONG.md` | Giọng văn: độ dài câu, mật độ số, từ nối nhân quả, trình tự cấu trúc, khung câu trừu tượng; áp cùng quy chuẩn hành văn `standards/01-quy-chuan-hanh-van.md`, quy chuẩn nhà thắng khi xung đột |
| `knowledge/<sector>/reports/*.json` | Tra cứu chi tiết từng báo cáo nguồn khi brief chưa đủ (trường trống = chưa đọc được, không tự điền) |
| `intake_manifest.json` | Truy vết phiên bản dữ kiện; quyết định có cần chạy lại intake hay không |

Mẫu đối soát Sector Profile dựng từ brief: `templates/mau-sector-brief.md`.

## Khi intake ra ít hoặc 0 báo cáo

Không viết luận điểm ngành từ trí nhớ. Theo thứ tự:

1. Mở rộng `--sources` sang nguồn seed đã kiểm chứng và tăng
   `--max-reports`/`--max-pages` trong giới hạn lịch sự của registry.
2. Dùng discovery bundle của repo intelligence: agent/trình duyệt phát hiện
   ID/URL báo cáo ngành thật (ví dụ Vietstock `GET /downloadedoc/{id}`), ghi
   discovery JSON rồi chạy lệnh `bundle --sector <id>` của repo đó, sau đó
   chạy lại intake với `--skip-crawl`.
3. Xin tài liệu nguồn gốc từ người dùng (báo cáo ngành, thống kê, mô hình)
   và ghi rõ trong bàn giao phần nào chưa có báo cáo nguồn đối soát.

Giới hạn đã biết của đường crawl: listing CafeF/Vietstock chỉ hiện nhóm báo
cáo mới nhất, báo cáo ngành cũ hơn có thể không xuất hiện trong listing;
ngày báo cáo đôi khi không đọc được từ metadata/trích xuất nên phải kiểm tra
độ mới bằng mắt trên PDF trước khi dùng lại kết luận cũ.

## Ranh giới

- Chỉ tài liệu công khai, delay theo registry của repo intelligence; không
  vượt CAPTCHA/đăng nhập/paywall. Gặp 401/403/429 dạng giới hạn tốc độ thì
  dừng nguồn đó.
- Không sao chép nguyên văn, không lấy khuyến nghị/giá mục tiêu của nguồn
  làm quan điểm nhà, không nêu tên công ty chứng khoán nguồn trên báo cáo
  xuất bản; truy vết nguồn chỉ nằm trong brief/manifest nội bộ.
- Không commit `.cache/`, PDF/text toàn văn của bên thứ ba hay brief intake
  lên repo này (`.gitignore` đã chặn). Repo này chỉ chứa chuẩn, skill, mẫu
  và lớp tích hợp dạng code/text.
- Cập nhật cơ chế đầu vào = sửa repo intelligence rồi chạy lại intake để
  pull bản mới; không sửa bản clone trong `.cache/`.
