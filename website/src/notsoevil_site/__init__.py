import argparse
import re
from collections import defaultdict
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

from .book import Chapter, contents, render, slug

BOOK = "Not so evil patterns"
TAGLINE = "Great idea. Perfect execution."
REPO = "https://github.com/SuperMiaw/book-not-so-evil-patterns"


def public_url(value: str):
    url = urlsplit(value)
    if (
        url.scheme not in ("http", "https")
        or not url.hostname
        or url.username is not None
        or url.query
        or url.fragment
        or not re.fullmatch(r"[a-zA-Z0-9._~/-]*", url.path)
        or any(part in (".", "..") for part in url.path.split("/"))
        or "//" in url.path
        or not re.fullmatch(r"[a-zA-Z0-9.-]+(?::[0-9]+)?", url.netloc)
    ):
        raise ValueError(f"Expected an HTTP(S) URL with optional base path: {value}")
    _ = url.port
    return value.rstrip("/") + "/"


def listing(chapters: list[Chapter]):
    rows = "".join(
        f'<li value="{int(c.number)}"><a href="{c.page}"><span>{c.number}</span>{escape(c.title)}</a>'
        f"<small>{escape(c.category)}</small></li>"
        for c in chapters
    )
    return f"<ol>{rows}</ol>"


def pages(chapters: list[Chapter], base: str, repo: str):
    files = {}
    links = "".join(f'<a href="{c.page}">{c.number}</a>' for c in chapters)

    def page(path: str, title: str, description: str, body: str, original: str = ""):
        canonical = f'<link rel="canonical" href="{base}{path}">' if base else ""
        source = f' · <a href="{repo}blob/main/patterns/{original}">Original Markdown</a>' if original else ""
        files[path or "index.html"] = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
{canonical}
<link rel="stylesheet" href="site.css">
<script defer src="site.js"></script>
</head>
<body class="{"cover" if not path else "reading"}">
<a class="skip" href="#main">Skip to content</a>
<nav aria-label="Book"><a href="index.html">Home</a> <a href="contents.html#contents">Contents</a>
<a href="categories.html">Categories</a> <a id="random" href="contents.html#contents">Random pattern</a></nav>
<main id="main">{body}</main>
<footer>© 2026 SuperMiaw · <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a> ·
<a href="{repo}">GitHub repository</a>{source}</footer>
<div hidden id="patterns">{links}</div>
</body>
</html>
"""

    page(
        "",
        BOOK,
        f"{BOOK}. {TAGLINE}",
        f"""<svg class="seal" viewBox="0 0 240 240" aria-hidden="true" fill="none" stroke="currentColor">
<circle cx="120" cy="120" r="115"/><circle cx="120" cy="120" r="110" stroke-dasharray="1 5"/>
<circle cx="120" cy="120" r="96"/><circle cx="120" cy="120" r="91"/>
<path d="M120 24 203 168H37Z M120 216 37 72H203Z" opacity=".45"/>
<path fill="currentColor" d="M120 0l4 15-4 15-4-15z M120 210l4 15-4 15-4-15z
M0 120l15-4 15 4-15 4z M210 120l15-4 15 4-15 4z"/>
<path fill="#191619" stroke-width="2" d="M72 65Q89 71 102 89Q120 83 138 89Q151 71 168 65
L166 107Q184 146 120 175Q56 146 74 107Z"/>
<path d="M81 82L95 95 82 103Z M159 82L145 95 158 103Z M120 139v7m-9 4q6 0 9-4q3 4 9 4
M91 137l-33-4m36 11-31 6m86-13 33-4m-36 11 31 6"/>
<path fill="currentColor" d="M86 113Q105 112 111 128Q93 130 86 113M154 113Q135 112 129 128Q147 130 154 113
M116 136h8l-4 4z M120 95q-9 8 0 15q-16-5 0-15"/>
<path stroke="#191619" stroke-width="3" d="M99 115v12m42-12v12"/>
</svg>
<h1>{BOOK}</h1>
<p><em>{TAGLINE}</em></p>
<p><a href="{chapters[0].page}">Start reading →</a></p>
<a id="contents" href="contents.html#contents">Table of contents</a>
<img src="assets/mascot.png" width="1536" height="1024" alt="Our perfectly productive mascot">""",
    )
    page(
        "contents.html",
        f"Contents · {BOOK}",
        f"Read {BOOK} in chapter order.",
        '<h1 id="contents">Contents</h1>' + listing(chapters),
    )
    groups = defaultdict(list)
    for c in chapters:
        groups[c.category].append(c)
    page(
        "categories.html",
        f"Categories · {BOOK}",
        f"Browse {BOOK} by category.",
        "<h1>Categories</h1>" + "".join(f"<h2>{escape(k)}</h2>{listing(groups[k])}" for k in sorted(groups)),
    )
    for c in chapters:
        page(
            c.page,
            f"{c.title} · {BOOK}",
            f"Pattern {c.number} in {BOOK}. {c.title} · {c.category}",
            f"""<article><h1 id="{slug(c.title)}">{escape(c.title)}</h1>
<p>Pattern {c.number} · Category: {escape(c.category)}</p>
<p>{c.dates}</p>
{c.body}</article>""",
            c.filename,
        )
    files["robots.txt"] = "User-agent: *\nAllow: /\n"
    if base:
        files["robots.txt"] += f"Sitemap: {base}sitemap.xml\n"
        urls = "".join(
            f"<url><loc>{base}{'' if p == 'index.html' else p}</loc></url>\n" for p in files if p.endswith(".html")
        )
        files["sitemap.xml"] = f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n'
    return files


def build(source: Path, output: Path, site_url="", repository=REPO):
    source, output = source.resolve(), output.resolve()
    if (
        output == source
        or source.is_relative_to(output)
        or any(output.is_relative_to(source / name) for name in ("patterns", "assets"))
    ):
        raise ValueError(f"Unsafe output: {output}")
    if output.exists() and any(output.iterdir()):
        raise ValueError(f"Output must be empty: {output}")
    chapters = contents(source)
    render(source, chapters)
    files = pages(chapters, public_url(site_url) if site_url else "", public_url(repository))
    mascot = (source / "assets/mascot.png").read_bytes()
    package = Path(__file__).parent
    for name in ("site.js", "site.css"):
        files[name] = (package / name).read_text()
    output.mkdir(parents=True, exist_ok=True)
    (output / "assets").mkdir()
    (output / "assets/mascot.png").write_bytes(mascot)
    for name, content in files.items():
        with (output / name).open("x", encoding="utf-8") as file:
            file.write(content)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["build"])
    parser.add_argument("--source", type=Path, default=Path(".."))
    parser.add_argument("--output", type=Path)
    parser.add_argument("--site-url", help="Public URL including any project path")
    parser.add_argument("--repository", default=REPO)
    args = parser.parse_args()
    output = args.output or args.source / "dist"
    try:
        build(args.source, output, args.site_url, args.repository)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(f"Built {output.resolve()}")
