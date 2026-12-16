#!/usr/bin/env python3
"""Repo checks run in CI (no network):
1. SKILL.md frontmatter uses only standard Agent Skills fields claude.ai accepts.
2. No code calls any host but gamma-api.polymarket.com and data-api.polymarket.com, and no file
   names another venue's API or MCP address (Kalshi and others are linked, never called).
3. Every curl command in the skill uses the safe settings (-q first, HTTPS only, no redirects).
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "read-prediction-markets"
ALLOWED_CALL_HOSTS = {"gamma-api.polymarket.com", "data-api.polymarket.com"}
LINK_ONLY_HOSTS = {"polymarket.com", "www.polymarket.com"}
FRONTMATTER_FIELDS = {"name", "description", "license", "metadata"}
CODE_SUFFIXES = {".py", ".sh", ".js", ".mjs", ".ts"}
SKIP_DIRS = {".git", "dist", "node_modules", "__pycache__"}
SELF = pathlib.Path(__file__).resolve()
FORBIDDEN = re.compile(r"(api\.elections\.kalshi\.com|trading-api\.kalshi|kalshi\.com/(trade-api|mcp)|api\.manifold\.markets|"
                       r"metaculus\.com/api|predictit\.org/api|clob\.polymarket\.com|mcp\.bitquery)", re.I)
URL = re.compile(r"https?://([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)")

problems = []


def files():
    for p in ROOT.rglob("*"):
        if p.is_file() and not (set(p.relative_to(ROOT).parts) & SKIP_DIRS):
            yield p


def check_frontmatter():
    text = (SKILL / "SKILL.md").read_text()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        problems.append("SKILL.md: no frontmatter")
        return
    top = [l.split(":", 1)[0] for l in m.group(1).splitlines() if l and not l.startswith((" ", "\t"))]
    extra = set(top) - FRONTMATTER_FIELDS
    if extra:
        problems.append("SKILL.md frontmatter: non-standard fields %s (claude.ai rejects them)" % sorted(extra))
    fields = dict(l.split(":", 1) for l in m.group(1).splitlines() if l and not l.startswith((" ", "\t")))
    name = fields.get("name", "").strip()
    if name != SKILL.name or not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name) or len(name) > 64:
        problems.append("SKILL.md name must be %r (lowercase, hyphens, at most 64)" % SKILL.name)
    desc = fields.get("description", "").strip()
    if not desc or len(desc) > 1024:
        problems.append("SKILL.md description must be 1 to 1024 characters")
    if len(text.splitlines()) > 500:
        problems.append("SKILL.md is over 500 lines")


def check_hosts():
    for p in files():
        if p.resolve() == SELF or p.suffix in {".png", ".zip"}:
            continue
        text = p.read_text(errors="ignore")
        rel = p.relative_to(ROOT)
        for m in FORBIDDEN.finditer(text):
            problems.append("%s: names a forbidden API or MCP address: %s" % (rel, m.group(0)))
        if p.suffix in CODE_SUFFIXES and "tests" not in rel.parts:
            for host in set(URL.findall(text)):
                if host not in ALLOWED_CALL_HOSTS | LINK_ONLY_HOSTS:
                    problems.append("%s: code mentions host %s; only the two Polymarket API hosts may be called" % (rel, host))


def check_curl():
    for p in SKILL.rglob("*.md"):
        for line in p.read_text().splitlines():
            s = line.strip()
            if not s.startswith("curl "):
                continue
            rel = p.relative_to(ROOT)
            if not s.startswith("curl -q "):
                problems.append("%s: curl must start with -q: %s" % (rel, s))
            for need in ("--proto =https", "--max-redirs 0"):
                if need not in s:
                    problems.append("%s: curl needs %s: %s" % (rel, need, s))
            if re.search(r"(^|\s)(-L|--location)(\s|$)", s) or "-b " in s or "-c " in s or "--cookie" in s:
                problems.append("%s: curl must not follow redirects or use cookies: %s" % (rel, s))
            for host in URL.findall(s):
                if host not in ALLOWED_CALL_HOSTS:
                    problems.append("%s: curl calls %s" % (rel, host))


check_frontmatter()
check_hosts()
check_curl()
if problems:
    print("\n".join("FAIL " + x for x in problems))
    sys.exit(1)
print("check.py: frontmatter, hosts and curl settings OK")
