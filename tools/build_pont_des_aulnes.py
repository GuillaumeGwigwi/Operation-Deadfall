"""Construit le plan autonome MJ et extrait uniquement la peinture pour les joueurs."""
from pathlib import Path
import base64
import sys

root = Path(__file__).resolve().parents[1]
src = root / 'sources/site/pont-des-aulnes'
site = root / 'site'
image = (src / 'hameau.png').read_bytes()
template = (src / 'plan.html').read_text()
(site / 'pont-des-aulnes-mj.html').write_text(
    template.replace('@@IMAGE@@', base64.b64encode(image).decode('ascii')))
(site / 'pont-des-aulnes.png').write_bytes(image)

# Produire les calques du livre à la taille native, sans la légende latérale.
if __name__ == '__main__' and '--export' in sys.argv:
    import subprocess
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={'width': 1920, 'height': 1300})
        page.goto((site / 'pont-des-aulnes-mj.html').as_uri())
        page.evaluate('document.fonts.ready')
        for mode, name in [('calm', 'mj'), ('attack', 'raid')]:
            page.locator(f'[data-mode={mode}]').click()
            file = 'pont-des-aulnes-' + name
            page.locator('main').screenshot(path=site / (file + ('-mj' if mode == 'attack' else '') + '.png'))
            style = page.add_style_tag(content='main{display:block;width:1536px}aside{display:none}')
            picture = page.locator('.map').screenshot()
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'pipe:0',
                            '-map_metadata', '-1', '-c:v', 'libwebp', '-quality', '94',
                            str(src / (file + '.webp'))], input=picture, check=True)
            style.evaluate('node => node.remove()')
        browser.close()
