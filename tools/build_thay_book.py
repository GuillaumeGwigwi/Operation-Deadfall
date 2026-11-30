"""Assemble le livre à partir des éditions publiques déjà relues des deux sites."""
import base64
from functools import lru_cache
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
POL = ROOT / 'sources/site/politique'
BOOK = ROOT / 'sources/site/livre'


@lru_cache()
def image(path):
    # Conserver tous les détails des plans, limiter le poids des portraits.
    width = 400 if path.parent == POL / 'assets' and path.stem != 'pratique' else 1200
    if path.suffix == '.jpg':
        width = 4096
    if path.suffix == '.webp':
        data = path.read_bytes()
    else:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / 'illustration.webp'
            subprocess.run([
                'ffmpeg', '-v', 'error', '-i', str(path), '-vf',
                f"scale='min(iw,{width})':-1", '-map_metadata', '-1', '-frames:v', '1',
                '-c:v', 'libwebp', '-quality', '87', str(output)], check=True)
            data = output.read_bytes()
    return 'data:image/webp;base64,' + base64.b64encode(data).decode()


def build():
    template = (BOOK / 'edition-1483.html').read_text()
    dates = re.findall(r'(?<!\d)(\d{4})\s+CV\b', template)
    if any(int(year) > 1483 for year in dates):
        raise ValueError('Date postérieure au 12 Mirtul 1483 CV')
    official = (POL / 'homebrewery-officiel/homebrewery-v3-phb.offline.css').read_text()
    families = ('MrEavesRemake', 'BookInsanityRemake', 'ScalySansRemake')
    fonts = ''.join(rule for rule in re.findall(r'@font-face\s*\{[^}]+\}', official)
                    if any(f"'{font}'" in rule for font in families))

    def embed(match):
        name = match[1]
        if name == 'atlas/assets/thay-joueurs.jpg':
            # Fond annoté validé pour les joueurs, déjà nettoyé par l’atlas.
            data = (ROOT / 'sources/site' / name).read_bytes()
            return 'data:image/jpeg;base64,' + base64.b64encode(data).decode()
        return image(ROOT / 'sources/site' / name)

    html = re.sub(r'\{\{image:([^}]+)\}\}', embed, template)
    html = html.replace('{{styles}}', fonts + (BOOK / 'livre.css').read_text())
    html = html.replace('{{script}}', (BOOK / 'cartes.js').read_text())
    output = ROOT / 'site/livre-du-thay.html'
    output.write_text(html)
    print(f'{output.name} — {output.stat().st_size:,} octets')


if __name__ == '__main__':
    build()
