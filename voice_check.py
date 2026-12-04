#!/usr/bin/env python3
"""Aseel voice checker.

Checks writing against rules.yml: punctuation, product names, retired or
unfinished lines, AI tells, dignity words and sentence case. Works on
Markdown, plain text, HTML files and live web pages.

  python voice_check.py README.md content/
  python voice_check.py --url https://aseelapp.com/
  python voice_check.py --urls-file pages.txt --format markdown > report.md
  echo "Some text" | python voice_check.py -

Exit code 1 when a finding at or above --fail-on (default: error) is found.
Text inside `code`, fenced code blocks, URLs and between
<!-- voice-check: off --> and <!-- voice-check: on --> is skipped.
"""
import argparse
import json
import os
import re
import sys
import urllib.request
from dataclasses import dataclass, asdict
from html.parser import HTMLParser

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("voice_check needs PyYAML. Run: pip install pyyaml")

HERE = os.path.dirname(os.path.abspath(__file__))
LEVELS = {"suggestion": 0, "warning": 1, "error": 2}
TEXT_EXT = {".md", ".markdown", ".mdx", ".txt", ".html", ".htm"}
USER_AGENT = "AseelVoiceCheck/1.0 (+https://github.com/marijn-ui/aseel-voice)"


@dataclass
class Finding:
    source: str
    line: int
    col: int
    level: str
    rule: str
    found: str
    message: str


@dataclass
class Doc:
    source: str
    lines: list      # text lines to check
    headings: list   # (line_no, text) pairs for the sentence-case check


# ---------------------------------------------------------------- loading

def _blank(m):
    """Replace a match with spaces, keeping newlines so line numbers hold."""
    return re.sub(r"[^\n]", " ", m.group(0))


def from_markdown(source, text):
    text = text.replace("\r\n", "\n")
    text = re.sub(r"\A---\n.*?\n---\n", _blank, text, flags=re.S)          # front matter
    text = re.sub(r"<!--\s*voice-check:\s*off\s*-->.*?(<!--\s*voice-check:\s*on\s*-->|\Z)",
                  _blank, text, flags=re.S)
    text = re.sub(r"<!--.*?-->", _blank, text, flags=re.S)                   # comments
    text = re.sub(r"^(```|~~~).*?^\1[^\n]*$", _blank, text, flags=re.S | re.M)  # fences
    text = re.sub(r"`[^`\n]+`", _blank, text)                                # inline code
    text = re.sub(r"\]\([^)\s]+\)", _blank, text)                            # link targets
    text = re.sub(r"https?://\S+", _blank, text)                             # bare URLs
    lines = text.split("\n")
    headings = []
    for i, line in enumerate(lines, 1):
        m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
        if m:
            headings.append((i, m.group(1)))
    return Doc(source, lines, headings)


class _HTMLText(HTMLParser):
    SKIP = {"script", "style", "noscript", "svg", "template", "code", "pre"}
    BLOCK = {"p", "div", "section", "article", "header", "footer", "nav", "li", "ul", "ol",
             "h1", "h2", "h3", "h4", "h5", "h6", "br", "tr", "td", "th", "button", "a",
             "title", "label", "span", "main", "aside", "figcaption", "option"}
    HEAD = {"h1", "h2", "button", "title"}  # h3+ are often card titles and people's names

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.chunks, self.headings = [], []
        self._skip, self._head, self._buf = 0, [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.SKIP:
            self._skip += 1
        if tag == "meta" and (a.get("name") or a.get("property") or "").lower() in (
                "description", "og:title", "og:description", "twitter:title",
                "twitter:description"):
            if a.get("content"):
                self._emit(a["content"].strip())
        if tag == "img" and a.get("alt"):
            self._emit(a["alt"].strip())
        if tag in self.BLOCK:
            self._flush()
        if tag in self.HEAD:
            self._head.append(tag)

    def handle_endtag(self, tag):
        if tag in self.SKIP and self._skip:
            self._skip -= 1
        if tag in self.BLOCK:
            self._flush()
        if tag in self.HEAD and self._head:
            self._head.pop()

    def handle_data(self, data):
        if not self._skip:
            self._buf.append(data)

    def _flush(self):
        text = re.sub(r"\s+", " ", "".join(self._buf)).strip()
        self._buf = []
        if text:
            self._emit(text, heading=bool(self._head))

    def _emit(self, text, heading=False):
        self.chunks.append(text)
        if heading:
            self.headings.append((len(self.chunks), text))


def from_html(source, text):
    p = _HTMLText()
    p.feed(text)
    p.close()
    p._flush()
    lines = [re.sub(r"https?://\S+", lambda m: " " * len(m.group(0)), c) for c in p.chunks]
    return Doc(source, lines, p.headings)


def load_path(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    if path.lower().endswith((".html", ".htm")):
        return from_html(path, text)
    return from_markdown(path, text)


def load_url(url):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read().decode(r.headers.get_content_charset() or "utf-8", "replace")
    return from_html(url, body)


def expand(paths):
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, files in os.walk(p):
                dirs[:] = [d for d in dirs if not d.startswith(".") and d != "node_modules"]
                for name in sorted(files):
                    if os.path.splitext(name)[1].lower() in TEXT_EXT:
                        yield os.path.join(root, name)
        else:
            yield p


# ---------------------------------------------------------------- rules

def compile_rules(path):
    with open(path, encoding="utf-8") as f:
        data = yaml.safe_load(f)
    rules = []
    for r in data["rules"]:
        flags = re.I if r.get("ignorecase") else 0
        r = dict(r)
        r["_except"] = [re.compile(e, flags) for e in r.get("except", [])]
        if "pattern" in r:
            r["_items"] = [(re.compile(r["pattern"], flags), None)]
        elif "swap" in r:
            r["_items"] = [(re.compile(r"(?<![\w.#/@-])(?:%s)(?![\w])" % k, flags), v)
                           for k, v in r["swap"].items()]
        elif "words" in r:
            alts = "|".join(re.escape(w).replace(r"\ ", r"\s+") for w in r["words"])
            r["_items"] = [(re.compile(r"(?<!\w)(?:%s)(?!\w)" % alts, flags), None)]
        else:
            r["_items"] = []
        rules.append(r)
    return data, rules


def _sentence_case_problems(text, allow, names):
    """Return capitalised words that should be lower case in a heading."""
    if text.isupper() or len(text.split()) < 2:
        return []
    t = text
    for n in names:  # multi-word names first, so "Do Good" is not flagged
        t = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(n), "x", t)
    words = re.findall(r"[\w'+’-]+|[.:?!|]", t)
    bad, start = [], True
    for w in words:
        if w in ".:?!|":
            start = True
            continue
        if start:
            start = False
            continue
        if w[0].isupper() and w not in allow and not re.fullmatch(r"[A-Z0-9]{2,}s?", w):
            bad.append(w)
    return bad


def check(doc, rules, data):
    out = []
    allow = set(data.get("proper_nouns", []))
    names = sorted([n for n in allow if " " in n], key=len, reverse=True)
    for r in rules:
        if r.get("check") == "sentence-case":
            for line_no, text in doc.headings:
                bad = _sentence_case_problems(text, allow, names)
                if bad:
                    fixed = text
                    for w in set(bad):
                        fixed = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(w), w.lower(), fixed)
                    out.append(Finding(doc.source, line_no, 1, r["level"], r["id"],
                                       text[:80], r["message"].format(match=text[:80], right=fixed[:80])))
            continue
        for i, line in enumerate(doc.lines, 1):
            if any(e.search(line) for e in r["_except"]):
                continue
            for rx, right in r["_items"]:
                for m in rx.finditer(line):
                    fix = right or ""
                    if fix and m.group(0)[0].isupper():  # keep the writer's capital
                        fix = fix[0].upper() + fix[1:]
                    msg = r["message"].format(match=m.group(0), right=fix)
                    out.append(Finding(doc.source, i, m.start() + 1, r["level"], r["id"],
                                       m.group(0), msg))
    return out


# ---------------------------------------------------------------- output

def report_text(findings):
    lines = []
    for f in findings:
        lines.append(f"{f.source}:{f.line}:{f.col}  {f.level:<10} {f.rule:<16} {f.message}  [found: {f.found}]")
    return "\n".join(lines)


def report_markdown(findings, sources, title="Aseel voice check"):
    counts = {lvl: sum(1 for f in findings if f.level == lvl) for lvl in LEVELS}
    out = [f"## {title}", "",
           f"{len(sources)} source(s) checked. "
           f"**{counts['error']} errors**, {counts['warning']} warnings, "
           f"{counts['suggestion']} suggestions.", ""]
    if not findings:
        out.append("Nothing to fix. Nice work.")
        return "\n".join(out)
    out.append("Errors block a merge. Warnings need a look. Suggestions are optional. "
               "Rules and reasons: [VOICE.md](https://github.com/marijn-ui/aseel-voice/blob/main/VOICE.md).")
    for src in sources:
        group = [f for f in findings if f.source == src]
        if not group:
            continue
        out += ["", f"### {src}", "", "| Level | Rule | Found | Fix | Times |", "|---|---|---|---|---|"]
        seen = {}
        for f in sorted(group, key=lambda f: (-LEVELS[f.level], f.rule)):
            key = (f.level, f.rule, f.found, f.message)
            seen[key] = seen.get(key, 0) + 1
        for (lvl, rule, found, msg), n in seen.items():
            found, msg = found.replace("|", "\\|"), msg.replace("|", "\\|")
            out.append(f"| {lvl} | {rule} | {found} | {msg} | {n} |")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check writing against the Aseel voice rules.")
    ap.add_argument("paths", nargs="*", help="files or folders to check, or - for stdin")
    ap.add_argument("--url", action="append", default=[], help="a web page to check")
    ap.add_argument("--urls-file", help="a file with one URL per line")
    ap.add_argument("--rules", default=os.path.join(HERE, "rules.yml"))
    ap.add_argument("--format", choices=["text", "markdown", "json"], default="text")
    ap.add_argument("--fail-on", choices=["error", "warning", "suggestion", "never"], default="error")
    ap.add_argument("--min-level", choices=list(LEVELS), default="suggestion",
                    help="hide findings below this level")
    ap.add_argument("--title", default="Aseel voice check")
    a = ap.parse_args(argv)

    data, rules = compile_rules(a.rules)
    docs, findings = [], []
    urls = list(a.url)
    if a.urls_file:
        with open(a.urls_file, encoding="utf-8") as f:
            urls += [u.strip() for u in f if u.strip() and not u.startswith("#")]
    for p in expand(a.paths):
        if p == "-":
            docs.append(from_markdown("stdin", sys.stdin.read()))
        else:
            docs.append(load_path(p))
    for u in urls:
        try:
            docs.append(load_url(u))
        except Exception as e:  # report and keep going
            findings.append(Finding(u, 0, 0, "warning", "fetch-failed", "", f"Could not read page: {e}"))
    for d in docs:
        findings += check(d, rules, data)
    findings = [f for f in findings if LEVELS[f.level] >= LEVELS[a.min_level]]
    sources = [d.source for d in docs] + [f.source for f in findings if f.rule == "fetch-failed"]

    if a.format == "json":
        print(json.dumps([asdict(f) for f in findings], ensure_ascii=False, indent=2))
    elif a.format == "markdown":
        print(report_markdown(findings, sources, a.title))
    else:
        print(report_text(findings) or "Nothing to fix.")
        c = {lvl: sum(1 for f in findings if f.level == lvl) for lvl in LEVELS}
        print(f"\n{len(docs)} source(s): {c['error']} errors, {c['warning']} warnings, "
              f"{c['suggestion']} suggestions", file=sys.stderr)

    if a.fail_on != "never" and any(LEVELS[f.level] >= LEVELS[a.fail_on] for f in findings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
