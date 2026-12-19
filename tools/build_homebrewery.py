"""Assembler un manuscrit Homebrewery V3 paginé, avec ses images locales."""
import argparse
import base64
import json
import subprocess
from html import escape
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
CSS = ROOT / 'sources/site/politique/homebrewery-officiel/homebrewery-v3-phb.offline.css'
MIME = {'.png': 'png', '.jpg': 'jpeg', '.jpeg': 'jpeg', '.webp': 'webp'}


def build(source, engine, output):
    if output.suffix.lower() != '.html' or output.resolve() == source.resolve():
        raise ValueError('Prévoir un fichier HTML distinct du manuscrit')
    result = json.loads(subprocess.check_output([
        'node', str(ROOT / 'tools/homebrewery/render_book.mjs'), '--engine', engine
    ], input=source.read_bytes()))
    sections = []
    title = source.stem
    for n, fragment in enumerate(result['pages'], 1):
        soup = BeautifulSoup(fragment, 'html.parser')
        if n == 1 and soup.h1:
            title = soup.h1.get_text(' ', strip=True)
        for img in soup.select('img'):
            path = (source.parent / img['src']).resolve()
            if not path.is_relative_to(source.resolve().parent) or path.suffix.lower() not in MIME:
                raise ValueError(f'Page {n} — image locale attendue dans le dossier du manuscrit')
            original = img['src']
            img['src'] = 'data:image/' + MIME[path.suffix.lower()] + ';base64,' + base64.b64encode(path.read_bytes()).decode()
            if 'style' in img:
                img['style'] = img['style'].replace(f'url({original})', f'url({img["src"]})')
        if not soup.select_one('.pageNumber'):
            soup.append(soup.new_tag('div', attrs={'class': 'pageNumber'}))
            soup.contents[-1].string = str(n)
        sections.append(f'<section class="page" id="p{n}">{soup}</section>')
    screen = (ROOT / 'sources/site/livre/cavernes.css').read_text()
    output.write_text(f"""<!doctype html><html lang="fr"><head><meta charset="utf-8">
<meta name="generator" content="{escape(result['renderer'])}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><style>{CSS.read_text()}
{screen}
@media print, screen and (min-width:836px) {{ .column-break {{ break-before:column }} }}
@media screen and (max-width:835px) {{ .brewRenderer .pages > .page {{ overflow-x:clip }} .page img {{ max-width:100%; height:auto }} }}</style></head><body><main class="brewRenderer">
<div class="pages">{''.join(sections)}</div></main></body></html>""", encoding='utf-8')
    print(output, result['renderer'], len(sections), 'page(s)')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--engine', choices=['official', 'classic'], required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    build(args.source, args.engine, args.output)
