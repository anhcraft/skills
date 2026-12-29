"""Refresh official English texts. Python 3.10+ with pypdf 6.21.4."""
import argparse
import hashlib
import io
import re
import shutil
import uuid
from contextlib import contextmanager
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.request import urlopen

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1] / "references"
INDEX = "https://cppa.ca.gov/regulations/"
CELLAR = "https://publications.europa.eu/resource/cellar/"
EU = {
    "eu-gdpr": CELLAR + "5f2552c2-cc45-11e6-ad7c-01aa75ed71a1.0022.03/DOC_1",
    "eu-gdpr-original": CELLAR + "3e485e15-11bd-11e6-ba9a-01aa75ed71a1.0006.03/DOC_1",
}


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def fetch(url):
    def trusted(address):
        u = urlsplit(address)
        return u.scheme == "https" and u.hostname in {"cppa.ca.gov", "publications.europa.eu"}

    check(trusted(url), "Unexpected source URL")
    with urlopen(url, timeout=60) as response:
        check(response.status == 200 and trusted(response.url), "Check official source")
        data = response.read(16_000_001)
        check(0 < len(data) <= 16_000_000, "Unexpected download size")
        return data


def sources():
    html = fetch(INDEX).decode()
    urls = EU.copy()
    for key, label in [("ca-ccpa", "California Consumer Privacy Act"),
                       ("ca-ccpa-regulations", "CCPA Regulations")]:
        matches = re.findall(r'<a\s+href="([^"]+\.pdf)"[^>]*>\s*' + label +
                             r'\s+\(Current\)\s*</a>', html, re.I)
        check(len(matches) == 1, f"Check current edition of {key} at {INDEX}")
        urls[key] = urljoin(INDEX, matches[0])
    return urls


def europe(data, original):
    body = ET.fromstring(data).find("{*}body")
    check(body is not None, "Missing EU document body")

    def flatten(node):
        block = node.tag.split("}")[-1] in {"div", "p", "tr", "li", "br"}
        sep = "\n" if block else ""
        parts = [sep, node.text or ""]
        for child in node:
            parts.extend([flatten(child), child.tail or ""])
        return "".join(parts) + sep

    raw = flatten(body)
    lines = [" ".join(line.split()) for line in raw.splitlines() if line.strip()]
    articles = [int(m[1]) for line in lines if (m := re.fullmatch(r"Article (\d+)", line))]
    check(articles == list(range(1, 100)), "Incomplete GDPR articles")
    if original:
        preamble = lines[:lines.index("HAVE ADOPTED THIS REGULATION:")]
        check([x for x in preamble if re.fullmatch(r"\(\d+\)", x)] ==
              [f"({i})" for i in range(1, 174)], "Incomplete recitals")
        title = "GDPR as published on 2016-05-04, including recitals"
    else:
        check("02016R0679" in raw and "23.5.2018" in raw, "Check GDPR corrections")
        title = "GDPR consolidated articles, including the 2018 corrigendum"
    return title, "\n\n".join(("## " if re.fullmatch(r"Article \d+", x) else "") + x
                              for x in lines)


def california(data, regs, today):
    check(data.startswith(b"%PDF") and b"%%EOF" in data[-1024:], "Incomplete PDF")
    pdf = PdfReader(io.BytesIO(data))
    pages = []
    for i, page in enumerate(pdf.pages, 1):
        text = page.extract_text()
        header = f"Page {i} of {len(pdf.pages)}"
        check(header in text and len(text) > 100, f"Check PDF page {i}")
        pages.append(text.split(header, 1)[1].strip())
    match = re.search(r"effective\s+(\d+/\d+/\d{4})", pages[0], re.I)
    check(match, "Missing effective date")
    effective = datetime.strptime(match[1], "%m/%d/%Y").date()
    check(effective <= today, "Future edition cannot replace current law")
    start = 3 if regs else 2
    toc = "\n".join(pages[:start])
    if regs:
        boundary = next((i for i, page in enumerate(pages) if "CHAPTER 2." in page), None)
        check(boundary and "CONFLICT OF INTEREST" in pages[boundary].upper(),
              "Check Chapter 1 boundary")
        pages = pages[:boundary]
    pattern = r"§\s*7\d{3}" if regs else r"1798\.\d+(?:\.\d+)?"
    ids = re.findall(r"(?m)^(" + pattern + r")\.", toc)
    check(len(ids) >= (61 if regs else 45) and len(set(ids)) == len(ids),
          "Review California contents")
    lines = []
    position = 0
    for line in "\n".join(pages[start:]).splitlines():
        line = line.strip()
        if position < len(ids) and line.startswith(ids[position] + "."):
            line = "\n## " + line + "\n"
            position += 1
        if line:
            lines.append(line)
    check(position == len(ids), f"Missing California sections {ids[position:]}")
    title = "CCPA regulations, Title 11, Division 6, Chapter 1" if regs else "California Consumer Privacy Act"
    return f"{title}, effective {effective}", "\n".join(lines)


@contextmanager
def staging(root):
    # Inherit the installation folder's ACL on Windows.
    folder = root / (".laws-" + uuid.uuid4().hex)
    folder.mkdir()
    try:
        yield folder
    finally:
        if folder.exists():
            shutil.rmtree(folder)


def refresh(root=ROOT):
    today = datetime.now(timezone.utc).date()
    notes = [f"# Offline legal sources\n\nRetrieved {today} UTC. Verify later amendments before relying on these snapshots.",
             "European Union, Regulation (EU) 2016/679. [Official Journal](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng). "
             "GDPR applies from 2018-05-25. Use the consolidated articles for corrections and the original for recitals. "
             "Only the Official Journal is authentic. © European Union, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) "
             "for the consolidated text under the [EUR-Lex reuse notice](https://eur-lex.europa.eu/content/legal-notice/legal-notice.html). "
             "The updater refreshes fixed EU editions. Check EUR-Lex for new editions and revise EU identifiers and checks when needed.",
             f"[California Privacy Protection Agency]({INDEX}). Current statute and implementing regulations. "
             "Legal texts retain their own status outside the repository license. "
             "Converted XHTML and PDF to Markdown with normalized spacing and headings. "
             "Removed PDF running headers, tables of contents and the unrelated California Chapter 2. "
             "Check originals for layout, footnotes and extraction errors."]
    bundle = root / "laws"
    with staging(root) as stage:
        for key, url in sources().items():
            data = fetch(url)
            title, text = (europe(data, key.endswith("original")) if key in EU else
                           california(data, key.endswith("regulations"), today))
            check(len(text) > 100000 and "\ufffd" not in text, f"Check extraction for {key}")
            file = stage / (key + ".md")
            file.write_text(f"# {title}\n\n{text.strip()}\n", encoding="utf8", newline="\n")
            previous = bundle / file.name
            if previous.exists():
                check(file.stat().st_size >= previous.stat().st_size * .98, "Review shorter edition")
                old = re.search(r"effective (\d{4}-\d\d-\d\d)", previous.read_text("utf8").splitlines()[0])
                if old:
                    check(title[-10:] >= old[1], "Refusing older edition")
            notes.append(f"## [{title}]({url})\n\n[{key}.md]({key}.md)\n\nSource SHA-256 `{hashlib.sha256(data).hexdigest()}`")
        (stage / "SOURCES.md").write_text("\n\n".join(notes) + "\n", encoding="utf8", newline="\n")
        backup = root / "laws.previous"
        check(not backup.exists(), "Review laws.previous before updating")
        if bundle.exists():
            check(not bundle.is_symlink() and all(
                f.is_file() and not f.is_symlink() and (stage / f.name).is_file()
                for f in bundle.iterdir()), "Unexpected files in generated bundle")
            bundle.rename(backup)
        try:
            stage.rename(bundle)
        except BaseException:
            if backup.exists():
                backup.rename(bundle)
            raise
        if backup.exists():
            shutil.rmtree(backup)


if __name__ == "__main__":
    argparse.ArgumentParser(description=__doc__).parse_args()
    refresh()
