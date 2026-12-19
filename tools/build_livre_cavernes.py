"""Reprendre les pages du prélude Homebrewery sans son interface de lecture."""
import base64
import gzip
import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
SOURCE = ROOT / "sources/site/livre"


def embedded(reader, name):
    return reader.split(f'id="{name}"', 1)[1].split(">", 1)[1].split("</script>", 1)[0]


def build():
    reader = (SITE / "prelude-cavernes-du-chaos-mj.html").read_text()
    data = json.loads(embedded(reader, "prelude-data"))
    official = gzip.decompress(base64.b64decode(embedded(reader, "official-hb-style"))).decode()
    pages = data["documents"][0]["pages"]
    links = []
    sections = []
    for number, page in enumerate(pages, 1):
        for level, anchor, title in re.findall(r'<h([12]) id="([^"]+)">(.*?)</h[12]>', page):
            links.append(f'<a class="level-{level}" href="#{anchor}"><span>{title}</span><b>{number}</b></a>')
        sections.append(f'<div class="page" id="p{number}">{page}'
                        f'<div class="pageNumber">{number}</div>'
                        '<a class="footnote" href="#sommaire">MJ · Sommaire</a></div>')
    sections.append('<nav class="page" id="sommaire" aria-label="Sommaire">'
                    '<h1>Sommaire</h1>' + ''.join(links) + '</nav>')
    output = f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(data['title'])} — MJ</title>
<style>{official}
{(SOURCE / 'cavernes.css').read_text()}</style></head>
<body><main class="brewRenderer"><div class="pages">{''.join(sections)}</div></main></body></html>"""
    (SITE / "livre-cavernes-du-chaos-mj.html").write_text(output)


if __name__ == "__main__":
    build()
