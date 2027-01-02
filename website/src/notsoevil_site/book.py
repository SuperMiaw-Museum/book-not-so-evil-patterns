import posixpath
import re
import unicodedata
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt

RESERVED = ["998-the-continuous-degradation-cycle.md", "999-the-technical-autobiography.md"]
SECTIONS = ["Problem", "Solution", "Benefits", "Success metric", "The ultimate achievement"]
ROW = re.compile(r"\| (\d{3}) \| \[([^\]]+)\]\(patterns/([\w-]+\.md)\) \| ([^|]+) \|")
MARKDOWN = MarkdownIt("commonmark", {"html": False})


@dataclass
class Chapter:
    number: str
    title: str
    filename: str
    category: str
    dates: str = ""
    body: str = ""
    tagline: str = ""

    @property
    def page(self):
        return self.filename[:-3] + ".html"


def slug(title: str):
    plain = unicodedata.normalize("NFD", title.lower())
    return re.sub(r"[^\w -]", "", plain.replace("™", "")).replace(" ", "-")


def contents(source: Path):
    lines = (source / "README.md").read_text().splitlines()
    start = lines.index("## Contents") + 1
    table = []
    for line in lines[start:]:
        if not line.strip() and not table:
            continue
        if not line.startswith("|"):
            break
        table.append(line)
    if table[:2] != ["| Pattern | Title | Category |", "|---:|---|---|"]:
        raise ValueError("Invalid Contents header")
    chapters = []
    for line in table[2:]:
        match = ROW.fullmatch(line)
        if not match:
            raise ValueError(f"Invalid Contents row: {line}")
        chapters.append(Chapter(*match.groups()))
    names = [c.filename for c in chapters]
    numbers = [c.number for c in chapters]
    if names[-2:] != RESERVED or numbers[-2:] != ["998", "999"] or numbers != sorted(set(numbers)) or "000" in numbers:
        raise ValueError("Invalid chapter order or reserved endings")
    if len({c.title.casefold() for c in chapters}) != len(chapters):
        raise ValueError("Duplicate chapter title")
    if set(names) != {p.name for p in (source / "patterns").glob("*.md")}:
        raise ValueError("Contents and patterns directory differ")
    return chapters


def date(value: str, label: str):
    if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", value):
        raise ValueError(f"Invalid {label} date: {value}")
    stamp = datetime.fromisoformat(value)
    absolute = stamp.strftime("%Y-%m-%d %H:%M:%S UTC")
    return f'{label} <time datetime="{value}" title="{absolute}">{absolute}</time>'


def render(source: Path, chapters: list[Chapter]):
    routes = {"README.md": "index.html", **{"patterns/" + c.filename: c.page for c in chapters}}
    anchors = {"index.html": {"contents"}}
    references = []
    for index, chapter in enumerate(chapters):
        name = chapter.filename
        if not re.fullmatch(rf"{chapter.number}-[a-z0-9]+(?:-[a-z0-9]+)*\.md", name):
            raise ValueError(f"Filename mismatch: {name}")
        raw = (source / "patterns" / name).read_text()
        header = f"# {chapter.title}\n\n**Pattern {chapter.number} · Category: {chapter.category}**\n\n"
        if not raw.startswith(header):
            raise ValueError(f"Metadata mismatch: {name}")
        dates = re.match(r"\*\*Created: (.*?)\*\*\n\n(?:\*\*Modified: (.*?)\*\*\n\n)?", raw[len(header) :])
        if not dates:
            raise ValueError(f"Missing dates: {name}")
        created, modified = dates.groups()
        chapter.dates = date(created, "Written")
        if modified is not None:
            chapter.dates += " · " + date(modified, "Updated")
            if modified < created:
                raise ValueError(f"Modified before creation: {name}")
        body, separator, footer = raw[len(header) + dates.end() :].strip().rpartition("\n---\n")
        expected = ["[Book](../README.md)", "[Contents](../README.md#contents)"]
        if index:
            expected.append(f"[← Previous]({chapters[index - 1].filename})")
        if index + 1 < len(chapters):
            expected.append(f"[Next →]({chapters[index + 1].filename})")
        if not body or not separator or footer.strip() != " · ".join(expected):
            raise ValueError(f"Invalid navigation: {name}")
        tokens = MARKDOWN.parse(body + "\n\n---\n\n" + footer)
        headings = []
        ids = anchors[chapter.page] = {slug(chapter.title)}
        for i, token in enumerate(tokens):
            if token.type == "heading_open":
                title = tokens[i + 1].content
                headings.append(title)
                anchor = slug(title)
                if anchor in ids or token.tag != "h2":
                    raise ValueError(f"Invalid heading: {name} {title}")
                ids.add(anchor)
                token.attrSet("id", anchor)
            for child in token.children or []:
                if child.type != "link_open":
                    continue
                href = str(child.attrGet("href"))
                url = urlsplit(href)
                if url.scheme in ("https", "http", "mailto"):
                    continue
                path = (
                    posixpath.normpath(posixpath.join("patterns", unquote(url.path)))
                    if url.path
                    else "patterns/" + name
                )
                if url.scheme or url.netloc or url.path.startswith("/") or path not in routes:
                    raise ValueError(f"Broken link in {name}: {href}")
                target = routes[path]
                fragment = unquote(url.fragment)
                if fragment:
                    references.append((name, target, fragment))
                if target == "index.html" and fragment == "contents":
                    target, fragment = "contents.html", "contents"
                child.attrSet(
                    "href",
                    (target if url.path else "")
                    + ("?" + url.query if url.query else "")
                    + ("#" + fragment if fragment else ""),
                )
        if name == "030-the-lightweight-alternative.md":
            if [token.type for token in tokens] != ["fence", "hr", "paragraph_open", "inline", "paragraph_close"]:
                raise ValueError(f"Expected ASCII illustration: {name}")
        else:
            tagline = re.match(r"> \*“([^\n]+)”\*\n", body)
            if headings != SECTIONS or tagline is None:
                raise ValueError(f"Invalid sections or tagline: {name}")
            chapter.tagline = tagline[1]
        chapter.body = MARKDOWN.renderer.render(tokens, MARKDOWN.options, {})
    for name, target, fragment in references:
        if fragment not in anchors[target]:
            raise ValueError(f"Broken anchor in {name}: {target}#{fragment}")
