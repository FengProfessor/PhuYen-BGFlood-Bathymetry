# -*- coding: utf-8 -*-
"""Repository hygiene, security, R3 hash-lock, and Markdown link integrity checks."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import urllib.parse

REPO_ROOT = Path(__file__).resolve().parents[1]

FORBIDDEN_SUBSTRINGS = (
    "Hoang_Tich_Phuc",
    "Ban_Nhan_Xet_GVHD",
    "verify_deai",
    "viet_anh",
    "VJES_Submission",
    "VoTaPhong-PhucTH",
)

HARDCODED_PATH_PATTERNS = (
    re.compile(r"D:\\VTP", re.IGNORECASE),
    re.compile(r"D:/VTP", re.IGNORECASE),
    re.compile(r"D:\\DoAnSv", re.IGNORECASE),
    re.compile(r"D:/DoAnSv", re.IGNORECASE),
    re.compile(r"C:\\Users\\CuongHM", re.IGNORECASE),
    re.compile(r"C:/Users/CuongHM", re.IGNORECASE),
    re.compile(r"D:\\Tools\\ffmpeg", re.IGNORECASE),
)

MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def test_no_oversized_files_or_forbidden_artifacts() -> None:
    max_bytes = 5 * 1024 * 1024
    for p in REPO_ROOT.rglob("*"):
        if ".git" in p.parts or "__pycache__" in p.parts or not p.is_file():
            continue
        assert p.stat().st_size <= max_bytes, f"File exceeds 5 MB cap: {p.relative_to(REPO_ROOT)}"
        rel = p.relative_to(REPO_ROOT).as_posix()
        for bad in FORBIDDEN_SUBSTRINGS:
            assert bad.lower() not in rel.lower(), f"Forbidden path token '{bad}' in {rel}"


def test_no_hardcoded_personal_paths_in_code_or_guides() -> None:
    scan_roots = ["src", "benchmarks", "tests", "guides", "thesis/builder", "paper_vjes", "README.md"]
    files: list[Path] = []
    for item in scan_roots:
        p = REPO_ROOT / item
        if p.is_file():
            files.append(p)
        elif p.is_dir():
            files.extend(
                f for f in p.rglob("*")
                if f.is_file() and f.suffix.lower() in {".py", ".md", ".ps1", ".yml", ".toml", ".txt"}
                and "__pycache__" not in f.parts
            )
    for f in files:
        if f.name == "test_repo_hygiene.py":
            continue
        txt = f.read_text(encoding="utf-8", errors="ignore")
        rel = f.relative_to(REPO_ROOT).as_posix()
        for pat in HARDCODED_PATH_PATTERNS:
            assert not pat.search(txt), f"Hardcoded local path {pat.pattern} found in {rel}"


def test_r3_manifest_sha256_matches_frozen_python_sources() -> None:
    r2_py = REPO_ROOT / "src" / "bg_flood_runtime" / "r2_boundary_fix" / "python"
    r3_dir = REPO_ROOT / "src" / "bg_flood_runtime" / "r3_gradient_fix"
    r3_py = r3_dir / "python"
    manifest = json.loads((r3_dir / "R3_SOURCE_MANIFEST.json").read_text(encoding="utf-8"))
    sources = manifest["python_sources"]
    assert len(sources) == 29
    for rel, expected in sources.items():
        r2_hash = hashlib.sha256((r2_py / rel).read_bytes()).hexdigest()
        r3_hash = hashlib.sha256((r3_py / rel).read_bytes()).hexdigest()
        assert r2_hash == expected["r2"], f"R2 hash mismatch for {rel}"
        assert r3_hash == expected["r3"], f"R3 hash mismatch for {rel}"


def test_all_relative_markdown_links_resolve() -> None:
    md_files = [
        p for p in REPO_ROOT.rglob("*.md")
        if ".git" not in p.parts
    ]
    broken: list[str] = []
    for md in md_files:
        # Strip fenced code blocks before scanning links
        text = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.S)
        for raw_target in MD_LINK_RE.findall(text):
            target = raw_target.strip().split()[0].strip("<>")
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = urllib.parse.unquote(target.split("#")[0])
            if not target_path:
                continue
            resolved = (md.parent / target_path).resolve()
            if not resolved.exists():
                broken.append(f"{md.relative_to(REPO_ROOT).as_posix()} -> {raw_target}")
    assert not broken, "Broken relative Markdown links:\n" + "\n".join(broken)
