"""Contrôler une copie isolée du livre et produire des captures de relecture."""
import argparse
import shutil
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

CHECK = """async () => {
  const issues = [];
  const sheets = [...document.querySelectorAll('.brewRenderer .page')];
  if (!sheets.length) issues.push('Aucune page V3');
  for (const s of sheets) s.style.contentVisibility = 'visible';
  for (const i of document.images) {
    if (!i.hasAttribute('src')) continue;
    if (!i.complete || !i.naturalWidth) issues.push('Image illisible ' + i.alt)
  }
  await document.fonts.ready;
  for (const a of document.querySelectorAll('a[href^="#"]')) {
    if (!document.getElementById(decodeURIComponent(a.hash.slice(1)))) issues.push('Lien ' + a.hash);
  }
  const ids = [...document.querySelectorAll('[id]')].map(e=>e.id);
  if (new Set(ids).size !== ids.length) issues.push('Identifiants en double');
  if (document.documentElement.scrollWidth > innerWidth + 1) issues.push('Défilement horizontal');
  sheets.forEach((s,i) => {
    const b = s.getBoundingClientRect();
    const outside = r => r.width && (r.left < b.left-1 || r.right > b.right+1 ||
      r.top < b.top-1 || r.bottom > b.bottom+1);
    const walker = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
    const range = document.createRange();
    // Une lettrine flottante peut passer dans la colonne suivante sans déborder.
    for (const p of s.querySelectorAll('h1 + p')) {
      if (getComputedStyle(p, '::first-letter').float === 'none') continue;
      const fragments = [...p.getClientRects()].filter(r => r.width && r.height);
      if (fragments.length > 1) {
        issues.push('Paragraphe à lettrine fragmenté page ' + (i+1) + ' ' + p.textContent.slice(0,40));
      }
    }
    while (walker.nextNode()) {
      if (!walker.currentNode.textContent.trim()) continue;
      range.selectNodeContents(walker.currentNode);
      if ([...range.getClientRects()].some(outside)) {
        issues.push('Texte hors page ' + (i+1) + ' ' + walker.currentNode.textContent.slice(0,40));
        break;
      }
    }
    for (const t of s.querySelectorAll('table')) {
      if ([...t.getClientRects()].some(outside)) issues.push('Tableau hors page ' + (i+1));
    }
  });
  return {pages:sheets.length, images:document.querySelectorAll('img[src]').length, issues};
}"""


def verify(book, captures):
    errors = set()
    with tempfile.TemporaryDirectory() as folder, sync_playwright() as pw:
        isolated = Path(folder) / 'livre.html'
        shutil.copyfile(book, isolated)
        browser = pw.chromium.launch()
        page = browser.new_page()
        page.on('pageerror', lambda error: errors.add(str(error)))
        uri = isolated.as_uri()

        def restrict(route):
            if route.request.url == uri:
                route.continue_()
            else:
                errors.add('Requête externe ' + route.request.url[:120])
                route.abort()

        page.route('**/*', restrict)
        page.goto(uri)
        for mode, width in [('screen', 1200), ('print', 1200), ('screen', 390), ('screen', 320)]:
            page.set_viewport_size({'width': width, 'height': 1150})
            page.emulate_media(media=mode)
            report = page.evaluate(CHECK)
            print(mode, width, report['pages'], 'pages', report['images'], 'images')
            errors.update(f'{mode} {width} {msg}' for msg in report['issues'])
            if captures and mode == 'screen' and width != 320:
                captures.mkdir(parents=True, exist_ok=True)
                for n, sheet in enumerate(page.locator('.brewRenderer .page').all(), 1):
                    sheet.screenshot(path=captures / f'{width}-p{n:03}.jpg')
        browser.close()
    if errors:
        raise SystemExit('\n'.join(sorted(errors)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('book', type=Path)
    parser.add_argument('--captures', type=Path)
    args = parser.parse_args()
    verify(args.book, args.captures)
