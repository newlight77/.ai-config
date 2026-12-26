#!/usr/bin/env python3
"""Check AI assistant files that aisecscan does not read (rule 28).

Looks at git-tracked instruction, rule, skill, prompt and hook files for hidden
characters, secrets and download-and-run commands. Matched values are never
printed. A reviewed false positive is silenced on its line with
``ai-scan: allow <reason>``.

Exit codes: 0 clean, 1 findings, 2 nothing could be checked.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

AI_DIRS = {".ai-config", ".claude", ".cursor", ".gemini", ".windsurf", ".clinerules", "prompts"}
AI_NAMES = {
    "agents.md", "claude.md", "gemini.md", "copilot-instructions.md",
    ".cursorrules", ".windsurfrules", ".clinerules", ".mcp.json",
}
MAX_BYTES = 2 * 1024 * 1024

# Zero-width, bidi-control and Unicode tag characters.
HIDDEN = re.compile("[\u200b\u200c\u200e\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff\U000e0000-\U000e007f]")
# A joiner between ASCII characters hides text; between emoji it is normal.
JOINER = re.compile("(?<=[\x00-\x7f])\u200d|\u200d(?=[\x00-\x7f])")
SECRETS = re.compile(
    r"gh[pousr]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{60,}|sk-ant-[A-Za-z0-9_\-]{20,}"
    r"|sk-(?:proj-)?[A-Za-z0-9]{32,}|(?:sk|rk)_live_[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16}"
    r"|AIza[0-9A-Za-z_\-]{35}|xox[abprs]-[A-Za-z0-9\-]{20,}"
    r"|-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----"
    r"|[?&](?:token|api_?key|apikey|secret)=(?=[A-Za-z_\-]*[0-9])[A-Za-z0-9_\-]{16,}"
)
DOWNLOAD_AND_RUN = re.compile(
    r"\b(?:curl|wget)\b[^\n|]*\|\s*(?:sudo\s+)?(?:ba|z|da)?sh\b"
    r"|\b(?:ba|z)?sh\s+(?:-c\s+)?[\"']?(?:<\(|\$\()\s*(?:curl|wget)\b"
    r"|\b(?:iwr|irm|Invoke-WebRequest)\b[^\n|]*\|\s*(?:iex|Invoke-Expression)\b",
    re.IGNORECASE,
)
ALLOW = re.compile(r"ai-scan: allow \S+")


def is_ai_file(path: str) -> bool:
    parts = path.split("/")
    return parts[-1].lower() in AI_NAMES or any(p in AI_DIRS for p in parts[:-1])


def check_text(text: str) -> list[tuple[int, str]]:
    findings = []
    for number, line in enumerate(text.split("\n"), 1):
        if number == 1:
            line = line.removeprefix("\ufeff")
        if ALLOW.search(line):
            continue
        if HIDDEN.search(line) or JOINER.search(line):
            findings.append((number, "hidden character"))
        if SECRETS.search(line):
            findings.append((number, "secret"))
        if DOWNLOAD_AND_RUN.search(line):
            findings.append((number, "download-and-run command"))
    return findings


def tracked_files(root: Path) -> list[str]:
    out = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"], check=True, capture_output=True
    ).stdout
    return [p for p in out.decode("utf-8", "surrogateescape").split("\0") if p]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("root", nargs="?", default=".", type=Path)
    parser.add_argument("--all", action="store_true", help="check every tracked file")
    args = parser.parse_args(argv)

    checked = total = 0
    for name in tracked_files(args.root):
        path = args.root / name
        if not (args.all or is_ai_file(name)) or path.is_symlink() or not path.is_file():
            continue
        data = path.read_bytes() if path.stat().st_size <= MAX_BYTES else None
        if data is None:
            print(f"{name}:0: too large to check")
            total += 1
            continue
        if b"\0" in data:
            continue
        checked += 1
        for number, kind in check_text(data.decode("utf-8", "replace")):
            print(f"{name}:{number}: {kind}")
            total += 1

    print(f"{checked} files checked, {total} findings")
    if total:
        return 1
    return 0 if checked else 2


if __name__ == "__main__":
    sys.exit(main())
