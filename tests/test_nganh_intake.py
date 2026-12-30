# -*- coding: utf-8 -*-
"""Kiểm thử offline cho scripts/nganh_intake.py (không crawl thật)."""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "nganh_intake", ROOT / "scripts" / "nganh_intake.py")
intake = importlib.util.module_from_spec(spec)
sys.modules["nganh_intake"] = intake
spec.loader.exec_module(intake)


def test_resolve_sector_by_id_name_and_keyword():
    sectors = intake.SECTORS_FALLBACK
    assert intake.resolve_sector("ngan-hang", sectors)["id"] == "ngan-hang"
    assert intake.resolve_sector("Ngân hàng", sectors)["id"] == "ngan-hang"
    assert intake.resolve_sector("bán lẻ", sectors)["id"] == "ban-le-tieu-dung"
    assert intake.resolve_sector("ban le", sectors)["id"] == "ban-le-tieu-dung"
    assert intake.resolve_sector("điện", sectors)["id"] == "dien-tien-ich"
    assert intake.resolve_sector("bất động sản", sectors)["id"] == "bat-dong-san-nha-o"
    assert intake.resolve_sector("khu công nghiệp", sectors)["id"] == "khu-cong-nghiep"


def test_resolve_sector_unknown_raises():
    try:
        intake.resolve_sector("ngành không tồn tại xyz", intake.SECTORS_FALLBACK)
    except ValueError as exc:
        assert "ngan-hang" in str(exc)
    else:
        raise AssertionError("phải báo lỗi với ngành không nhận diện được")


def test_parse_sectors_yaml(tmp_path):
    path = tmp_path / "sectors.yaml"
    path.write_text(
        "sectors:\n"
        "- id: ngan-hang\n"
        "  name: Ngân hàng\n"
        "  keywords:\n"
        "  - ngân hàng\n"
        "  - NIM\n"
        "- id: ban-le-tieu-dung\n"
        "  name: Bán lẻ & tiêu dùng\n"
        "  keywords:\n"
        "  - bán lẻ\n",
        encoding="utf-8")
    sectors = intake.parse_sectors_yaml(path)
    assert [s["id"] for s in sectors] == ["ngan-hang", "ban-le-tieu-dung"]
    assert sectors[0]["keywords"] == ["ngân hàng", "NIM"]


def _record(title, url, date="2026-12-24"):
    return {
        "title": title,
        "report_url": url,
        "report_date": date,
        "pages": 7,
        "rating": "Khả Quan",
        "driver_signals": ["Tín dụng tăng trưởng nhờ nhu cầu vốn lưu động."],
        "risk_signals": ["Nợ xấu tăng khi lãi suất neo cao."],
        "forecast_lines": {"loi_nhuan": [{"line": "LNST dự báo tăng 15% YoY."}]},
        "sections_present": {"nganh": True, "du_phong": True, "rui_ro": False},
        "data_gaps": ["Không đọc được thị giá tại ngày báo cáo."],
        "read_warnings": [],
    }


def test_load_records_dedupes_by_url(tmp_path):
    folder = tmp_path / "reports"
    folder.mkdir()
    rec = _record("Báo cáo ngành Ngân hàng", "https://example.invalid/1")
    (folder / "a.json").write_text(json.dumps(rec, ensure_ascii=False), encoding="utf-8")
    (folder / "b.json").write_text(json.dumps(rec, ensure_ascii=False), encoding="utf-8")
    records, used = intake.load_records(folder)
    assert used == folder
    assert len(records) == 1


def test_render_sector_brief_has_contract_sections():
    sector = {"id": "ngan-hang", "name": "Ngân hàng", "keywords": []}
    brief = intake.render_sector_brief(
        sector, [_record("Báo cáo ngành Ngân hàng", "https://example.invalid/1")],
        Path("VOICE_PROFILE.md"), "2026-12-29T11:30:00+07:00")
    for heading in ("## 1. Danh mục báo cáo nguồn",
                    "## 2. Tín hiệu động lực",
                    "## 3. Tín hiệu rủi ro",
                    "## 4. Dòng dự phóng trích xuất",
                    "## 6. Thiếu dữ kiện",
                    "## 7. Việc phải làm tiếp"):
        assert heading in brief
    assert "không nêu tên công ty chứng khoán nguồn" in brief
    assert "Tín dụng tăng trưởng" in brief


def test_collect_detail_only_filters_sector_and_status(tmp_path):
    env = tmp_path / "environments" / "vietstock"
    env.mkdir(parents=True)
    rows = [
        {"status": "detail_only", "sector": "ngan-hang",
         "title": "Báo cáo ngành Ngân hàng Q4/2026",
         "url": "https://finance.vietstock.vn/bao-cao-phan-tich/23630/x.htm",
         "report_date": ""},
        {"status": "downloaded", "sector": "ngan-hang", "title": "Đã tải",
         "url": "https://example.invalid/da-tai", "report_date": "2026-12-01"},
        {"status": "detail_only", "sector": "dien-tien-ich", "title": "Ngành khác",
         "url": "https://example.invalid/dien", "report_date": ""},
        {"status": "detail_only", "sector": "ngan-hang", "title": "EN",
         "url": "https://example.invalid/Trang-thong-tin/hoi-thao-nganh-ngan-hang",
         "report_date": ""},
    ]
    (env / "metadata.json").write_text(
        json.dumps(rows, ensure_ascii=False), encoding="utf-8")
    items = intake.collect_detail_only(tmp_path, ["vietstock"], "ngan-hang", 20)
    assert len(items) == 1
    assert items[0]["kind"] == "sector_analysis"
    assert items[0]["name"].endswith(".pdf")
    assert "23630" in items[0]["url"]


def test_render_sector_brief_empty_warns_not_to_write_from_memory():
    sector = {"id": "cao-su", "name": "Cao su", "keywords": []}
    brief = intake.render_sector_brief(sector, [], None, "2026-12-29T11:30:00+07:00")
    assert "Chưa có báo cáo ngành nào" in brief
    assert "Không viết luận điểm ngành từ trí nhớ" in brief


def test_count_existing_sector_reports_dedupes_and_counts_records(tmp_path):
    intel = tmp_path / "intel"
    folder = intel / "data" / "reports" / "vietstock" / "industry" / "ngan-hang"
    folder.mkdir(parents=True)
    (folder / "a.pdf").write_bytes(b"%PDF-1.4 same")
    (folder / "b.pdf").write_bytes(b"%PDF-1.4 same")
    (folder / "fake.pdf").write_bytes(b"<html>not pdf</html>")
    knowledge_out = tmp_path / "out" / "knowledge"
    reports = knowledge_out / "ngan-hang" / "reports"
    reports.mkdir(parents=True)
    (reports / "old.json").write_text(json.dumps({
        "report_date": "2026-12-01", "title": "Báo cáo cũ",
        "report_url": "https://example.invalid/old",
        "local_file": "/may-cu/old.pdf"}), encoding="utf-8")
    count = intake.count_existing_sector_reports(
        intel, knowledge_out, "ngan-hang", ["vietstock", "cafef"])
    assert count == 2
