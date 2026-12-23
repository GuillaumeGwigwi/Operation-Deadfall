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
PAGES = [(4,0),(15,0),(24,315),(30,0),(39,0),(47,0),(53,400),(59,0),(70,0),
         (85,490),(90,225),(109,0),(129,0),(142,490),(150,0),(160,0),
         (166,0),(181,293),(200,0),(218,335),(232,0),(245,0),
         (260,420),(269,0),(280,300),(293,0),(307,0),(316,0),(319,0),(326,0)]
PORTRAITS = {39:42,109:121,129:136,150:155,160:161,269:270}
SCENES = {24:2,53:54,85:86,90:105,142:143,181:193,218:228,260:261,280:282}
# Choix du bord par illustration, indépendant des déplacements de pages.
EDGES = {24:3, 39:5, 53:7, 85:2, 90:3, 109:4, 129:5, 142:6,
         150:7, 160:8, 181:2, 218:4, 260:7, 269:8, 280:1}
STARTS = dict(zip('RABCDEFGHIJK',[53,71,90,109,130,150,166,182,200,218,232,245]))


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
          {footer(numbers[key], 'Plan du hameau', 'plan-hameau') if key=='R' else footer(numbers[key], 'Plans du ravin')}</section>'''
    return result


def footer(n, title, destination='plan-R'):
    return f'<div class="pageNumber">{n}</div><div class="footnote"><a href="#sommaire">Sommaire</a> · <a href="#{destination}">{title}</a></div>'


def village(number, headings):
    source = SOURCE.parent / 'pont-des-aulnes'
    places = [
        ('Pont et péage', 15), ('Lavoir de Rada', 24), ('Demeure de Yelena Voss', 39),
        ('Grenier commun', 307), ('Enclos des mules', 47), ('Logement des gardes', 311),
        ('Ancien pesage', 311), ('Route des mines', 53),
    ]
    rows = []
    for i, (name, block) in enumerate(places, 1):
        anchor, page = headings[block]
        rows.append(f'<tr><td><a href="#{anchor}">{i}</a></td><td><a href="#{anchor}">{name}</a></td><td>{page}</td></tr>')
    images, controls = [], []
    for label, file in [('MJ', 'pont-des-aulnes-mj.webp'), ('Raid', 'pont-des-aulnes-raid.webp'),
                        ('Joueurs', 'hameau.png')]:
        raw = (source / file).read_bytes()
        player = label == 'Joueurs'
        uri = 'data:image/png;base64,' + base64.b64encode(raw).decode() if player else data(raw)
        download = 'pont-des-aulnes.png' if player else file
        images.append(f'<img src="{uri}" alt="Pont-des-Aulnes · {label}" data-file="{download}" {"" if label=="MJ" else "hidden"}>')
        controls.append(f'<button aria-pressed="{str(label=="MJ").lower()}">{label}</button>')
    return f'''<section class="page atlas" id="plan-hameau">
      <span id="plan-hameau-raid"></span>
      <div class="map" role="button" tabindex="0" aria-label="Agrandir le plan de Pont-des-Aulnes">{''.join(images)}</div>
      <div class="legend"><h5>Marches de Gauros</h5><h2><a href="#{headings[24][0]}">Pont-des-Aulnes</a></h2>
      <div class="versions">{''.join(controls)}</div>
      <p><a href="#{headings[316][0]}"><strong>Habitants (p. {headings[316][1]})</strong></a> · Du pont, comptez une heure à pied jusqu’à la source et deux jusqu’au ravin.</p>
      <p><a href="#{headings[59][0]}"><strong>Raid du 13 Mirtul.</strong></a> Le trait plein indique l’assaut avec Oggdug. Les pointillés montrent la diversion et le vol sans lui.</p>
      <a class="save" download>Télécharger le plan</a></div>
      <table><thead><tr><th>Nº</th><th>Lieu</th><th>Page</th></tr></thead><tbody>{''.join(rows)}</tbody></table>
      {footer(number,'Plans du ravin','plan-R')}</section>'''


def build(target):
    result = json.loads(subprocess.check_output([
        'node',str(ROOT/'tools/homebrewery/render_preludes.mjs'),'--stdout','--engine','official']))
    spec = next(s for s in result['specs'] if s['id']=='cavernes')
    images = BeautifulSoup(spec['html'],'html.parser').select('img')
    blocks = [BeautifulSoup(b,'html.parser').find() for b in documents(spec)[0]['blocks']]
    if len(blocks)!=333 or [i for i,b in enumerate(blocks) if b.img]!=sorted([*PORTRAITS.values(),*SCENES.values()]):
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
    numbers, headings = {}, {}
    for j,(start,height) in enumerate(PAGES):
        end = PAGES[j+1][0] if j+1<len(PAGES) else len(blocks)
        if start == 24:
            numbers['V'] = len(pages)+3
            pages.append('V')
            links.append(f'<a class="level-1" href="#plan-hameau"><span>Plan de Pont-des-Aulnes</span><b>{numbers["V"]}</b></a>')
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
                headings[i] = (b['id'], n)
                title = b.find(string=True,recursive=False).strip()
                links.append(f'<a class="level-{b.name[1]}" href="#{b["id"]}"><span>{title}</span><b>{n}</b></a>')
            if b.name=='h3':
                title,code = re.fullmatch(r'(.+) \(([A-K]\d+)\)',b.text).groups()
                rooms[code[0]].append((code,title,b['id'],n))
                b.clear()
                b.append(BeautifulSoup(f'<a href="#plan-{code[0]}">{code}</a> {title}','html.parser'))
            if b.name == 'table' and i != 8:
                b['class'] = 'wide'
            content.append(str(b))
        body = ''.join(content)
        if start in (59, 307):
            bottom = footer(n, 'Plan du raid', 'plan-hameau-raid')
        elif start in (4, 15, 24, 30, 39, 47, 280, 293, 316, 319, 326):
            bottom = footer(n, 'Plan du hameau', 'plan-hameau')
        else:
            bottom = footer(n, 'Plans')
        pages.append(f'<section class="page story" id="p{n}" data-start="{start}">{body}{bottom}</section>')
    maps = atlas(rooms, numbers, introductions)
    maps['V'] = village(numbers['V'], headings)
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
