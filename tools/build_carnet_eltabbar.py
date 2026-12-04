"""Assemble le carnet personnel avec ses illustrations relues pour le PJ."""
import base64
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parents[1]
source = root / "sources"
chapters = source / "chapters"
book = source / "site/livre"
images = {
    "cover": source / "site/politique/assets/regions/eltabbar.webp",
    "comptoir": chapters / "chapter-03-operation-deadfall/assets/illustrations/03-007.inventory-shipment.png",
    "rue": chapters / "chapter-01-thay/assets/illustrations/01-006.thayan-life.png",
    "salon": chapters / "factions-of-the-realms/assets/illustrations/06-013.noble-residence.png",
    # Jacob Sturm, Convallaria majalis, planche du domaine public (Wikimedia Commons).
    "muguet": book / "illustrations/muguet-sturm.jpg",
}


def embed(match):
    name = match[1]
    filters = ["scale='min(iw,1200)':-1"]
    if name == "comptoir":
        # Seuls les objets sur le comptoir entrent dans le carnet du joueur.
        filters.insert(0, "crop=1130:278:470:505")
    with TemporaryDirectory() as directory:
        output = Path(directory) / "image.webp"
        subprocess.run([
            "ffmpeg", "-v", "error", "-i", str(images[name]), "-vf", ",".join(filters),
            "-map_metadata", "-1", "-frames:v", "1", "-c:v", "libwebp", "-quality", "86",
            str(output),
        ], check=True)
        return "data:image/webp;base64," + base64.b64encode(output.read_bytes()).decode("ascii")


template = (book / "le-bout-de-craie.html").read_text(encoding="utf-8")
(root / "site/le-bout-de-craie.html").write_text(
    re.sub(r"\{\{(\w+)\}\}", embed, template), encoding="utf-8"
)
