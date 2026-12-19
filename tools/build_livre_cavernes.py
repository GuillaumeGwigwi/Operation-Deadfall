"""Reprendre les pages du prélude Homebrewery sans son interface de lecture."""
import argparse
import asyncio
import subprocess
import base64
import gzip
import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
SOURCE = ROOT / "sources/site/livre"
SLUGS = {"cavernes": "cavernes-du-chaos", "alaor": "dragon-d-alaor"}


def embedded(reader, name):
    return reader.split(f'id="{name}"', 1)[1].split(">", 1)[1].split("</script>", 1)[0]


async def from_source(engine, prelude):
    from build_preludes import CSS, PAGINATE, documents, measurement_page

    result = subprocess.check_output([
        'node', str(ROOT / 'tools/homebrewery/render_preludes.mjs'),
        '--stdout', '--engine', engine,
    ])
    rendered = json.loads(result)
    spec = next(item for item in rendered['specs'] if item['id'] == prelude)
    css = CSS.read_text()
    blocks = documents(spec)[0]['blocks']
    async with measurement_page(css) as page:
        pages = await page.evaluate(PAGINATE, blocks)
    return spec['title'], pages, css, rendered['renderer']


def from_reader(prelude):
    reader = (SITE / f"prelude-{SLUGS[prelude]}-mj.html").read_text()
    data = json.loads(embedded(reader, "prelude-data"))
    official = gzip.decompress(base64.b64decode(embedded(reader, "official-hb-style"))).decode()
    pages = data["documents"][0]["pages"]
    return data['title'], pages, official, None


def build(target, engine=None, prelude="cavernes"):
    if prelude == "cavernes" and engine == "official":
        from cavernes_official import build as compose
        return compose(target)
    title_text, pages, official, renderer = (
        asyncio.run(from_source(engine, prelude)) if engine else from_reader(prelude)
    )
    metadata = f'<meta name="generator" content="{escape(renderer)}">' if renderer else ''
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
<title>{escape(title_text)} — MJ</title>{metadata}
<style>{official}
{(SOURCE / 'cavernes.css').read_text()}</style></head>
<body><main class="brewRenderer"><div class="pages">{''.join(sections)}</div></main></body></html>"""
    target.write_text(output, encoding='utf-8')
    print(f"{target} — {renderer or 'lecteur existant'} — {len(pages)} pages + sommaire")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', choices=['classic', 'official'],
                        help='Recalculer depuis le Markdown. Sans option, reprendre le lecteur existant.')
    parser.add_argument('--prelude', choices=SLUGS, default='cavernes')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    target = args.output or SITE / f"livre-{SLUGS[args.prelude]}-mj.html"
    build(target, args.engine, args.prelude)
