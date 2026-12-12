#!/usr/bin/env python3
"""Static integrity checks for the SPARK repository. No network access is used."""
from __future__ import annotations
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []
COUNTS = {"markdown": 0, "links": 0, "json": 0, "jsonl": 0}

def fail(message: str) -> None:
    ERRORS.append(message)

def strip_fenced_code(text: str) -> str:
    return re.sub(r"(?ms)^[ \t]{0,3}(\x60{3,}|~{3,}).*?^[ \t]{0,3}\1[ \t]*$", "", text)

def heading_slugs(text: str) -> set[str]:
    slugs: set[str] = set()
    for line in text.splitlines():
        match = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if match:
            value = re.sub(r"<[^>]+>", "", match.group(1)).strip().lower()
            value = re.sub(r"[^\w\- ]", "", value)
            slugs.add(re.sub(r"\s+", "-", value))
    return slugs

def check_markdown() -> None:
    for source in sorted(ROOT.rglob("*.md")):
        if ".git" in source.parts:
            continue
        COUNTS["markdown"] += 1
        body = strip_fenced_code(source.read_text(encoding="utf-8"))
        # Archived V1 snapshots retain their original root-relative links by design.
        if source.is_relative_to(ROOT / "docs" / "legacy"):
            continue
        pattern = re.compile(r"!?\[[^\]]*\]\((<[^>]+>|[^)\s]+)(?:\s+[^)]*)?\)")
        for match in pattern.finditer(body):
            target = match.group(1).strip("<>")
            COUNTS["links"] += 1
            parsed = urlsplit(target)
            if parsed.scheme or target.startswith("//") or not parsed.path:
                if parsed.fragment and not parsed.scheme and not target.startswith("//"):
                    if unquote(parsed.fragment) not in heading_slugs(body):
                        fail(f"{source.relative_to(ROOT)}: missing heading anchor #{parsed.fragment}")
                continue
            candidate = (source.parent / unquote(parsed.path)).resolve()
            try:
                candidate.relative_to(ROOT)
            except ValueError:
                fail(f"{source.relative_to(ROOT)}: link escapes repository: {target}")
                continue
            if not candidate.exists():
                fail(f"{source.relative_to(ROOT)}: missing local target: {target}")
                continue
            if parsed.fragment and candidate.suffix.lower() == ".md":
                target_text = candidate.read_text(encoding="utf-8")
                if unquote(parsed.fragment) not in heading_slugs(target_text):
                    fail(f"{source.relative_to(ROOT)}: missing target anchor: {target}")

def check_structured_data() -> None:
    for path in sorted(ROOT.rglob("*.json")):
        COUNTS["json"] += 1
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            fail(f"{path.relative_to(ROOT)}: invalid JSON: {exc}")
    for path in sorted(ROOT.rglob("*.jsonl")):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.strip():
                COUNTS["jsonl"] += 1
                try:
                    json.loads(line)
                except Exception as exc:
                    fail(f"{path.relative_to(ROOT)}:{number}: invalid JSONL: {exc}")

def check_yaml() -> None:
    try:
        import yaml
    except ImportError:
        fail("PyYAML is required; install requirements-dev.txt")
        return
    for pattern in ("*.yaml", "*.yml"):
        for path in sorted(ROOT.rglob(pattern)):
            try:
                with path.open(encoding="utf-8") as stream:
                    list(yaml.safe_load_all(stream))
            except Exception as exc:
                fail(f"{path.relative_to(ROOT)}: invalid YAML: {exc}")

def main() -> int:
    check_markdown()
    check_structured_data()
    check_yaml()
    print("SPARK repository validation")
    for key, value in COUNTS.items():
        print(f"- {key}: {value}")
    if ERRORS:
        print(f"FAILED: {len(ERRORS)} issue(s)")
        for error in ERRORS:
            print(f"  - {error}")
        return 1
    print("PASS: all configured static checks succeeded")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
