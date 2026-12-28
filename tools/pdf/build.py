#!/usr/bin/env python3
import logging
import shutil
import sys
import tomllib
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

from bs4 import BeautifulSoup
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup
from weasyprint import CSS, HTML


ROOT = Path(__file__).resolve().parents[2]
PDF_DIR = Path(__file__).resolve().parent


def pages_in_nav(nav):
    for item in nav:
        for value in item.values():
            if isinstance(value, str):
                yield value
            else:
                yield from pages_in_nav(value)


def page_path(root, source):
    path = Path(source)
    if path.name == "index.md":
        return root / path.parent / "index.html"
    return root / path.with_suffix("") / "index.html"


def make_sections(site_root, language_root, nav, site_url):
    paths = [page_path(language_root, source).resolve() for source in pages_in_nav(nav)]
    if len(paths) != len(set(paths)):
        raise ValueError("The PDF navigation contains duplicate pages")
    page_ids = {path: f"page-{number}" for number, path in enumerate(paths, 1)}
    articles = []
    anchors = {}

    for path in paths:
        soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
        article = soup.select_one("article.md-content__inner")
        if article is None:
            raise ValueError(f"No rendered article found in {path}")
        for permalink in article.select("a.headerlink"):
            permalink.decompose()
        for element in article.select("[id]"):
            original = element["id"]
            if (path, original) in anchors:
                raise ValueError(f"Duplicate anchor {original!r} in {path}")
            element["id"] = f"{page_ids[path]}--{original}"
            anchors[path, original] = element["id"]
        articles.append(article)

    for path, article in zip(paths, articles, strict=True):
        page_url = urljoin(site_url, path.relative_to(site_root).as_posix().removesuffix("index.html"))
        for image in article.select("img[src]"):
            src = urlsplit(image["src"])
            if src.scheme or src.netloc or src.path.startswith("/"):
                raise ValueError(f"PDF images must be local: {image['src']} in {path}")
            image_path = (path.parent / unquote(src.path)).resolve()
            if not image_path.is_relative_to(site_root) or not image_path.is_file():
                raise FileNotFoundError(f"Image {image['src']} referenced by {path}")
            image["src"] = image_path.as_uri()
        for link in article.select("a[href]"):
            href = link["href"]
            parsed = urlsplit(href)
            if parsed.scheme or parsed.netloc:
                continue
            target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
            if target.is_dir():
                target = target / "index.html"
            anchor = unquote(parsed.fragment)
            if target in page_ids and not parsed.query:
                if anchor:
                    anchor_id = anchors.get((target, anchor))
                    if anchor_id is None:
                        raise ValueError(f"Unknown anchor {href!r} in {path}")
                else:
                    anchor_id = page_ids[target]
                link["href"] = f"#{anchor_id}"
            else:
                link["href"] = urljoin(page_url, href)
    return [(page_ids[path], Markup(str(article))) for path, article in zip(paths, articles, strict=True)]


class RenderErrors(logging.Handler):
    def __init__(self):
        super().__init__(logging.ERROR)
        self.messages = []

    def emit(self, record):
        self.messages.append(record.getMessage())


def main():
    config = tomllib.loads((ROOT / "zensical.toml").read_text(encoding="utf-8"))["project"]
    site_root = (ROOT / config.get("site_dir", "site")).resolve()
    docs_root = (ROOT / config.get("docs_dir", "docs")).resolve()
    languages = config["plugins"]["i18n"]["languages"]
    env = Environment(loader=FileSystemLoader(PDF_DIR), autoescape=select_autoescape(["html"]))
    template = env.get_template("template.html")
    style = CSS(filename=PDF_DIR / "style.css")
    errors = RenderErrors()
    logger = logging.getLogger("weasyprint")
    logger.addHandler(errors)
    try:
        for language in languages:
            if not language.get("build", True):
                continue
            locale = language["locale"]
            language_root = site_root if language.get("default") else site_root / locale
            sections = make_sections(site_root, language_root, language["nav"], config["site_url"])
            html = template.render(
                locale=locale,
                title=language.get("site_name", config["site_name"]),
                sections=sections,
                header_image=(PDF_DIR / "header.png").as_uri(),
                footer_image=(PDF_DIR / "footer.png").as_uri(),
            )
            errors.messages.clear()
            document = HTML(string=html, base_url=ROOT.as_uri()).render(stylesheets=[style])
            if errors.messages:
                raise RuntimeError("\n".join(errors.messages))
            output = language_root / "metodika.pdf"
            document.write_pdf(output)
            shutil.copyfile(output, docs_root / locale / "metodika.pdf")
            print(f"{locale}: {output} ({len(document.pages)} pages)")
    finally:
        logger.removeHandler(errors)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, RuntimeError) as error:
        sys.exit(f"PDF generation failed: {error}")
