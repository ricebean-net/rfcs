#!/usr/bin/env python3
"""Zero-dependency validator for the rfcs repository (Python 3 stdlib only)."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FENCE_OPEN_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
CONSTRAINT_ITEM_RE = re.compile(r"\*\*([a-z_]+):\*\*\s*`([^`]*)`")
RFC_FILE_RE = re.compile(r"^(\d{4})-[a-z0-9-]+\.md$")
RFC_STATUS_RE = re.compile(r"^\|\s*\*\*Status\*\*\s*\|\s*([^|]+?)\s*\|$", re.MULTILINE)
INDEX_ROW_RE = re.compile(r"^\|\s*`(\d{4})`\s*\|\s*\[[^\]]+\]\(([^)]+)\)\s*\|\s*`([^`]+)`\s*\|", re.MULTILINE)
URL_RE = re.compile(r"^https?://\S+$")
MD_LINK_IN_PLAIN_RE = re.compile(r"\[[^\]]+\]\([^)]+\)")

FORBIDDEN_PATTERNS = [
    ("internal GitLab URL", re.compile(r"gitlab\.com/ricebean-net/internal", re.IGNORECASE)),
    ("local home path", re.compile(r"/home/[a-zA-Z0-9._-]+/")),
    ("file:// URI", re.compile(r"file://")),
]


def iter_repo_files() -> list[Path]:
    files: list[Path] = []
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT)
        if ".git" in rel.parts or "__pycache__" in rel.parts:
            continue
        files.append(p)
    return files


def check_balanced_fences(md_files: list[Path], errors: list[str]) -> int:
    for path in md_files:
        rel = path.relative_to(ROOT)
        lines = path.read_text(encoding="utf-8").splitlines()
        open_char: str | None = None
        open_len = 0
        open_line = 0
        for idx, line in enumerate(lines, 1):
            m = FENCE_OPEN_RE.match(line)
            if not m:
                continue
            fence, rest = m.group(1), m.group(2)
            ch, length = fence[0], len(fence)
            if open_char is None:
                # Per CommonMark, backtick info strings cannot contain backticks.
                if ch == "`" and "`" in rest:
                    continue
                open_char, open_len, open_line = ch, length, idx
            else:
                if ch == open_char and length >= open_len and rest.strip() == "":
                    open_char = None
                    open_len = 0
                    open_line = 0
        if open_char is not None:
            errors.append(f"{rel}:{open_line}: unclosed code fence ({open_char * open_len})")
    return len(md_files)


def parse_frontmatter(text: str) -> tuple[str | None, int]:
    """Return (frontmatter_text, body_start_line_idx) or (None, 0)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, 0
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[1:i]), i + 1
    return None, 0


def has_non_empty_purpose(fm: str) -> bool:
    lines = fm.splitlines()
    for i, line in enumerate(lines):
        m = re.match(r"^purpose:\s*(.*)$", line)
        if not m:
            continue
        val = m.group(1).strip()
        if val in (">", "|", ">-", "|-"):
            for nxt in lines[i + 1 :]:
                if nxt.startswith((" ", "\t")):
                    if nxt.strip():
                        return True
                elif nxt.strip():
                    break
            return False
        return bool(val)
    return False


def has_valid_rules_if_present(fm: str) -> bool:
    lines = fm.splitlines()
    for i, line in enumerate(lines):
        m = re.match(r"^rules:\s*(.*)$", line)
        if not m:
            continue
        val = m.group(1).strip()
        if val:
            return val.startswith("[") and val.endswith("]") and len(val) > 2
        for nxt in lines[i + 1 :]:
            if re.match(r"^\s+-\s+\S", nxt):
                return True
            if nxt.strip() and not nxt.startswith((" ", "\t")):
                break
        return False
    return True


def check_io_examples(errors: list[str]) -> int:
    io_files = sorted(ROOT.glob("examples/**/*.io.md"))
    for path in io_files:
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        fm, body_start = parse_frontmatter(text)
        if fm is None:
            errors.append(f"{rel}:1: missing valid YAML frontmatter delimited by ---")
            continue
        if not has_non_empty_purpose(fm):
            errors.append(f"{rel}:1: frontmatter missing non-empty 'purpose' key")
        if not has_valid_rules_if_present(fm):
            errors.append(f"{rel}:1: frontmatter 'rules' key must be a non-empty list")

        lines = text.splitlines()
        idx = body_start
        while idx < len(lines):
            line = lines[idx]
            if line.strip().startswith("- **format:**"):
                constraints = {k: v for k, v in CONSTRAINT_ITEM_RE.findall(line)}
                fmt = constraints.get("format", "")
                if fmt == "reference":
                    idx += 1
                    continue
                # Find the next fenced block in this section.
                j = idx + 1
                while j < len(lines) and not lines[j].strip():
                    j += 1
                if j >= len(lines):
                    errors.append(f"{rel}:{idx + 1}: constraint line has no following output fence")
                    break
                m_open = FENCE_OPEN_RE.match(lines[j])
                if not m_open:
                    errors.append(f"{rel}:{idx + 1}: expected output fence after constraint line")
                    idx += 1
                    continue
                fence_char, fence_len = m_open.group(1)[0], len(m_open.group(1))
                info = m_open.group(2).strip().split()
                if any(tok in ("readonly", "example") for tok in info):
                    idx = j + 1
                    continue
                k = j + 1
                payload_lines: list[str] = []
                while k < len(lines):
                    mc = FENCE_OPEN_RE.match(lines[k])
                    if mc and mc.group(1)[0] == fence_char and len(mc.group(1)) >= fence_len and mc.group(2).strip() == "":
                        break
                    payload_lines.append(lines[k])
                    k += 1
                value = "\n".join(payload_lines)
                line_no = j + 1

                if fmt == "plain-single-paragraph":
                    if not value.strip():
                        errors.append(f"{rel}:{line_no}: plain-single-paragraph output is empty")
                    if "\n" in value:
                        errors.append(f"{rel}:{line_no}: plain-single-paragraph contains internal line breaks")
                    if re.match(r"^(#{1,6}\s|[-*+]\s|\d+\.\s)", value.lstrip()):
                        errors.append(f"{rel}:{line_no}: plain-single-paragraph starts with Markdown heading/list syntax")
                    if MD_LINK_IN_PLAIN_RE.search(value):
                        errors.append(f"{rel}:{line_no}: plain-single-paragraph contains a Markdown link")
                elif fmt == "json":
                    try:
                        json.loads(value)
                    except json.JSONDecodeError as exc:
                        errors.append(f"{rel}:{line_no}: invalid JSON ({exc.msg})")
                elif fmt == "url":
                    if not URL_RE.match(value.strip()):
                        errors.append(f"{rel}:{line_no}: invalid URL '{value.strip()}'")

                if "max_chars" in constraints:
                    limit = int(constraints["max_chars"])
                    if len(value) > limit:
                        errors.append(f"{rel}:{line_no}: length {len(value)} exceeds max_chars={limit}")
                if "min_chars" in constraints:
                    limit = int(constraints["min_chars"])
                    if len(value) < limit:
                        errors.append(f"{rel}:{line_no}: length {len(value)} below min_chars={limit}")
                if "exclude" in constraints:
                    low = value.lower()
                    for term in [t.strip() for t in constraints["exclude"].split(",") if t.strip()]:
                        if term.lower() in low:
                            errors.append(f"{rel}:{line_no}: output contains excluded term '{term}'")
                idx = k + 1
                continue
            idx += 1
    return len(io_files)


def strip_fenced_blocks(text: str) -> list[tuple[int, str]]:
    out: list[tuple[int, str]] = []
    open_char: str | None = None
    open_len = 0
    for idx, line in enumerate(text.splitlines(), 1):
        m = FENCE_OPEN_RE.match(line)
        if m:
            fence, rest = m.group(1), m.group(2)
            ch, length = fence[0], len(fence)
            if open_char is None:
                if not (ch == "`" and "`" in rest):
                    open_char, open_len = ch, length
                    continue
            elif ch == open_char and length >= open_len and rest.strip() == "":
                open_char = None
                open_len = 0
                continue
        if open_char is None:
            out.append((idx, line))
    return out


def check_relative_links(errors: list[str]) -> int:
    doc_files: list[Path] = []
    for name in ("README.md", "AGENTS.md", "CONTRIBUTING.md"):
        p = ROOT / name
        if p.is_file():
            doc_files.append(p)
    doc_files.extend(sorted((ROOT / "rfcs").glob("*.md")))
    doc_files.extend(sorted((ROOT / "snippets").rglob("*.md")))

    checked = 0
    for path in doc_files:
        rel = path.relative_to(ROOT)
        for line_no, line in strip_fenced_blocks(path.read_text(encoding="utf-8")):
            # Ignore inline code spans so literal examples like `[text](target)` do not trigger.
            scrubbed = re.sub(r"`[^`]*`", "", line)
            for target in LINK_RE.findall(scrubbed):
                target = target.strip()
                if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                    continue
                target_path = target.split("#", 1)[0]
                if not target_path:
                    continue
                checked += 1
                resolved = (path.parent / target_path).resolve()
                if not resolved.exists():
                    errors.append(f"{rel}:{line_no}: broken relative link '{target}'")
    return checked


def check_rfc_index(errors: list[str]) -> int:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    indexed = {rid: (href, status) for rid, href, status in INDEX_ROW_RE.findall(readme)}
    rfcs = sorted(
        p for p in (ROOT / "rfcs").glob("*.md")
        if RFC_FILE_RE.match(p.name) and p.name != "0000-template.md"
    )
    for path in rfcs:
        rid = RFC_FILE_RE.match(path.name).group(1)  # type: ignore[union-attr]
        text = path.read_text(encoding="utf-8")
        m_status = RFC_STATUS_RE.search(text)
        if not m_status:
            errors.append(f"{path.relative_to(ROOT)}: missing '| **Status** | ... |' header row")
            continue
        status = m_status.group(1).strip()
        if rid not in indexed:
            errors.append(f"README.md: missing RFC index row for '{rid}' ({path.name})")
            continue
        href, idx_status = indexed[rid]
        if href != f"rfcs/{path.name}":
            errors.append(f"README.md: RFC {rid} link '{href}' != 'rfcs/{path.name}'")
        if idx_status != status:
            errors.append(f"README.md: RFC {rid} status '{idx_status}' != '{status}'")
    return len(rfcs)


def check_hygiene(all_files: list[Path], errors: list[str]) -> int:
    scanned = 0
    for path in all_files:
        if path.resolve() == Path(__file__).resolve():
            continue
        rel = path.relative_to(ROOT)
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        scanned += 1
        for line_no, line in enumerate(text.splitlines(), 1):
            for label, rx in FORBIDDEN_PATTERNS:
                if rx.search(line):
                    errors.append(f"{rel}:{line_no}: forbidden {label} detected")
    return scanned


def main() -> int:
    errors: list[str] = []
    all_files = iter_repo_files()
    md_files = [p for p in all_files if p.suffix == ".md"]

    n_fences = check_balanced_fences(md_files, errors)
    n_io = check_io_examples(errors)
    n_links = check_relative_links(errors)
    n_rfcs = check_rfc_index(errors)
    n_hygiene = check_hygiene(all_files, errors)

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        print(f"FAILED: {len(errors)} error(s) found", file=sys.stderr)
        return 1

    print(
        f"OK: {n_fences} Markdown files balanced | "
        f"{n_io} *.io.md examples valid | "
        f"{n_links} relative links valid | "
        f"{n_rfcs} RFC(s) indexed in sync | "
        f"{n_hygiene} files clean (public hygiene)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
