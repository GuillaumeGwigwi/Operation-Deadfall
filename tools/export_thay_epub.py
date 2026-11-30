"""Exporte le HTML public dans un EPUB 3 redistribuable hors ligne."""
import base64
from datetime import datetime, timezone
from html import escape
from io import BytesIO
from pathlib import Path
import tempfile
from uuid import NAMESPACE_URL, uuid5
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile

from bs4 import BeautifulSoup
from PIL import Image

SITE = Path(__file__).resolve().parents[1] / 'site'
TITLE = 'Thay, terres et pouvoirs · 1483 CV'
CSS = """
body { margin: 4%; font-family: serif; line-height: 1.45; }
h1, h2, h3, h4 { line-height: 1.15; break-after: avoid; }
h2 { border-bottom: thin solid; padding-bottom: .25em; }
h3 { margin-bottom: .3em; }
p { margin: .55em 0; }
img { max-width: 100%; height: auto; }
figure { margin: 1em 0; text-align: center; }
figcaption, .running { font-size: .85em; }
.running, .lead { font-style: italic; }
.cover { text-align: center; }
.cover img, .effigy img { display: block; max-height: 62vh; margin: auto; }
.devotion img { width: 4em; float: left; margin: 0 1em .3em 0; }
.devotion { clear: both; padding-top: .5em; }
th, td { padding: .3em; text-align: left; border-bottom: thin solid; }
table { border-collapse: collapse; width: 100%; }
nav ol { padding-left: 1.4em; }
nav li { margin-bottom: .3em; }
"""
CONTAINER = """<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
<rootfiles><rootfile full-path="EPUB/book.opf" media-type="application/oebps-package+xml"/></rootfiles></container>"""


def document(title, body):
    return f'''<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="fr" lang="fr"><head><title>{escape(title)}</title><link rel="stylesheet" href="book.css" type="text/css"/></head><body>{body}</body></html>'''


def jpeg(uri):
    data = base64.b64decode(uri.split(',', 1)[1], validate=True)
    if uri.startswith('data:image/jpeg;'):
        return data
    with Image.open(BytesIO(data)) as original:
        image = original.convert('RGBA')
        paper = Image.new('RGB', image.size, 'white')
        paper.paste(image, mask=image.getchannel('A'))
        out = BytesIO()
        paper.save(out, 'JPEG', quality=92, optimize=True)
        return out.getvalue()


def export():
    source = SITE / 'livre-du-thay.html'
    book = BeautifulSoup(source.read_bytes(), 'html.parser', from_encoding='utf-8')
    package = ET.Element('package', {'xmlns': 'http://www.idpf.org/2007/opf',
                          'version': '3.0', 'unique-identifier': 'book-id'})
    meta = ET.SubElement(package, 'metadata', {'xmlns:dc': 'http://purl.org/dc/elements/1.1/'})
    ET.SubElement(meta, 'dc:title').text = TITLE
    ET.SubElement(meta, 'dc:language').text = 'fr'
    ET.SubElement(meta, 'dc:identifier', id='book-id').text = uuid5(NAMESPACE_URL, TITLE).urn
    stamp = datetime.fromtimestamp(source.stat().st_mtime, timezone.utc)
    ET.SubElement(meta, 'meta', property='dcterms:modified').text = stamp.strftime('%Y-%m-%dT%H:%M:%SZ')
    manifest = ET.SubElement(package, 'manifest')
    spine = ET.SubElement(package, 'spine')
    resources = {}

    def add(name, media, content, prop=None):
        attrs = {'id': Path(name).stem, 'href': name, 'media-type': media}
        if prop:
            attrs['properties'] = prop
        ET.SubElement(manifest, 'item', attrs)
        resources[name] = content

    def chapter(key, title, body):
        add(key + '.xhtml', 'application/xhtml+xml', document(title, body),
            'nav' if key == 'sommaire' else None)
        ET.SubElement(spine, 'itemref', idref=key)

    add('book.css', 'text/css', CSS)
    # Inclut uniquement les illustrations affichées dans le livre public.
    images = {}
    for img in book.main.select('img'):
        uri = img['src']
        if uri not in images:
            name = f'images/illustration-{len(images) + 1:02}.jpg'
            add(name, 'image/jpeg', jpeg(uri), 'cover-image' if not images else None)
            images[uri] = name
        img['src'] = images[uri]

    for node in book.main.select('footer, .map-hint'):
        node.decompose()
    for button in book.main.select('button.map'):
        button.unwrap()
    for link in book.main.select('a[href]'):
        key = link['href'].removeprefix('#')
        link['href'] = key + '.xhtml'

    chapter('couverture', TITLE, str(book.select_one('.cover')))
    sections = book.main.find_all('section', recursive=False)
    groups = {}
    for section in sections:
        part = section.select_one('.running').get_text(strip=True)
        groups.setdefault(part, []).append(section)
    toc = []
    for part, entries in groups.items():
        links = ''.join(f'<li><a href="{s["id"]}.xhtml">{escape(s.h2.get_text(strip=True))}</a></li>'
                        for s in entries)
        toc.append(f'<li><span>{escape(part)}</span><ol>{links}</ol></li>')
    chapter('sommaire', 'Sommaire', '<nav epub:type="toc" id="sommaire"><h1>Sommaire</h1><ol>'
            + ''.join(toc) + '</ol></nav>')
    for section in sections:
        chapter(section['id'], section.h2.get_text(strip=True), str(section))

    with tempfile.TemporaryDirectory(dir=SITE) as temp:
        output = Path(temp) / 'livre-du-thay.epub'
        with ZipFile(output, 'w', compression=ZIP_DEFLATED) as archive:
            archive.writestr('mimetype', 'application/epub+zip', compress_type=ZIP_STORED)
            archive.writestr('META-INF/container.xml', CONTAINER)
            archive.writestr('EPUB/book.opf', ET.tostring(package, encoding='utf-8'))
            for name, content in resources.items():
                archive.writestr('EPUB/' + name, content)
        output.replace(SITE / output.name)


if __name__ == '__main__':
    export()
