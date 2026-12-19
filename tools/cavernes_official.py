"""Composition du livre MJ depuis les blocs Homebrewery V3."""
import base64
import json
import re
import subprocess
from tempfile import TemporaryDirectory
from functools import lru_cache
from html import escape
from pathlib import Path

from bs4 import BeautifulSoup
from build_preludes import CSS, ROOT, documents

SOURCE = ROOT / 'sources/site/livre'
ART = ROOT / 'sources/propositions/preludes-thay/illustrations/originaux'
NAMES = dict(zip('RABCDEFGHIJK', [
    'Le ravin', 'Les kobolds', 'Le poste inondé', 'Le laboratoire de la nothic',
    'Les gobelins', 'Oggdug et Dent-de-Braise', 'Les hobgobelins',
    'Les galeries de l’ours-hibou', 'Les gobelours', 'Le labyrinthe',
    'Les gnolls', 'Le sanctuaire du culte']))
# Début de page dans le flux Markdown, hauteur de la peinture en tête.
PAGES = [(4,0),(15,0),(24,315),(30,0),(39,0),(46,0),(53,400),(59,0),(70,0),
         (85,490),(90,225),(109,0),(129,0),(142,490),(150,0),(160,0),
         (164,0),(179,293),(198,0),(216,335),(230,0),(243,0),
         (258,420),(267,0),(278,300),(291,0),(305,0)]
PORTRAITS = {39:42,109:121,129:136,150:155,160:161,267:268}
SCENES = {24:2,53:54,85:86,90:105,142:143,179:191,216:226,258:259,278:280}
# Choix du bord par illustration, indépendant des déplacements de pages.
EDGES = {24:3, 39:5, 53:7, 85:2, 90:3, 109:4, 129:5, 142:6,
         150:7, 160:8, 179:2, 216:4, 258:7, 267:8, 278:1}
STARTS = dict(zip('RABCDEFGHIJK',[53,71,90,109,130,150,164,180,198,216,230,243]))


def data(content):
    return 'data:image/webp;base64,' + base64.b64encode(content).decode()


@lru_cache(maxsize=16)
def painting(name):
    with TemporaryDirectory() as directory:
        path = Path(directory) / 'art.webp'
        subprocess.run([
            'ffmpeg', '-loglevel', 'error', '-i', str(ART / (name+'.png')),
            '-map_metadata', '-1', '-c:v', 'libwebp', '-quality', '90', str(path)
        ], check=True)
        return data(path.read_bytes())


def atlas(rooms, numbers, introductions):
    result = {}
    for index,(key,name) in enumerate(NAMES.items(),1):
        files = sorted((SOURCE/'plans').glob(f'*-map-1.{index:02}*.webp'))
        labels = ['MJ','Joueurs'] if key=='R' else ['MJ','Sans pions','Joueurs']
        images, controls = [], []
        for i,(path,label) in enumerate(zip(files,labels,strict=True)):
            images.append(f'<img src="{data(path.read_bytes())}" alt="{name} · {label}" '
                          f'data-file="plan-{key}-{label.lower().replace(" ", "-")}.webp" {"" if not i else "hidden"}>')
            controls.append(f'<button aria-pressed="{str(not i).lower()}">{label}</button>')
        entries = [(k,n,'plan-'+k,numbers[k]) for k,n in NAMES.items() if k!='R'] if key=='R' else rooms[key]
        rows = ''.join(f'<tr><td><a href="#{anchor}">{code}</a></td><td><a href="#{anchor}">{title}</a></td><td>{num}</td></tr>'
                       for code,title,anchor,num in entries)
        caption = 'Vue d’ensemble' if key=='R' else f'Repaire {key}'
        result[key] = f'''<section class="page atlas {"vertical" if key=="E" else ""}" id="plan-{key}">
          <div class="map" role="button" tabindex="0" aria-label="Agrandir le plan">{''.join(images)}</div>
          <div class="legend"><h5>{caption} · Plan {index}</h5><h2><a href="#book-start-{key}">{name}</a></h2>
          <div class="versions">{''.join(controls)}</div>
          <p>Cartographie de Marc Moureau</p><a class="save" download>Télécharger le plan</a></div>
          <table><thead><tr><th>Zone</th><th>{"Repaire" if key=="R" else "Salle"}</th><th>Page</th></tr></thead><tbody>{rows}</tbody></table>
{introductions.get(key, '')}
          {footer(numbers[key], 'Plans du ravin')}</section>'''
    return result


def footer(n, title):
    return f'<div class="pageNumber">{n}</div><div class="footnote"><a href="#sommaire">Sommaire</a> · <a href="#plan-R">{title}</a></div>'


def build(target):
    result = json.loads(subprocess.check_output([
        'node',str(ROOT/'tools/homebrewery/render_preludes.mjs'),'--stdout','--engine','official']))
    spec = next(s for s in result['specs'] if s['id']=='cavernes')
    images = BeautifulSoup(spec['html'],'html.parser').select('img')
    blocks = [BeautifulSoup(b,'html.parser').find() for b in documents(spec)[0]['blocks']]
    if len(blocks)!=314 or [i for i,b in enumerate(blocks) if b.img]!=sorted([*PORTRAITS.values(),*SCENES.values()]):
        raise ValueError('Revoir les sauts de page du manuscrit')
    art = dict(zip(sorted([*PORTRAITS.values(),*SCENES.values()]),images,strict=True))
    def picture(i):
        im = art[i]
        return f'<img alt="{escape(im["alt"])}" src="{painting(Path(im["src"]).stem)}">'
    rooms = {k:[] for k in NAMES}
    links, pages = [], []
    for key,i in STARTS.items():
        blocks[i].insert(0,BeautifulSoup(f'<a class="key" id="book-start-{key}" href="#plan-{key}">Plan {key if key!="R" else "du ravin"}</a>','html.parser'))
    # Ouvrir les deux repaires les plus denses avec leur contexte sur le plan.
    introductions = {key: str(blocks[STARTS[key]+1]) for key in ('C','G')}
    moved = {STARTS[key]+1 for key in introductions}
    numbers = {}
    for j,(start,height) in enumerate(PAGES):
        end = PAGES[j+1][0] if j+1<len(PAGES) else len(blocks)
        for key,opening in STARTS.items():
            if start <= opening < end:
                numbers[key] = len(pages)+3
                pages.append(key)
        n = len(pages)+3
        content = []
        if start in SCENES:
            content.append(f'<div class="wide scene imageMaskEdge{EDGES[start]}" style="--art:{height}px">{picture(SCENES[start])}</div>')
        if start in PORTRAITS:
            content.append(f'<div class="portrait imageMaskEdge{EDGES[start]}">{picture(PORTRAITS[start])}</div>')
        for i in range(start,end):
            b = blocks[i]
            if b.img or i in moved:
                continue
            if b.name in ('h1','h2'):
                title = b.find(string=True,recursive=False).strip()
                links.append(f'<a class="level-{b.name[1]}" href="#{b["id"]}"><span>{title}</span><b>{n}</b></a>')
            if b.name=='h3':
                title,code = re.fullmatch(r'(.+) \(([A-K]\d+)\)',b.text).groups()
                rooms[code[0]].append((code,title,b['id'],n))
                b.clear()
                b.append(BeautifulSoup(f'<a href="#plan-{code[0]}">{code}</a> {title}','html.parser'))
            if i==22:
                b['class']='wide'
            content.append(str(b))
        if start == 46:
            content.append("""<div class="wide briefing"><h5>Les pistes de Yelena · Repères du MJ</h5>
              <table><thead><tr><th>Objectif</th><th>Où chercher</th><th>Indice décisif</th></tr></thead>
              <tbody><tr><td>Retrouver Vinx</td><td><a href="#plan-D">D2 · Gobelins</a></td><td>L’éclaireuse est prisonnière dans l’impasse.</td></tr>
              <tr><td>Prévenir le raid</td><td><a href="#plan-H">H2 · Gobelours</a></td><td>Le plan du hameau révèle les préparatifs.</td></tr>
              <tr><td>Identifier le culte</td><td><a href="#plan-E">E2 · Oggdug</a></td><td>L’ogre connaît l’entrée du sanctuaire.</td></tr>
              <tr><td>Trouver la cloche</td><td><a href="#plan-K">K5 · Sanctuaire</a></td><td>Narthus officie devant les ossements.</td></tr>
              </tbody></table></div>""")
        if start == 230:
            content.append("""<div class="wide"><h5>Les épreuves du sanctuaire oublié</h5>
                <table><thead><tr><th>Zone</th><th>Action</th><th>Test</th><th>DD</th></tr></thead>
                <tbody><tr><td>J1</td><td>Repérer l’alarme</td><td>Sagesse (Perception)</td><td>13</td></tr>
                <tr><td>J1</td><td>Démonter l’alarme</td><td>Dextérité (Escamotage)</td><td>13</td></tr>
                <tr><td>J1</td><td>Se glisser entre les portes</td><td>Dextérité (Acrobaties)</td><td>13</td></tr>
                <tr><td>J3</td><td>Faire parler le dernier gnoll</td><td>Charisme (Intimidation)</td><td>13</td></tr>
                <tr><td>J4</td><td>Reconnaître l’illusion sans la toucher</td><td>Intelligence (Investigation)</td><td>15</td></tr>
                </tbody></table></div>""")
        body = ''.join(content).replace('Les plans et illustrations liés dans l’HTML sont encore absents localement.',
            'Les plans originaux de Marc Moureau ouvrent chaque repaire. Leurs indications de niveau sont celles de l’aventure d’origine.')
        pages.append(f'<section class="page story" id="p{n}" data-start="{start}">{body}{footer(n,"Plans")}</section>')
    maps = atlas(rooms, numbers, introductions)
    pages = [maps.get(item, item) if len(item)==1 else item for item in pages]
    first = numbers['R']
    links.append(f'<a class="level-1" href="#plan-R"><span>Index des plans</span><b>{first}</b></a>')
    cover = f'''<section class="page frontCover" id="p1"><img alt="Une aventurière lève son bouclier face à un ours-hibou à l’entrée des cavernes" src="{painting('couverture-ours-hibou')}">
    <a href="#sommaire"><h5>Gauros · 1483 CV</h5><h1>Les Cavernes<br>du Chaos</h1>
    <p>{blocks[1].text}</p></a></section>'''
    toc = f'<nav class="page" id="sommaire"><h1 class="wide">Sommaire</h1>{"".join(links)}<div class="wide">{blocks[3]}</div></nav>'
    target.write_text(f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="generator" content="{escape(result['renderer'])}">
    <title>{spec['title']} — MJ</title><style>{CSS.read_text().rstrip()}
{(SOURCE/'cavernes.css').read_text()}
    {(SOURCE/'cavernes-2024.css').read_text()}</style></head>
    <body><main class="brewRenderer"><div class="pages">{cover}{toc}{''.join(pages)}</div></main>
    <dialog><button aria-label="Fermer">×</button><img alt=""></dialog>
    <script>{(SOURCE/'plans.js').read_text()}</script></body></html>''')
    print(target,result['renderer'],len(pages)+2,'pages')
