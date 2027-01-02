import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

import pytest

from notsoevil_site import build, contents

ROOT = Path(__file__).resolve().parents[2]


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.dates = []
        self.robots = []
        self.descriptions = []
        self.feed(path.read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "id" in values:
            assert values["id"] not in self.ids
            self.ids.add(values["id"])
        if tag == "meta":
            if values.get("name", "").lower() in ("robots", "googlebot"):
                self.robots.append(values.get("content", ""))
            if values.get("name", "").lower() == "description":
                self.descriptions.append(values.get("content", ""))
        if tag == "time":
            self.dates.append(values["datetime"])
            assert values["title"].endswith("UTC")
        for key in ("href", "src"):
            if key in values:
                self.links.append(values[key])


def test_book(tmp_path):
    chapters = contents(ROOT)
    assert [c.number for c in chapters[-2:]] == ["998", "999"]
    sources = [ROOT / "README.md", ROOT / "assets/mascot.png", *sorted((ROOT / "patterns").glob("*.md"))]
    before = {path: path.read_bytes() for path in sources}
    build(ROOT, tmp_path)
    assert all(path.read_bytes() == data for path, data in before.items())
    assert (tmp_path / "assets/mascot.png").read_bytes() == before[sources[1]]
    pages = {path.name: Page(path) for path in tmp_path.glob("*.html")}
    assert set(pages) == {"index.html", "contents.html", "categories.html", *(c.page for c in chapters)}
    for name, page in pages.items():
        html = (tmp_path / name).read_text()
        assert "© 2026 SuperMiaw" in html and "CC BY-SA 4.0" in html
        assert '<a id="random" href="contents.html#contents">' in html
        assert "site.css" in page.links and "site.js" in page.links
        assert "main" in page.ids
        assert re.findall(r'<div hidden id="patterns">(.*?)</div>', html) == [
            "".join(f'<a href="{c.page}">{c.number}</a>' for c in chapters)
        ]
        assert 'rel="canonical"' not in html
        assert "https://creativecommons.org/licenses/by-sa/4.0/" in page.links
        for link in page.links:
            url = urlsplit(link)
            if url.scheme:
                continue
            assert not url.path.startswith("/")
            target = url.path or name
            assert (tmp_path / target).is_file()
            if url.fragment:
                assert url.fragment in pages[target].ids
    cover = (tmp_path / "index.html").read_text()
    assert "<svg" not in cover
    assert 'class="last-updated"' not in cover
    assert "assets/mascot.png" in pages["index.html"].links
    for c in chapters:
        raw = (ROOT / "patterns" / c.filename).read_text()
        html = (tmp_path / c.page).read_text()
        assert pages[c.page].dates == re.findall(r"^\*\*(?:Created|Modified): (.*?)\*\*$", raw, re.MULTILINE)
        for stamp in pages[c.page].dates:
            absolute = stamp.replace("T", " ").replace("Z", " UTC")
            assert f'<time datetime="{stamp}" title="{absolute}">{absolute}</time>' in html
        assert ("Updated <time" in html) == ("**Modified:" in raw)
        assert f"/patterns/{c.filename}" in html
        if c.number == "030":
            from html import unescape

            assert raw.split("```")[1].strip("\n") in unescape(html)
    assert "Next →" not in (tmp_path / chapters[-1].page).read_text()
    assert not (tmp_path / "sitemap.xml").exists()


@pytest.mark.parametrize("base", ["https://example.org", "https://example.org/book/"])
def test_public_urls(tmp_path, base):
    build(ROOT, tmp_path, base)
    prefix = base.rstrip("/") + "/"
    urls = {node.text for node in ElementTree.parse(tmp_path / "sitemap.xml").findall(".//{*}loc")}
    assert urls == {prefix + ("" if p.name == "index.html" else p.name) for p in tmp_path.glob("*.html")}
    assert prefix + "sitemap.xml" in (tmp_path / "robots.txt").read_text()
    for path in tmp_path.glob("*.html"):
        url = prefix + ("" if path.name == "index.html" else path.name)
        assert f'rel="canonical" href="{url}"' in path.read_text()


@pytest.mark.parametrize("stamp", ["2026-12-29T17:00:00Z", "2026-12-29T18:00:00+01:00"])
def test_revision_date(tmp_path, stamp):
    build(ROOT, tmp_path, updated_at=stamp)
    cover = (tmp_path / "index.html").read_text()
    assert 'Updated <time datetime="2026-12-29T17:00:00Z"' in cover
    assert 'title="2026-12-29 17:00:00 UTC">2026-12-29 17:00:00 UTC</time>' in cover
    assert Page(tmp_path / "index.html").dates == ["2026-12-29T17:00:00Z"]
    assert 'class="last-updated"' not in (tmp_path / "contents.html").read_text()


def test_indexing_readiness(tmp_path):
    base = "https://evil.miaw.fr/"
    build(ROOT, tmp_path, base)
    cover = (tmp_path / "index.html").read_text()
    assert "<title>Not so evil patterns — software engineering satire</title>" in cover
    assert "A satirical collection of software engineering patterns" in cover
    urls = {node.text for node in ElementTree.parse(tmp_path / "sitemap.xml").findall(".//{*}loc")}
    assert base + "sitemap.xml" in (tmp_path / "robots.txt").read_text()
    descriptions = set()
    for path in tmp_path.glob("*.html"):
        html = path.read_text()
        page = Page(path)
        assert not any("noindex" in rule.lower() for rule in page.robots)
        canonical = base + ("" if path.name == "index.html" else path.name)
        assert f'rel="canonical" href="{canonical}"' in html
        assert canonical in urls
        assert len(page.descriptions) == 1 and page.descriptions[0] and page.descriptions[0] not in descriptions
        descriptions.add(page.descriptions[0])
    first = contents(ROOT)[0]
    chapter = tmp_path / first.page
    assert "<article>" in chapter.read_text()
    assert "<h2" in chapter.read_text()
    raw = (ROOT / "patterns" / first.filename).read_text()
    tagline = re.search(r"> \*“([^\n]+)”\*", raw)
    assert tagline and tagline[1] in Page(chapter).descriptions[0]


def test_invalid_revision_date(tmp_path):
    with pytest.raises(ValueError, match="ISO 8601"):
        build(ROOT, tmp_path, updated_at="2026-12-29T17:00:00")
    assert not list(tmp_path.iterdir())


@pytest.fixture
def book(tmp_path):
    (tmp_path / "patterns").mkdir()
    for path in [ROOT / "README.md", *(ROOT / "patterns").glob("*.md")]:
        (tmp_path / path.relative_to(ROOT)).write_bytes(path.read_bytes())
    return tmp_path


def test_references(book):
    first, second = contents(book)[:2]
    path = book / "patterns" / first.filename
    raw = path.read_text()
    path.write_text(raw.replace("## Problem", f"## Problem\n\n[Here](#solution) [There]({second.filename}#problem)"))
    from notsoevil_site.book import render

    chapters = contents(book)
    render(book, chapters)
    assert f'href="{second.page}#problem"' in chapters[0].body
    assert 'href="#solution"' in chapters[0].body
    path.write_text(path.read_text().replace("#solution", "#missing"))
    with pytest.raises(ValueError, match="Broken anchor"):
        build(book, book / "out")


@pytest.mark.parametrize(
    "old,new,error",
    [
        ("Category: architecture", "Category: other", "Metadata"),
        ("2026-10-22T", "2026-02-30T", "day"),
        ("[Book]", "[Home]", "navigation"),
        ("## Problem", "## Problem\n\n[Missing](missing.md)", "Broken link"),
    ],
)
def test_bad_chapter(book, old, new, error):
    path = book / "patterns" / contents(book)[0].filename
    path.write_text(path.read_text().replace(old, new))
    with pytest.raises(ValueError, match=error):
        build(book, book / "out")
    assert not (book / "out").exists()


def test_renamed_chapter_keeps_original_route(book):
    from notsoevil_site.book import render

    chapter = contents(book)[0]
    new_title = "A renamed editorial title"
    path = book / "patterns" / chapter.filename
    path.write_text(path.read_text().replace(f"# {chapter.title}\n", f"# {new_title}\n", 1))
    readme = book / "README.md"
    readme.write_text(readme.read_text().replace(f"[{chapter.title}](patterns/", f"[{new_title}](patterns/", 1))
    chapters = contents(book)
    render(book, chapters)
    assert chapters[0].title == new_title
    assert chapters[0].filename == chapter.filename
    assert chapters[0].page == chapter.page
    assert f'href="{chapter.page}"' in chapters[1].body


@pytest.mark.parametrize("filename", ["777-website.md", "001-.md", "001-invalid_slug.md", "001--website.md"])
def test_invalid_chapter_filename(book, filename):
    from notsoevil_site.book import render

    chapters = contents(book)
    chapters[0].filename = filename
    with pytest.raises(ValueError, match="Filename mismatch"):
        render(book, chapters)


def test_order_and_output_protection(book):
    readme = book / "README.md"
    lines = readme.read_text().splitlines()
    lines[-2:] = reversed(lines[-2:])
    readme.write_text("\n".join(lines))
    with pytest.raises(ValueError, match="order"):
        contents(book)
    with pytest.raises(ValueError, match="Unsafe"):
        build(book, book / "patterns/output")
    (book / "occupied").mkdir()
    (book / "occupied/file").touch()
    with pytest.raises(ValueError, match="empty"):
        build(book, book / "occupied")
