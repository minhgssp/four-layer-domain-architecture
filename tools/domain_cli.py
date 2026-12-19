#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
domain_cli.py — Công cụ dòng lệnh tất định 0-token cho kỹ năng /domain (Aspect 4 & 6).

Cung cấp 3 nhóm lệnh:
  1. validate            — Kiểm định cơ học 12 luật bất biến DOM-01..DOM-12 trên bản đặc tả miền (.md)
  2. scaffold            — Khởi tạo nhanh bản đặc tả miền chuẩn từ templates/output_template.md (--dry-run mặc định an toàn)
  3. check-abbreviations — Rà soát từ viết tắt chưa phù hợp cho văn bản học thuật / giảng dạy (chế độ teach)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Set

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

SKILL_ROOT = Path(__file__).resolve().parent
TEMPLATE_PATH = SKILL_ROOT / "templates" / "output_template.md"

BANNED_TEACHING_ABBREVS = (
    "VD",
    "KH",
    "DN",
    "CSDL",
    "DDD",
    "OWA",
    "CWA",
    "KG",
    "LLM",
    "LLMs",
    "MCP",
    "SSOT",
    "RAG",
    "SHACL",
    "OWL",
    "UFO",
    "PKE",
    "WIP",
    "UI",
    "FK",
    "PK",
    "AI",
)


def _add_finding(
    findings: List[Dict[str, str]],
    rule_id: str,
    severity: str,
    message: str,
    hint: str,
) -> None:
    findings.append(
        {
            "rule_id": rule_id,
            "severity": severity,
            "message": message,
            "hint": hint,
        }
    )


def _parse_markdown_tables(text: str) -> List[Dict[str, Any]]:
    """Trích xuất đơn giản các bảng Markdown (header + rows) kèm tiêu đề mục gần nhất."""
    tables: List[Dict[str, Any]] = []
    lines = text.splitlines()
    current_heading = ""
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("#"):
            current_heading = line.lstrip("#").strip()
            i += 1
            continue
        if line.startswith("|") and i + 1 < len(lines):
            sep = lines[i + 1].strip()
            if sep.startswith("|") and re.match(r"^\|[\s:\-\|]+\|$", sep):
                headers = [c.strip() for c in line.strip("|").split("|")]
                rows: List[List[str]] = []
                j = i + 2
                while j < len(lines) and lines[j].strip().startswith("|"):
                    row_cells = [c.strip() for c in lines[j].strip().strip("|").split("|")]
                    if len(row_cells) >= 2:
                        rows.append(row_cells)
                    j += 1
                tables.append({"heading": current_heading, "headers": headers, "rows": rows})
                i = j
                continue
        i += 1
    return tables


def _clean_cell_id(cell: str) -> str:
    return re.sub(r"[`*_]", "", cell).strip()


def validate_domain_spec_text(text: str, strict: bool = False) -> Dict[str, Any]:
    """Chạy kiểm định 12 luật DOM-01..DOM-12 trên nội dung văn bản đặc tả miền."""
    lower = text.lower()
    tables = _parse_markdown_tables(text)
    findings: List[Dict[str, str]] = []

    # DOM-01: Khóa Quy mô & Phạm vi (Ngoài phạm vi)
    has_scale = bool(
        re.search(
            r"(hồ sơ quy mô|quy mô)\s*[:\-].{0,80}(cá nhân|solo|nhóm|team|doanh nghiệp|enterprise)",
            lower,
        )
    )
    has_out_of_scope = bool(re.search(r"(ngoài phạm vi|out[\-\s]of[\-\s]scope)", lower))
    if not (has_scale and has_out_of_scope):
        _add_finding(
            findings,
            "DOM-01",
            "ERROR",
            "Thiếu khai báo Hồ sơ Quy mô (Cá nhân/Nhóm/Doanh nghiệp) hoặc thiếu mục Ngoài phạm vi.",
            "Bổ sung dòng Hồ sơ Quy mô và mục Ngoài phạm vi ngay đầu bản đặc tả.",
        )

    # DOM-02: Từ điển Ngôn ngữ Chung có cột Cấm dùng thay cho (_Avoid_)
    glossary_ok = False
    for tbl in tables:
        hdr_join = " ".join(tbl["headers"]).lower()
        if ("thuật ngữ" in hdr_join or "term" in hdr_join) and (
            "cấm dùng" in hdr_join or "_avoid_" in hdr_join or "avoid" in hdr_join
        ):
            if len(tbl["rows"]) >= 2:
                glossary_ok = True
                break
    if not glossary_ok:
        _add_finding(
            findings,
            "DOM-02",
            "ERROR",
            "Thiếu bảng Từ điển Ngôn ngữ Chung có cột 'Cấm dùng thay cho' (_Avoid_) với tối thiểu 2 thuật ngữ.",
            "Lập bảng Glossary gồm cột Thuật ngữ chuẩn, Định nghĩa và Cấm dùng thay cho.",
        )

    # DOM-03: Tách rạch ròi đủ 4 lớp S-O-K-D
    layer_checks = {
        "Tri thức Ngữ nghĩa": r"(tri thức ngữ nghĩa|semantic knowledge|lớp 1)",
        "Bản thể học": r"(bản thể học|ontology|lớp 2)",
        "Đồ thị Tri thức": r"(đồ thị tri thức|knowledge graph|lớp 3)",
        "Thiết kế Hướng miền": r"(thiết kế hướng miền|domain[\-\s]driven design|\bddd\b|lớp 4)",
    }
    missing_layers = [name for name, pat in layer_checks.items() if not re.search(pat, lower)]
    if missing_layers:
        _add_finding(
            findings,
            "DOM-03",
            "ERROR",
            f"Chưa phân tách đủ 4 lớp kiến trúc miền (thiếu: {', '.join(missing_layers)}).",
            "Tách rõ 4 mục cho Tri thức Ngữ nghĩa, Bản thể học, Đồ thị Tri thức và Thiết kế Hướng miền.",
        )

    # DOM-04: Phân loại 4 bản chất nền tảng (gUFO)
    gufo_checks = {
        "Loại Bản Chất Bền Vững (Kind)": r"(loại bản chất bền vững|\bkind\b)",
        "Giai Đoạn Vòng Đời (Phase)": r"(giai đoạn vòng đời|\bphase\b)",
        "Vai Trò Ngữ Cảnh (Role)": r"(vai trò ngữ cảnh|\brole\b)",
        "Sự Kiện Bất Biến (Event)": r"(sự kiện bất biến|\bevent\b)",
    }
    missing_gufo = [name for name, pat in gufo_checks.items() if not re.search(pat, lower)]
    if missing_gufo:
        _add_finding(
            findings,
            "DOM-04",
            "ERROR",
            f"Chưa phân biệt đủ 4 bản chất nền tảng gUFO (thiếu: {', '.join(missing_gufo)}).",
            "Gắn đúng loại Kind, Phase, Role hoặc Event cho từng thực thể trong bảng Bản thể học.",
        )

    # DOM-05: Phân vùng tường minh OWA vs CWA
    has_owa = bool(re.search(r"(thế giới mở|open world|\bowa\b)", lower)) and bool(
        re.search(r"(chưa biết|\bunknown\b)", lower)
    )
    has_cwa = bool(re.search(r"(thế giới đóng|closed world|\bcwa\b)", lower)) and bool(
        re.search(r"(từ chối giao dịch|từ chối|fail[\-\s]closed|chặn)", lower)
    )
    if not (has_owa and has_cwa):
        _add_finding(
            findings,
            "DOM-05",
            "ERROR",
            "Chưa phân vùng rõ hành xử khi thiếu dữ liệu giữa Thế giới Mở (Chưa biết) và Thế giới Đóng (Từ chối giao dịch).",
            "Bổ sung mục phân vùng Thế giới Mở và Thế giới Đóng tường minh.",
        )

    # DOM-06: Tách bạch 3 cấp độ tin cậy nhận thức
    trust_checks = {
        "Nháp/Giả thuyết": r"(nháp|giả thuyết|draft|hypothes)",
        "Khai báo Chính thức": r"(khai báo chính thức|đã duyệt|declared|approved)",
        "Kiểm chứng Thực chứng": r"(kiểm chứng thực chứng|thực chứng|verified|observed)",
    }
    missing_trust = [name for name, pat in trust_checks.items() if not re.search(pat, lower)]
    if missing_trust:
        _add_finding(
            findings,
            "DOM-06",
            "ERROR",
            f"Chưa tách bạch đủ 3 cấp độ tin cậy nhận thức (thiếu: {', '.join(missing_trust)}).",
            "Tách rõ Nháp/Giả thuyết, Khai báo Chính thức và Kiểm chứng Thực chứng.",
        )

    # DOM-07: Không có thực thể hoặc quan hệ mồ côi
    declared_entities: Set[str] = set()
    relation_refs: Set[str] = set()
    command_refs: Set[str] = set()
    invalid_relation_endpoints: List[str] = []

    for tbl in tables:
        hdr_join = " ".join(tbl["headers"]).lower()
        if "mã thực thể" in hdr_join or "entity id" in hdr_join:
            for row in tbl["rows"]:
                eid = _clean_cell_id(row[0])
                if eid:
                    declared_entities.add(eid)
        elif ("thực thể nguồn" in hdr_join and "thực thể đích" in hdr_join) or (
            "source" in hdr_join and "target" in hdr_join
        ):
            src_idx = 0
            dst_idx = 2 if len(tbl["headers"]) >= 3 else 1
            for row in tbl["rows"]:
                if len(row) > dst_idx:
                    src = _clean_cell_id(row[src_idx])
                    dst = _clean_cell_id(row[dst_idx])
                    if src:
                        relation_refs.add(src)
                    if dst:
                        relation_refs.add(dst)
        elif "tên lệnh" in hdr_join or "command" in hdr_join:
            for row in tbl["rows"]:
                if len(row) >= 2:
                    for part in row[1].split(","):
                        cid = _clean_cell_id(part)
                        if cid:
                            command_refs.add(cid)

    if not declared_entities:
        _add_finding(
            findings,
            "DOM-07",
            "ERROR",
            "Không tìm thấy bảng khai báo Mã thực thể để kiểm tra thực thể mồ côi.",
            "Dùng bảng Bản thể học có cột 'Mã thực thể' và bảng Quan hệ có cột 'Thực thể nguồn' / 'Thực thể đích'.",
        )
    else:
        connected = relation_refs | command_refs
        orphans = sorted(declared_entities - connected)
        invalid_relation_endpoints = sorted(relation_refs - declared_entities)
        if orphans:
            _add_finding(
                findings,
                "DOM-07",
                "ERROR",
                f"Phát hiện thực thể mồ côi chưa gắn quan hệ hoặc lệnh nào: {', '.join(orphans)}.",
                "Nối thực thể mồ côi vào bảng Quan hệ/Lệnh hoặc cắt bỏ nếu thừa.",
            )
        if invalid_relation_endpoints:
            _add_finding(
                findings,
                "DOM-07",
                "ERROR",
                f"Phát hiện quan hệ trỏ tới thực thể chưa khai báo: {', '.join(invalid_relation_endpoints)}.",
                "Khai báo đầy đủ thực thể trong bảng Bản thể học trước khi nối quan hệ.",
            )

    # DOM-08: Mỗi Lệnh hành động phải có Điều kiện Từ chối
    cmd_table_found = False
    weak_commands: List[str] = []
    for tbl in tables:
        hdr_join = " ".join(tbl["headers"]).lower()
        if ("tên lệnh" in hdr_join or "command" in hdr_join) and (
            "từ chối" in hdr_join or "bất biến" in hdr_join or "precondition" in hdr_join or "rejection" in hdr_join
        ):
            cmd_table_found = True
            rej_idx = next(
                (
                    idx
                    for idx, h in enumerate(tbl["headers"])
                    if any(k in h.lower() for k in ("từ chối", "bất biến", "precondition", "rejection"))
                ),
                2,
            )
            for row in tbl["rows"]:
                cmd_name = _clean_cell_id(row[0])
                rej_text = _clean_cell_id(row[rej_idx]) if len(row) > rej_idx else ""
                if len(rej_text) < 8 or rej_text.lower() in {"none", "không", "n/a", "-"}:
                    weak_commands.append(cmd_name or "<unnamed>")
    if not cmd_table_found:
        _add_finding(
            findings,
            "DOM-08",
            "ERROR",
            "Thiếu bảng Lệnh Hành Động kèm cột Điều kiện Từ chối bắt buộc.",
            "Khai báo bảng Lệnh với cột Tên Lệnh, Thực thể tác động và Điều kiện Từ chối.",
        )
    elif weak_commands:
        _add_finding(
            findings,
            "DOM-08",
            "ERROR",
            f"Các lệnh sau thiếu Điều kiện Từ chối cụ thể: {', '.join(weak_commands)}.",
            "Ghi rõ điều kiện chặn/từ chối cho từng lệnh thay đổi trạng thái.",
        )

    # DOM-09: Kỷ luật Không Xóa Vật Lý & Trục thời gian
    has_no_delete = bool(re.search(r"(không xóa vật lý|0[\-\s]delete|lưu trữ mềm|bị thay thế|superseded|archived)", lower))
    has_time_trace = bool(re.search(r"(thời gian|hiệu lực|lịch sử|audit|kiểm toán)", lower))
    if not (has_no_delete and has_time_trace):
        _add_finding(
            findings,
            "DOM-09",
            "ERROR",
            "Thiếu quy định Không Xóa Vật Lý (lưu trữ mềm / bị thay thế) hoặc thiếu dấu vết thời gian/lịch sử.",
            "Bổ sung cơ chế đóng mềm và truy vết thời gian hiệu lực cho dữ liệu tri thức.",
        )

    # DOM-10: Tách biệt Quyền Đề xuất vs Phê duyệt (chặn AI tự duyệt)
    has_human_gate = bool(re.search(r"(người phê duyệt|con người.*duyệt|chỉ con người|phê duyệt.*con người)", lower))
    has_sod = bool(re.search(r"(tách.*quyền|trùng.*người đề xuất|tự phê duyệt|tự duyệt|author.*reviewer|d8.*dc2)", lower))
    if not (has_human_gate and has_sod):
        _add_finding(
            findings,
            "DOM-10",
            "ERROR",
            "Thiếu quy định tách biệt Người Đề Xuất và Người Phê Duyệt hoặc thiếu chốt chặn Tác nhân tự phê duyệt.",
            "Chỉ rõ cổng Con người phê duyệt và cơ chế chặn Tác nhân tự duyệt đề xuất của mình.",
        )

    # DOM-11 (WARN): Tạo phẩm Thẩm quyền Duy nhất & Chống lệch đặc tả
    has_saa = bool(
        re.search(r"(tạo phẩm thẩm quyền duy nhất|nguồn.*duy nhất|single authoritative|sha[\-\s]?256|chống lệch)", lower)
    )
    if not has_saa:
        _add_finding(
            findings,
            "DOM-11",
            "WARN",
            "Chưa chỉ định Tạo phẩm Thẩm quyền Duy nhất hoặc cơ chế kiểm tra lệch đặc tả – mã nguồn.",
            "Ghi rõ tệp/lược đồ gốc duy nhất và cách kiểm tra lệch (ví dụ mã băm SHA-256).",
        )

    # DOM-12 (WARN): Cổng Liên Ngữ Cảnh & Tiến hóa Cấu trúc Dần
    has_prog = bool(re.search(r"(tiến hóa cấu trúc dần|progressive formalization|nấc 0|cổng liên ngữ cảnh|cổng giao tiếp)", lower))
    if not has_prog:
        _add_finding(
            findings,
            "DOM-12",
            "WARN",
            "Chưa nêu lộ trình Tiến hóa Cấu trúc Dần (Nấc 0 -> Nấc 3) hoặc Cổng giao tiếp liên ngữ cảnh.",
            "Bổ sung mục lộ trình Tiến hóa Cấu trúc Dần và quy ước giao tiếp liên ngữ cảnh.",
        )

    errors = [f for f in findings if f["severity"] == "ERROR"]
    warnings = [f for f in findings if f["severity"] == "WARN"]
    passed = (len(errors) == 0) and (not strict or len(warnings) == 0)
    return {
        "passed": passed,
        "strict": strict,
        "summary": {
            "entities_declared": len(declared_entities),
            "relations_referenced": len(relation_refs),
            "errors": len(errors),
            "warnings": len(warnings),
        },
        "errors": errors,
        "warnings": warnings,
    }


def check_abbreviations_text(text: str) -> Dict[str, Any]:
    """Rà soát từ viết tắt không mong muốn trong tài liệu giảng dạy (bỏ qua dòng trích dẫn tiêu đề tiếng Anh trong ngoặc)."""
    pat = re.compile(r"\b(" + "|".join(re.escape(w) for w in BANNED_TEACHING_ABBREVS) + r")\b")
    hits: List[Dict[str, Any]] = []
    for idx, line in enumerate(text.splitlines(), 1):
        # Loại bỏ mã kỹ thuật trong backticks và tiêu đề công trình tiếng Anh nguyên bản đặt trong chữ nghiêng
        cleaned = re.sub(r"`[^`]+`", "", line)
        cleaned = re.sub(r"\*[A-Za-z][^*]{8,}\*", "", cleaned)
        for m in pat.finditer(cleaned):
            hits.append({"line": idx, "token": m.group(1), "excerpt": line.strip()[:120]})
    return {
        "passed": len(hits) == 0,
        "hit_count": len(hits),
        "hits": hits,
    }


def cmd_validate(args: argparse.Namespace) -> int:
    target = Path(args.file)
    if not target.is_file():
        out = {"ok": False, "error": f"FILE_NOT_FOUND: {target}"}
        print(json.dumps(out, ensure_ascii=False, indent=2) if args.json else out["error"])
        return 2
    text = target.read_text(encoding="utf-8")
    report = validate_domain_spec_text(text, strict=args.strict)
    report["file"] = str(target)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        status = "PASS" if report["passed"] else "FAIL"
        print(
            f"[{status}] {target.name} — Errors: {report['summary']['errors']}, Warnings: {report['summary']['warnings']}"
        )
        for item in report["errors"] + report["warnings"]:
            print(f"  - [{item['severity']}] {item['rule_id']}: {item['message']}")
    return 0 if report["passed"] else 1


def cmd_scaffold(args: argparse.Namespace) -> int:
    scale_map = {
        "solo": "Cá nhân (1 người)",
        "team": "Nhóm nhỏ (2 đến 15 người)",
        "enterprise": "Doanh nghiệp (trên 15 người)",
    }
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    rendered = template.replace("<Tên Miền Nghiệp Vụ>", args.name).replace(
        "Nhóm nhỏ (2 đến 15 người)", scale_map[args.scale]
    )
    out_path = Path(args.out)
    payload = {
        "ok": True,
        "action": "scaffold",
        "dry_run": bool(args.dry_run),
        "out": str(out_path),
        "name": args.name,
        "scale": scale_map[args.scale],
        "bytes": len(rendered.encode("utf-8")),
    }
    if not args.dry_run:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(rendered, encoding="utf-8")
        payload["written"] = True
    else:
        payload["written"] = False
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(f"scaffold ({'dry-run' if args.dry_run else 'written'}): {out_path}")
    return 0


def cmd_check_abbreviations(args: argparse.Namespace) -> int:
    target = Path(args.file)
    if not target.is_file():
        out = {"ok": False, "error": f"FILE_NOT_FOUND: {target}"}
        print(json.dumps(out, ensure_ascii=False, indent=2) if args.json else out["error"])
        return 2
    report = check_abbreviations_text(target.read_text(encoding="utf-8"))
    report["file"] = str(target)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"[{'PASS' if report['passed'] else 'FAIL'}] {target.name} — hits: {report['hit_count']}")
        for h in report["hits"]:
            print(f"  L{h['line']} [{h['token']}]: {h['excerpt']}")
    return 0 if report["passed"] else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="CLI 0-token cho kỹ năng /domain (DOM-01..DOM-12)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate", help="Kiểm định bản đặc tả miền theo 12 luật DOM-01..DOM-12")
    p_val.add_argument("--file", required=True, help="Đường dẫn tệp đặc tả miền (.md)")
    p_val.add_argument("--strict", action="store_true", help="Chặn cả mức WARN (DOM-11, DOM-12)")
    p_val.add_argument("--json", action="store_true", help="Xuất kết quả định dạng JSON")
    p_val.set_defaults(func=cmd_validate)

    p_scaf = sub.add_parser("scaffold", help="Khởi tạo bản đặc tả miền mẫu từ template chuẩn")
    p_scaf.add_argument("--out", required=True, help="Đường dẫn tệp đầu ra (.md)")
    p_scaf.add_argument("--name", required=True, help="Tên miền nghiệp vụ")
    p_scaf.add_argument("--scale", choices=["solo", "team", "enterprise"], default="team")
    p_scaf.add_argument("--dry-run", action="store_true", help="Xem trước mà không ghi tệp")
    p_scaf.add_argument("--json", action="store_true", help="Xuất kết quả định dạng JSON")
    p_scaf.set_defaults(func=cmd_scaffold)

    p_abbr = sub.add_parser("check-abbreviations", help="Rà soát từ viết tắt trong tài liệu học thuật / giảng dạy")
    p_abbr.add_argument("--file", required=True, help="Đường dẫn tệp Markdown cần kiểm tra")
    p_abbr.add_argument("--json", action="store_true", help="Xuất kết quả định dạng JSON")
    p_abbr.set_defaults(func=cmd_check_abbreviations)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
