#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bộ kiểm thử Zero-Mock cho domain_cli.py (DOM-01..DOM-12 & check-abbreviations)."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
CLI_PATH = SKILL_ROOT / "domain_cli.py"
TEMPLATE_PATH = SKILL_ROOT / "templates" / "output_template.md"


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(CLI_PATH), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


def test_help_flag_works() -> None:
    res = _run_cli("--help")
    assert res.returncode == 0
    assert "validate" in res.stdout
    assert "scaffold" in res.stdout
    assert "check-abbreviations" in res.stdout


def test_template_passes_strict_validation() -> None:
    res = _run_cli("validate", "--file", str(TEMPLATE_PATH), "--strict", "--json")
    assert res.returncode == 0, res.stdout + res.stderr
    data = json.loads(res.stdout)
    assert data["passed"] is True
    assert data["summary"]["errors"] == 0
    assert data["summary"]["warnings"] == 0
    assert data["summary"]["entities_declared"] == 4


def test_scaffold_dry_run_and_write(tmp_path: Path) -> None:
    target = tmp_path / "demo_domain_spec.md"
    dry = _run_cli(
        "scaffold",
        "--out",
        str(target),
        "--name",
        "Quản Lý Khiếu Nại Đơn Hàng",
        "--scale",
        "solo",
        "--dry-run",
        "--json",
    )
    assert dry.returncode == 0
    assert json.loads(dry.stdout)["written"] is False
    assert not target.exists()

    real = _run_cli(
        "scaffold",
        "--out",
        str(target),
        "--name",
        "Quản Lý Khiếu Nại Đơn Hàng",
        "--scale",
        "solo",
        "--json",
    )
    assert real.returncode == 0
    assert target.is_file()
    content = target.read_text(encoding="utf-8")
    assert "Quản Lý Khiếu Nại Đơn Hàng" in content
    assert "Cá nhân (1 người)" in content

    val = _run_cli("validate", "--file", str(target), "--strict", "--json")
    assert val.returncode == 0
    assert json.loads(val.stdout)["passed"] is True


def test_validate_catches_orphan_and_missing_rules(tmp_path: Path) -> None:
    bad_spec = tmp_path / "bad_spec.md"
    bad_spec.write_text(
        """# Đặc tả thiếu chuẩn

## Bản thể học
| Mã thực thể | Tên thực thể | Bản chất nền tảng | Mô tả |
| :--- | :--- | :--- | :--- |
| `ThucTheCoDon` | Thực thể cô đơn | Loại Bản Chất Bền Vững | Không nối đi đâu |

## Lệnh
| Tên Lệnh | Thực thể tác động | Điều kiện Từ chối |
| :--- | :--- | :--- |
| `GhiTuDo` | `Khac` | Không |
""",
        encoding="utf-8",
    )
    res = _run_cli("validate", "--file", str(bad_spec), "--strict", "--json")
    assert res.returncode == 1
    data = json.loads(res.stdout)
    assert data["passed"] is False
    error_ids = {item["rule_id"] for item in data["errors"]}
    warn_ids = {item["rule_id"] for item in data["warnings"]}
    for expected in ("DOM-01", "DOM-02", "DOM-03", "DOM-04", "DOM-05", "DOM-06", "DOM-07", "DOM-08", "DOM-09", "DOM-10"):
        assert expected in error_ids, f"Missing expected error {expected}"
    assert "DOM-11" in warn_ids
    assert "DOM-12" in warn_ids


def test_check_abbreviations_detects_shorthand(tmp_path: Path) -> None:
    clean_doc = tmp_path / "clean.md"
    clean_doc.write_text("Thiết kế Hướng miền và Bản thể học tách biệt rõ ràng.", encoding="utf-8")
    res_ok = _run_cli("check-abbreviations", "--file", str(clean_doc), "--json")
    assert res_ok.returncode == 0
    assert json.loads(res_ok.stdout)["passed"] is True

    dirty_doc = tmp_path / "dirty.md"
    dirty_doc.write_text("VD: dùng DDD và OWA cho CSDL của KH.", encoding="utf-8")
    res_bad = _run_cli("check-abbreviations", "--file", str(dirty_doc), "--json")
    assert res_bad.returncode == 1
    tokens = {h["token"] for h in json.loads(res_bad.stdout)["hits"]}
    assert {"VD", "DDD", "OWA", "CSDL", "KH"}.issubset(tokens)
