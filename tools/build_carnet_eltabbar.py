"""Générer Le bout de craie avec le même moteur officiel que les autres carnets."""
from build_homebrewery import ROOT, build


if __name__ == "__main__":
    build(
        ROOT / "sources/site/livre/le-bout-de-craie/carnet.md",
        "official",
        ROOT / "site/le-bout-de-craie.html",
    )
