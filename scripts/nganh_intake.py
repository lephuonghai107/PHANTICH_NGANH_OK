# -*- coding: utf-8 -*-
"""Intake phân tích ngành: lấy thông tin, dữ liệu và giọng văn từ repo
vn-equity-report-intelligence trước khi dựng báo cáo ngành theo chuẩn repo này.

Luồng: clone/pull repo intelligence vào .cache/ (hoặc dùng checkout sẵn có)
-> crawl báo cáo ngành theo sector -> trích xuất -> học giọng văn
-> sinh SECTOR_BRIEF.md + intake_manifest.json trong .cache/intake/<sector>/.

Chỉ dùng thư viện chuẩn của Python cho phần wrapper; phần crawl/trích xuất
chạy bằng chính CLI của repo intelligence (tự tạo venv trong .cache/ và cài
requirements của repo đó nếu Python hiện tại thiếu thư viện).

Ví dụ:
    python scripts/nganh_intake.py --sector ngan-hang
    python scripts/nganh_intake.py --sector "bán lẻ" --max-reports 20
    python scripts/nganh_intake.py --sector dien-tien-ich --skip-crawl
    python scripts/nganh_intake.py --list-sectors
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parents[1]
INTEL_REPO_URL = "https://github.com/lephuonghai107/vn-equity-report-intelligence"
DEFAULT_CACHE = REPO_ROOT / ".cache"
DEFAULT_SOURCES = "vietstock,cafef"

# Danh mục ngành dự phòng, đồng bộ từ config/sectors.yaml của repo
# intelligence ngày 29/12/2026. Khi đã có checkout intelligence, script đọc
# thẳng config/sectors.yaml của repo đó và danh mục này chỉ để nhận diện
# tên ngành trước khi clone / khi chưa có mạng.
SECTORS_FALLBACK: List[Dict[str, object]] = [
    {"id": "ngan-hang", "name": "Ngân hàng", "keywords": ["ngân hàng", "banking", "tín dụng", "nợ xấu", "CASA", "NIM"]},
    {"id": "bat-dong-san-nha-o", "name": "Bất động sản nhà ở", "keywords": ["bất động sản", "nhà ở", "chung cư", "đất nền", "real estate", "residential"]},
    {"id": "khu-cong-nghiep", "name": "Khu công nghiệp", "keywords": ["khu công nghiệp", "bất động sản khu công nghiệp", "industrial park", "cho thuê đất"]},
    {"id": "ban-le-tieu-dung", "name": "Bán lẻ & tiêu dùng", "keywords": ["bán lẻ", "tiêu dùng", "retail", "consumer", "siêu thị", "thương mại điện tử", "e-commerce"]},
    {"id": "thep-vat-lieu", "name": "Thép & vật liệu xây dựng", "keywords": ["thép", "steel", "xi măng", "cement", "vật liệu xây dựng", "HRC", "tôn mạ"]},
    {"id": "dau-khi", "name": "Dầu khí", "keywords": ["dầu khí", "oil and gas", "lọc hóa dầu", "khí đốt", "giá dầu", "brent"]},
    {"id": "dien-tien-ich", "name": "Điện & tiện ích", "keywords": ["ngành điện", "điện lực", "power", "utilities", "năng lượng tái tạo", "điện gió", "điện mặt trời", "thủy điện", "nhiệt điện"]},
    {"id": "cong-nghe", "name": "Công nghệ", "keywords": ["công nghệ thông tin", "technology", "phần mềm", "software", "chuyển đổi số", "bán dẫn", "semiconductor"]},
    {"id": "det-may", "name": "Dệt may", "keywords": ["dệt may", "textile", "garment", "may mặc", "sợi", "đơn hàng may"]},
    {"id": "thuy-san", "name": "Thủy sản", "keywords": ["thủy sản", "seafood", "tôm", "cá tra", "xuất khẩu thủy sản"]},
    {"id": "hang-khong-logistics-cang", "name": "Hàng không, logistics & cảng biển", "keywords": ["hàng không", "aviation", "logistics", "cảng biển", "seaport", "vận tải biển", "shipping", "container"]},
    {"id": "chung-khoan", "name": "Chứng khoán", "keywords": ["ngành chứng khoán", "công ty chứng khoán", "securities sector", "brokerage", "thanh khoản thị trường"]},
    {"id": "xay-dung-ha-tang", "name": "Xây dựng & hạ tầng", "keywords": ["xây dựng", "construction", "hạ tầng", "infrastructure", "đầu tư công", "cao tốc", "cầu đường"]},
    {"id": "duoc-y-te", "name": "Dược & y tế", "keywords": ["dược phẩm", "pharmaceutical", "y tế", "healthcare", "bệnh viện", "thuốc"]},
    {"id": "phan-bon-hoa-chat", "name": "Phân bón & hóa chất", "keywords": ["phân bón", "fertilizer", "hóa chất", "chemical", "ure", "DAP", "soda"]},
    {"id": "giay-bao-bi", "name": "Giấy & bao bì", "keywords": ["ngành giấy", "bao bì", "paper and packaging", "packaging", "giấy bao bì", "carton"]},
    {"id": "cao-su", "name": "Cao su", "keywords": ["cao su", "rubber", "mủ cao su", "lốp xe", "săm lốp"]},
    {"id": "thuc-pham-do-uong", "name": "Thực phẩm & đồ uống", "keywords": ["thực phẩm", "đồ uống", "food and beverage", "F&B", "bia", "sữa", "đường"]},
    {"id": "bao-hiem", "name": "Bảo hiểm", "keywords": ["bảo hiểm", "insurance", "phi nhân thọ", "nhân thọ"]},
    {"id": "o-to-phu-tung", "name": "Ô tô & phụ tùng", "keywords": ["ô tô", "automobile", "auto sector", "phụ tùng ô tô", "xe điện"]},
]


def normalize(text: str) -> str:
    """Bỏ dấu tiếng Việt, hạ chữ thường, gộp ký tự không phải chữ/số thành khoảng trắng."""
    text = (text or "").replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFD", text)
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    text = re.sub(r"[^a-z0-9]+", " ", text.lower())
    return " ".join(text.split())


def parse_sectors_yaml(path: Path) -> List[Dict[str, object]]:
    """Đọc config/sectors.yaml của repo intelligence bằng parser tối giản
    đúng format file đó (id/name/keywords), không cần PyYAML ở wrapper."""
    sectors: List[Dict[str, object]] = []
    current: Optional[Dict[str, object]] = None
    in_keywords = False
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        m = re.match(r"^-\s+id:\s*(\S+)\s*$", line)
        if m:
            current = {"id": m.group(1), "name": m.group(1), "keywords": []}
            sectors.append(current)
            in_keywords = False
            continue
        if current is None:
            continue
        m = re.match(r"^\s+name:\s*(.+?)\s*$", line)
        if m:
            current["name"] = m.group(1).strip("'\"")
            in_keywords = False
            continue
        if re.match(r"^\s+keywords:\s*$", line):
            in_keywords = True
            continue
        m = re.match(r"^\s+-\s+(.+?)\s*$", line)
        if m and in_keywords:
            current["keywords"].append(m.group(1).strip("'\""))  # type: ignore[union-attr]
    return sectors


def resolve_sector(query: str, sectors: List[Dict[str, object]]) -> Dict[str, object]:
    """Nhận diện ngành từ id (ngan-hang), tên (Ngân hàng) hoặc từ khóa (bán lẻ)."""
    q = normalize(query)
    if not q:
        raise ValueError("Chưa nêu ngành cần phân tích.")
    for s in sectors:
        if query.strip() == s["id"] or q == normalize(str(s["id"])):
            return s
    for s in sectors:
        if q == normalize(str(s["name"])):
            return s
    exact_kw = [s for s in sectors
                if any(q == normalize(str(k)) for k in s.get("keywords", []))]  # type: ignore[union-attr]
    if len(exact_kw) == 1:
        return exact_kw[0]
    if len(exact_kw) > 1:
        raise ValueError("Từ khóa khớp nhiều ngành: "
                         + ", ".join(str(s["id"]) for s in exact_kw)
                         + ". Hãy nêu rõ id ngành.")
    # Khớp một phần theo tên ngành: mọi token của truy vấn nằm trong tên.
    q_tokens = set(q.split())
    partial = [s for s in sectors
               if q_tokens and q_tokens <= set(normalize(str(s["name"])).split())]
    if len(partial) == 1:
        return partial[0]
    if len(partial) > 1:
        raise ValueError("Tên ngành khớp nhiều ngành: "
                         + ", ".join(str(s["id"]) for s in partial)
                         + ". Hãy nêu rõ id ngành.")
    known = ", ".join(str(s["id"]) for s in sectors)
    raise ValueError(f"Không nhận diện được ngành '{query}'. Các id ngành hiện có: {known}")


def run(cmd: List[str], cwd: Optional[Path] = None,
        env: Optional[Dict[str, str]] = None) -> int:
    print("+", " ".join(cmd), flush=True)
    try:
        return subprocess.run(cmd, cwd=str(cwd) if cwd else None, env=env).returncode
    except OSError as exc:
        print(f"  Không chạy được lệnh: {exc}")
        return 127


def ensure_intel_dir(args: argparse.Namespace, cache: Path) -> Optional[Path]:
    """Checkout sẵn có (--intel-dir / biến môi trường) hoặc clone/pull vào .cache/."""
    explicit = args.intel_dir or os.environ.get("VN_EQUITY_INTEL_DIR", "")
    if explicit:
        path = Path(explicit).expanduser()
        if (path / "src" / "report_intel" / "cli.py").exists():
            if args.pull and (path / ".git").exists():
                run(["git", "-C", str(path), "pull", "--ff-only"])
            return path
        print(f"Thư mục intelligence không hợp lệ (thiếu src/report_intel/cli.py): {path}")
        return None
    path = cache / "vn-equity-report-intelligence"
    if (path / "src" / "report_intel" / "cli.py").exists():
        if not args.no_pull and (path / ".git").exists():
            if run(["git", "-C", str(path), "pull", "--ff-only"]) != 0:
                print("  Pull không thành công, dùng bản checkout hiện có trong .cache/.")
        return path
    cache.mkdir(parents=True, exist_ok=True)
    if run(["git", "clone", "--depth", "50", INTEL_REPO_URL, str(path)]) != 0:
        print(f"Clone {INTEL_REPO_URL} không thành công. Kiểm tra mạng/git, "
              "hoặc chỉ định --intel-dir tới checkout sẵn có.")
        return None
    return path


def _python_has_deps(python: str) -> bool:
    try:
        return subprocess.run(
            [python, "-c", "import requests, bs4, pypdf, yaml"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
    except OSError:
        return False


def ensure_python(cache: Path, intel_dir: Path) -> Optional[str]:
    """Python chạy CLI intelligence: ưu tiên Python hiện tại, thiếu thư viện
    thì tạo venv riêng trong .cache/ và cài requirements của repo intelligence."""
    if _python_has_deps(sys.executable):
        return sys.executable
    venv = cache / "intel-venv"
    python = venv / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not python.exists():
        if run([sys.executable, "-m", "venv", str(venv)]) != 0:
            print("Không tạo được venv. Cài tay: "
                  "python -m pip install -r <intelligence>/requirements.txt")
            return None
    if not _python_has_deps(str(python)):
        req = intel_dir / "requirements.txt"
        if run([str(python), "-m", "pip", "install", "-U", "-r", str(req)]) != 0:
            print(f"Cài thư viện từ {req} không thành công.")
            return None
    return str(python)


def intel_env(intel_dir: Path) -> Dict[str, str]:
    env = dict(os.environ)
    src = str(intel_dir / "src")
    env["PYTHONPATH"] = src + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    env.setdefault("PYTHONIOENCODING", "utf-8")
    return env


def collect_detail_only(intel_dir: Path, sources: List[str], sector_id: str,
                        cap: int) -> List[Dict[str, object]]:
    """Ứng viên báo cáo ngành crawl thấy trang chi tiết nhưng chưa tải được PDF.

    Listing CafeF/Vietstock ăn ngân sách trang vào trang chi tiết doanh
    nghiệp nên báo cáo ngành thường dừng ở trạng thái detail_only; lớp
    discovery bundle của repo intelligence tải tiếp từ chính URL chi tiết đó
    (Vietstock /downloadedoc/{id}, CafeF trích PDF mediacdn trong HTML).
    """
    items: List[Dict[str, object]] = []
    seen = set()
    for source in sources:
        meta_path = intel_dir / "environments" / source / "metadata.json"
        if not meta_path.exists():
            continue
        try:
            rows = json.loads(meta_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        for row in rows if isinstance(rows, list) else []:
            if not isinstance(row, dict):
                continue
            url = str(row.get("url") or row.get("file_url") or "").strip()
            if (row.get("status") != "detail_only" or row.get("sector") != sector_id
                    or not url or url in seen):
                continue
            # Lọc trang tin tức/trang điều hướng khớp từ khóa ngành nhưng không
            # phải báo cáo (ví dụ trang tin Vietcombank tiêu đề "EN"/"VI" khớp
            # "ngành ngân hàng" trong URL): tiêu đề quá ngắn và URL không chứa
            # dấu hiệu trang báo cáo thì bỏ, tránh ăn ngân sách bundle.
            title_norm = normalize(str(row.get("title") or ""))
            url_norm = normalize(url)
            report_like = any(k in url_norm for k in
                              ("bao cao", "report", "research", "phan tich"))
            if len(title_norm) < 15 and not report_like:
                continue
            seen.add(url)
            title = str(row.get("title") or "Báo cáo ngành")
            date = str(row.get("report_date") or "").strip()
            slug = normalize(title).replace(" ", "_")[:80] or "bao_cao_nganh"
            items.append({
                "source": source,
                "kind": "sector_analysis",
                "sector": sector_id,
                "title": title,
                "url": url,
                "date": date or None,
                "name": f"{date}_{slug}.pdf" if date else f"{slug}.pdf",
            })
            if len(items) >= cap:
                return items
    return items


def write_bundle_metadata_bridge(intel_dir: Path, entries: List[Dict[str, object]],
                                 sector_id: str) -> None:
    """Ghi metadata cho PDF bundle tải về theo đúng hợp đồng environments/*/metadata.json
    mà lệnh extract của repo intelligence đọc, để bản trích xuất mang đúng
    ngành/tiêu đề/URL thay vì rơi vào nhóm _chung."""
    env_dir = intel_dir / "environments" / "bundle"
    env_dir.mkdir(parents=True, exist_ok=True)
    meta_path = env_dir / "metadata.json"
    rows: List[Dict[str, object]] = []
    if meta_path.exists():
        try:
            loaded = json.loads(meta_path.read_text(encoding="utf-8"))
            rows = loaded if isinstance(loaded, list) else []
        except (OSError, json.JSONDecodeError):
            rows = []
    by_file = {str(r.get("local_file")): r for r in rows if isinstance(r, dict)}
    for entry in entries:
        path = str(entry.get("path") or "")
        if entry.get("access_level") != "full_text" or not path:
            continue
        by_file[path] = {
            "status": "downloaded",
            "category": "industry",
            "sector": sector_id,
            "ticker": "",
            "title": entry.get("title") or Path(path).stem,
            "report_date": entry.get("date") or "",
            "source_id": entry.get("source") or "bundle",
            "url": entry.get("url") or "",
            "file_url": entry.get("pdf_url") or "",
            "local_file": path,
        }
    meta_path.write_text(
        json.dumps(list(by_file.values()), ensure_ascii=False, indent=2),
        encoding="utf-8")


def intel_commit(intel_dir: Path) -> str:
    if not (intel_dir / ".git").exists():
        return "không rõ (checkout không có .git)"
    try:
        out = subprocess.run(["git", "-C", str(intel_dir), "rev-parse", "HEAD"],
                             capture_output=True, text=True, timeout=15)
        return out.stdout.strip() or "không rõ"
    except (OSError, subprocess.SubprocessError):
        return "không rõ"


def load_records(*dirs: Path) -> Tuple[List[Dict[str, object]], Optional[Path]]:
    """Đọc JSON trích xuất của ngành, ưu tiên thư mục đầu tiên có dữ liệu.
    Khử trùng theo URL báo cáo, thiếu URL thì theo tiêu đề chuẩn hóa + ngày."""
    for folder in dirs:
        if not folder or not folder.exists():
            continue
        records: List[Dict[str, object]] = []
        seen = set()
        for path in sorted(folder.glob("*.json")):
            try:
                rec = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            if not isinstance(rec, dict):
                continue
            key = str(rec.get("report_url") or "").strip() or (
                normalize(str(rec.get("title") or "")) + "|" + str(rec.get("report_date") or ""))
            if key in seen:
                continue
            seen.add(key)
            records.append(rec)
        if records:
            records.sort(key=lambda r: (str(r.get("report_date") or ""), str(r.get("title") or "")),
                         reverse=True)
            return records, folder
    return [], None


def _clean(text: object, limit: int = 520) -> str:
    s = " ".join(unicodedata.normalize("NFC", str(text or "")).split())
    return s if len(s) <= limit else s[:limit].rstrip() + "…"


def _signals(records: List[Dict[str, object]], field: str, per_report: int = 3) -> List[str]:
    out: List[str] = []
    seen = set()
    for rec in records:
        values = rec.get(field) or []
        if isinstance(values, str):
            values = [values]
        taken = 0
        for value in values:  # type: ignore[union-attr]
            s = _clean(value)
            key = normalize(s)[:160]
            if not s or key in seen:
                continue
            seen.add(key)
            out.append(s)
            taken += 1
            if taken >= per_report:
                break
    return out


def render_sector_brief(sector: Dict[str, object], records: List[Dict[str, object]],
                        voice_path: Optional[Path], generated_at: str) -> str:
    name, sid = str(sector["name"]), str(sector["id"])
    dates = sorted(str(r.get("report_date")) for r in records if r.get("report_date"))
    lines: List[str] = [
        f"# Sector brief nội bộ — {name} (`{sid}`)",
        "",
        "> File làm việc nội bộ sinh từ repo vn-equity-report-intelligence. "
        "Số liệu, khuyến nghị và tín hiệu dưới đây là của báo cáo nguồn, dùng để "
        "đối soát và học cách lập luận/giọng văn. Không sao chép nguyên văn, "
        "không lấy khuyến nghị/giá mục tiêu của nguồn làm quan điểm nhà, "
        "không nêu tên công ty chứng khoán nguồn trên báo cáo/slide xuất bản.",
        "",
        f"- Sinh lúc: {generated_at}",
        f"- Số báo cáo ngành đã trích xuất: {len(records)}",
        f"- Khoảng ngày báo cáo đọc được: "
        + (f"{dates[0]} đến {dates[-1]}" if dates else "chưa đọc được ngày báo cáo nào"),
        f"- Hồ sơ giọng văn ngành: {voice_path if voice_path else 'chưa sinh (chạy lại không có --skip-voice)'}",
        "",
        "## 1. Danh mục báo cáo nguồn",
        "",
    ]
    if not records:
        lines += [
            "Chưa có báo cáo ngành nào được trích xuất cho ngành này. "
            "Không viết luận điểm ngành từ trí nhớ: chạy crawl không có "
            "`--skip-crawl`, mở rộng `--sources`, dùng discovery bundle của "
            "repo intelligence, hoặc xin tài liệu nguồn gốc từ người dùng.",
            "",
        ]
    for i, rec in enumerate(records, 1):
        title = _clean(rec.get("title") or "(chưa đọc được tiêu đề)", 220)
        date = str(rec.get("report_date") or "chưa đọc được ngày")
        pages = rec.get("pages") or "?"
        rating = rec.get("rating") or "chưa đọc được"
        url = str(rec.get("report_url") or "").strip()
        lines.append(f"{i}. **{title}** — {date}, {pages} trang, "
                     f"khuyến nghị nguồn ghi nhận: {rating} (tham chiếu đối soát).")
        if url:
            lines.append(f"   - Nguồn truy vết nội bộ: {url}")
    for heading, field in (("## 2. Tín hiệu động lực ghi nhận từ báo cáo nguồn", "driver_signals"),
                           ("## 3. Tín hiệu rủi ro ghi nhận từ báo cáo nguồn", "risk_signals")):
        lines += ["", heading, ""]
        signals = _signals(records, field)
        lines += [f"- {s}" for s in signals] or ["- Chưa trích được tín hiệu nào; đọc trực tiếp PDF nguồn trước khi viết."]
    lines += ["", "## 4. Dòng dự phóng trích xuất (đối soát, không phải dự phóng nhà)", ""]
    forecast: List[str] = []
    seen = set()
    for rec in records:
        raw = rec.get("forecast_lines") or {}
        items = raw.values() if isinstance(raw, dict) else [raw]
        for group in items:
            rows = group if isinstance(group, list) else [group]
            for row in rows:
                text = row.get("line") if isinstance(row, dict) else row
                s = _clean(text, 420)
                key = normalize(s)[:160]
                if s and key not in seen:
                    seen.add(key)
                    forecast.append(s)
    lines += [f"- {s}" for s in forecast[:30]] or [
        "- Chưa trích được dòng dự phóng nào; bổ sung từ báo cáo tài chính/mô hình nhà."]
    sections: Counter = Counter()
    for rec in records:
        present = rec.get("sections_present") or {}
        if isinstance(present, dict):
            for key, ok in present.items():
                if ok:
                    sections[str(key)] += 1
    lines += ["", "## 5. Cấu trúc mục thường gặp ở báo cáo nguồn", ""]
    lines += [f"- `{k}`: {v}/{len(records)} báo cáo" for k, v in sections.most_common()] or [
        "- Chưa đủ dữ kiện cấu trúc."]
    gaps: List[str] = []
    for rec in records:
        for gap in (rec.get("data_gaps") or []):  # type: ignore[union-attr]
            s = _clean(gap, 300)
            if s and s not in gaps:
                gaps.append(s)
        for warn in (rec.get("read_warnings") or []):  # type: ignore[union-attr]
            s = _clean(warn, 300)
            if s and s not in gaps:
                gaps.append(s)
    if records and not dates:
        gaps.append("Chưa đọc được ngày của báo cáo nguồn; kiểm tra độ mới trước khi dùng kết luận cũ.")
    lines += ["", "## 6. Thiếu dữ kiện phải bổ sung từ nguồn gốc", ""]
    lines += [f"- {g}" for g in gaps] or ["- Không ghi nhận thiếu dữ kiện khi trích xuất; vẫn đối soát số trọng yếu với nguồn gốc."]
    lines += [
        "",
        "## 7. Việc phải làm tiếp trước khi viết báo cáo ngành",
        "",
        "1. Đọc hồ sơ giọng văn ngành và `VOICE_PROFILE_TONG.md` của repo intelligence; "
        "học trình tự lập luận, mật độ số và khung câu trừu tượng, viết lại bằng số liệu của mình.",
        "2. Đối soát mọi số trọng yếu trong brief với nguồn gốc (báo cáo tài chính, "
        "công bố thông tin, thống kê ngành, mô hình nhà); số của nguồn chỉ là tham chiếu.",
        "3. Dựng Sector Profile rồi Slide Plan theo `standards/04-flow-bao-cao.md`; "
        "mỗi số liệu/ý một trang chủ, dữ liệu doanh nghiệp chỉ là ví dụ đại diện có nêu tên.",
        "4. Phân biệt thực tế / dự phóng / giả định / chưa kiểm chứng; rủi ro ở phần riêng "
        "với ngưỡng kích hoạt cụ thể.",
        "5. Chạy checklist trước bàn giao trên chính file xuất.",
        "",
    ]
    return "\n".join(lines)



def count_existing_sector_reports(intel_dir: Path, knowledge_out: Path,
                                  sector_id: str, sources) -> int:
    """Đếm báo cáo ngành đã có trong kho, khử trùng nội dung.

    Gồm PDF hợp lệ trong data/reports/<nguồn>/industry/<ngành>/ và
    bundle/industry/<ngành>/, cộng record đã trích xuất. Dữ liệu đã có
    thì sử dụng lại, không crawl/tải mới (chốt 30/12/2026).
    """
    seen = set()
    folders = [intel_dir / "data" / "reports" / src / "industry" / sector_id
               for src in sources]
    folders.append(intel_dir / "data" / "reports" / "bundle" / "industry"
                   / sector_id)
    file_names = set()
    for folder in folders:
        if not folder.exists():
            continue
        for path in sorted(folder.glob("*.pdf")):
            try:
                data = path.read_bytes()
            except OSError:
                continue
            if len(data) > 0 and data[:5] == b"%PDF-":
                seen.add(hashlib.sha256(data).hexdigest())
                file_names.add(path.name)
    for reports_dir in (knowledge_out / sector_id / "reports",
                        intel_dir / "knowledge" / sector_id / "reports"):
        if not reports_dir.exists():
            continue
        for path in sorted(reports_dir.glob("*.json")):
            try:
                record = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            if not isinstance(record, dict):
                continue
            sha = str(record.get("source_sha256") or "")
            if sha and sha in seen:
                continue
            local_file = str(record.get("local_file") or "")
            if local_file and Path(local_file).name in file_names:
                continue
            identity = sha or "|".join(
                str(record.get(k) or "")
                for k in ("report_date", "title", "report_url"))
            if identity.strip("|"):
                seen.add(f"record:{identity}")
    return len(seen)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Intake ngành từ vn-equity-report-intelligence: crawl báo cáo ngành, "
                    "trích xuất dữ liệu, học giọng văn, sinh SECTOR_BRIEF.md.")
    parser.add_argument("--sector", default="",
                        help="Id ngành (ngan-hang) hoặc tên/từ khóa (\"Ngân hàng\", \"bán lẻ\")")
    parser.add_argument("--list-sectors", action="store_true", help="Liệt kê id ngành rồi thoát")
    parser.add_argument("--sources", default=DEFAULT_SOURCES,
                        help=f"Nguồn crawl, cách nhau dấu phẩy (mặc định {DEFAULT_SOURCES}; "
                             "mở rộng được sang ssi,hsc,vndirect,vcbs,... theo registry intelligence)")
    parser.add_argument("--max-reports", type=int, default=20, help="Số báo cáo tối đa mỗi nguồn")
    parser.add_argument("--max-pages", type=int, default=10, help="Số trang listing tối đa mỗi nguồn")
    parser.add_argument("--dry-run", action="store_true",
                        help="Chỉ liệt kê ứng viên crawl, không tải; vẫn sinh brief từ kho đã có")
    parser.add_argument("--skip-crawl", action="store_true", help="Không crawl, dùng kho báo cáo đã tải")
    parser.add_argument("--refresh", action="store_true",
                        help="Quét lại nguồn tìm báo cáo ngành mới hơn; mặc định dùng lại kho đã có khi đã đủ --max-reports")
    parser.add_argument("--skip-extract", action="store_true", help="Không trích xuất lại, dùng JSON đã có")
    parser.add_argument("--skip-voice", action="store_true", help="Không học lại giọng văn")
    parser.add_argument("--intel-dir", default="",
                        help="Checkout vn-equity-report-intelligence sẵn có "
                             "(hoặc biến môi trường VN_EQUITY_INTEL_DIR)")
    parser.add_argument("--cache-dir", default=str(DEFAULT_CACHE),
                        help="Thư mục cache clone/venv/intake (mặc định .cache/ của repo này)")
    parser.add_argument("--out", default="",
                        help="Thư mục xuất intake (mặc định .cache/intake/<sector>/)")
    parser.add_argument("--no-pull", action="store_true", help="Không pull bản intelligence mới nhất")
    parser.add_argument("--pull", action="store_true",
                        help="Pull cả khi dùng checkout sẵn có qua --intel-dir")
    args = parser.parse_args(argv)

    cache = Path(args.cache_dir).expanduser()
    if args.list_sectors:
        for s in SECTORS_FALLBACK:
            print(f"{s['id']:<28}{s['name']}")
        return 0
    if not args.sector:
        parser.error("cần --sector (hoặc --list-sectors)")
    try:
        sector = resolve_sector(args.sector, SECTORS_FALLBACK)
    except ValueError as exc:
        print(exc)
        return 2
    sid = str(sector["id"])

    intel_dir = ensure_intel_dir(args, cache)
    if intel_dir is None:
        return 2
    sectors_file = intel_dir / "config" / "sectors.yaml"
    if sectors_file.exists():
        live = parse_sectors_yaml(sectors_file)
        match = [s for s in live if s["id"] == sid]
        if match:
            sector = match[0]
        else:
            print(f"Cảnh báo: id ngành '{sid}' không còn trong config/sectors.yaml "
                  "của repo intelligence; kiểm tra lại danh mục ngành ở repo đó.")

    out_dir = Path(args.out).expanduser() if args.out else cache / "intake" / sid
    knowledge_out = out_dir / "knowledge"
    out_dir.mkdir(parents=True, exist_ok=True)
    env = intel_env(intel_dir)
    steps: Dict[str, object] = {}

    need_cli = not (args.skip_crawl and args.skip_extract and args.skip_voice)
    python = ensure_python(cache, intel_dir) if need_cli else None
    if need_cli and python is None:
        return 2

    sources = [s.strip() for s in args.sources.split(",") if s.strip()]
    existing_reports = count_existing_sector_reports(
        intel_dir, knowledge_out, sid, sources)
    reuse_only = (not args.skip_crawl and not args.dry_run
                  and not args.refresh and args.max_reports > 0
                  and existing_reports >= args.max_reports)
    if reuse_only:
        print(f"[DÙNG LẠI] Ngành {sid} đã có {existing_reports} báo cáo "
              f"trong kho (mục tiêu {args.max_reports}), bỏ qua crawl/tải "
              "mới. Thêm --refresh nếu muốn kiểm tra báo cáo mới hơn.")
        steps["crawl"] = "reused_existing"
    if not args.skip_crawl and not reuse_only and python:
        crawl_results = {}
        for source in sources:
            cmd = [python, "-m", "report_intel.cli", "crawl", "--source", source,
                   "--category", "industry", "--sectors", sid,
                   "--max-reports", str(args.max_reports),
                   "--max-pages", str(args.max_pages)]
            if args.dry_run:
                cmd.append("--dry-run")
            crawl_results[source] = run(cmd, cwd=intel_dir, env=env)
        steps["crawl"] = crawl_results

        # Lớp hai: ứng viên detail_only của ngành được tải tiếp bằng discovery
        # bundle của repo intelligence từ chính URL chi tiết đã phát hiện.
        if not args.dry_run:
            items = collect_detail_only(intel_dir, sources, sid, args.max_reports)
            if items:
                discovery_path = out_dir / "discovery.json"
                discovery_path.write_text(
                    json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
                bundle_out = intel_dir / "data" / "reports" / "bundle" / "industry" / sid
                steps["bundle_detail_only"] = run(
                    [python, "-m", "report_intel.cli", "bundle",
                     "--input", str(discovery_path), "--sector", sid,
                     "--out", str(bundle_out)], cwd=intel_dir, env=env)
                manifest_path = bundle_out / "manifest.json"
                if manifest_path.exists():
                    try:
                        bundle_manifest = json.loads(
                            manifest_path.read_text(encoding="utf-8"))
                        write_bundle_metadata_bridge(
                            intel_dir, bundle_manifest.get("entries") or [], sid)
                    except (OSError, json.JSONDecodeError):
                        pass

    if not args.skip_extract and python:
        sector_dirs = [intel_dir / "data" / "reports" / s / "industry" / sid for s in sources]
        sector_dirs.append(intel_dir / "data" / "reports" / "bundle" / "industry" / sid)
        existing = [d for d in sector_dirs if d.exists() and any(d.glob("*.pdf"))]
        extract_results = {}
        if existing:
            for folder in existing:
                extract_results[str(folder)] = run(
                    [python, "-m", "report_intel.cli", "extract", "--all",
                     "--output", str(folder), "--knowledge", str(knowledge_out)],
                    cwd=intel_dir, env=env)
        else:
            extract_results["default"] = run(
                [python, "-m", "report_intel.cli", "extract", "--all",
                 "--knowledge", str(knowledge_out)], cwd=intel_dir, env=env)
        steps["extract"] = extract_results

    if not args.skip_voice and python:
        steps["learn_voice"] = run(
            [python, "-m", "report_intel.cli", "learn-voice", "--all",
             "--knowledge", str(knowledge_out)], cwd=intel_dir, env=env)

    records, records_dir = load_records(
        knowledge_out / sid / "reports",
        intel_dir / "knowledge" / sid / "reports")
    voice_candidates = [knowledge_out / sid / "VOICE_PROFILE.md",
                        intel_dir / "knowledge" / sid / "VOICE_PROFILE.md"]
    voice_path = next((p for p in voice_candidates if p.exists()), None)
    try:
        from zoneinfo import ZoneInfo
        generated_at = datetime.now(ZoneInfo("Asia/Saigon")).isoformat(timespec="seconds")
    except Exception:
        from datetime import timedelta, timezone
        generated_at = datetime.now(timezone(timedelta(hours=7))).isoformat(timespec="seconds")
    brief_path = out_dir / "SECTOR_BRIEF.md"
    brief_path.write_text(
        render_sector_brief(sector, records, voice_path, generated_at), encoding="utf-8")
    manifest = {
        "sector_id": sid,
        "sector_name": sector["name"],
        "generated_at": generated_at,
        "intelligence_repo": INTEL_REPO_URL,
        "intelligence_dir": str(intel_dir),
        "intelligence_commit": intel_commit(intel_dir),
        "sources_attempted": [] if (args.skip_crawl or reuse_only) else sources,
        "existing_reports_reused": existing_reports,
        "refresh": bool(args.refresh),
        "dry_run": bool(args.dry_run),
        "steps_return_codes": steps,
        "reports_extracted": len(records),
        "records_dir": str(records_dir) if records_dir else None,
        "sector_brief": str(brief_path),
        "voice_profile": str(voice_path) if voice_path else None,
        "note": "File làm việc nội bộ. Không commit PDF/text toàn văn/brief chứa "
                "truy vết nguồn lên repo; không nêu tên CTCK nguồn trên báo cáo xuất bản.",
    }
    (out_dir / "intake_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"[INTAKE] Ngành {sector['name']} ({sid}): {len(records)} báo cáo đã trích xuất.")
    print(f"[INTAKE] Sector brief: {brief_path}")
    print(f"[INTAKE] Giọng văn: {voice_path or 'chưa có'}")
    print(f"[INTAKE] Manifest: {out_dir / 'intake_manifest.json'}")
    if not records:
        print("[INTAKE] Chưa có báo cáo ngành nào cho ngành này; xem mục 1 của brief "
              "để mở rộng nguồn/discovery trước khi viết.")
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
