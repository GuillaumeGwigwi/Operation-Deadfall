<style>
/* Masques aquarelle Homebrewery V3, orientés vers le texte. */
.pages .page:not(:has(.frontCover)) {
  background-color:#f7f5f0; background-blend-mode:luminosity;
  --HB_Color_HeaderText:#692338;
}
.pages .page:not(:has(.frontCover))::before {
  content:""; position:absolute; inset:0; z-index:-1;
  background:rgb(255 255 255 / 48%); pointer-events:none;
}
.pages .page .wide[class*="imageMaskEdge"] {
  position:relative; inset:auto; z-index:auto; background:none;
  width:calc(100% + 116px); margin:-1.4cm -58px 10px;
  height:var(--art); mask-image:var(--wc); mask-size:100% 340%;
  mask-position:50% 64%; mask-repeat:no-repeat; transform:scaleY(-1);
}
.pages .page [class*="imageMaskEdge"] img {
  display:block; width:100%; height:100%; object-fit:cover;
  object-position:50% var(--focus,50%); transform:scaleY(-1);
}
.pages #p2 .wide[class*="imageMaskEdge"] img { transform:translateY(-8%) scale(1.16,-1.16); object-position:50% 0% }
.pages #p3 .wide[class*="imageMaskEdge"] { mask-position:50% 67% }
.pages .page .footnote { color:#745037 }
.pages .page h5 { letter-spacing:.075em; color:#584334 }
.pages .page h1 + p { break-inside:avoid-column }
/* Le guillemet ouvre chaque prise de parole dans le retrait. */
.pages .page p {
  text-align:justify; text-align-last:start; hyphens:auto;
  hyphenate-limit-chars:7 3 3; orphans:2; widows:2;
}
.pages .page p.replique {
  text-indent:-.82em; padding-left:1.05em; margin:.38em 0;
  color:#4c2130; text-wrap:wrap; break-inside:avoid-column;
}
.pages .page p.replique + p { text-indent:0 }
.pages .page p.replique + p.replique { text-indent:-.82em }
@media print, screen and (min-width:836px) {
  .pages .page:has([class*="imageMaskEdge"]) { padding-inline:58px; column-gap:30px }

  .pages .page:has(.bas) .bas[class*="imageMaskEdge"] {
    position:absolute; inset:auto 0 0; width:100%; margin:0; transform:none;
  }
  .pages .page .bas[class*="imageMaskEdge"] img { transform:none }
  .pages .page .bas[class*="imageMaskEdge"] { mask-position:50% 66% }
  .pages .page:has(.bas)::after { display:none }
  .pages .page:has(.bas) :is(.footnote,.pageNumber) { top:18px; bottom:auto }
  .pages .page:has(.bas) .pageNumber { top:20px }
  .pages .page:has(h5) { font-size:14.8px }
  .pages .page:has(h5) p { line-height:1.23; text-wrap:pretty }
  .pages .page:has(h5) h1 { font-size:39px; margin-bottom:15px }
}
@media screen and (max-width:835px) {
  .pages .page .wide[class*="imageMaskEdge"] {
    width:100vw; height:53vw; margin:-2rem calc(-1 * clamp(1.25rem,6vw,3rem)) 10px;
  }
  .pages .page:has(h5) h1 { margin-top:.15em }
  .pages .page p { line-height:1.48 }
  .pages .page p.replique { margin-block:.6em }
  .pages .page .footnote { width:auto; left:50px; right:50px; text-align:center }
  .pages .page .pageNumber { bottom:30px }
}
</style>

{{frontCover}}

<img src="0.webp" alt="À dix-neuf ans, un voyageur aperçoit une petite porte bleue dans la pierre." style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-1">

<h1 style="font-size:min(10vw,2.2cm);line-height:1;margin:0;-webkit-text-stroke:min(.7vw,5px) #11262a">La petite porte</h1>

<div style="height:min(84vw,680px)"></div>

<div class="pageNumber" style="display:none"></div>

\page

<div class="wide imageMaskEdge3" style="--art:535px;--focus:0%"><img src="ville.webp" alt="La forteresse Eltab au-dessus des toits de la capitale."></div>

<h1>Sommaire</h1>

{{wide
<div id="sommaire" style="font-size:1.4em"><a href="#p3"><span>À l’Oie couronnée</span><span>3</span></a>
<a href="#p4"><span>La leçon de maintien</span><span>4</span></a>
<a href="#p5"><span>La maison de Senn</span><span>5</span></a>
<a href="#p6"><span>Les prunes jaunes</span><span>6</span></a>
<a href="#p7"><span>Les frais de port</span><span>7</span></a>
<a href="#p8"><span>La petite porte</span><span>8</span></a>
<a href="#p9"><span>Lexique des noms et des lieux</span><span>9</span></a></div>
}}

\page
<div class="wide imageMaskEdge5" style="--art:330px;--focus:50%"><img src="1.webp" alt="Olek accueille son prince au guichet de la cuisine, sous les yeux de Mara."></div>

{{wide
##### Eltabbar · Six ans
}}

# À l’Oie couronnée

Les soirs où le maître de maison reçoit à dîner trente ou quarante personnes, tu manges tout seul dans le petit office, assis sur un sac de riz. À travers la cloison, tu entends ta mère réclamer les plats et ton père compter les assiettes à mesure qu’on les lui rapporte. Il en manque presque toujours une.

À six ans, tu sais déjà où elle est.

Tu te lèves sur ton sac et tu frappes deux petits coups, puis un grand, au volet de bois qui sépare l’office de la cuisine.

<p class="replique">« Complet ! » crie ton père.</p>

Tu redescends. Il faut lui laisser le temps de faire quelque chose à sa figure. La dernière fois, il avait deux défenses de sanglier en panais. Ce soir, quand le volet s’ouvre, il porte les moustaches rousses de ton soldat de bois.

<p class="replique">« Ah ! C’est vous, mon prince. Je crois qu’on peut encore vous trouver une table. Vous avez fait bon voyage ? »</p>

Tu viens de très loin. On t’a dévalisé dans les montagnes. Les brigands t’ont tout pris, jusqu’à ton cheval, et tu as dû faire le reste du chemin sur le dos de ton écuyer.

<p class="replique">« Le pauvre homme ! dit ta mère en passant la tête sous le bras de ton père. J’espère que tu lui as donné à boire. »</p>

Tu avais oublié qu’il fallait s’occuper de l’écuyer. Ta mère te passe deux gobelets.

Ce soir, à l’Oie couronnée, on sert du canard aux figues. Tu as droit à la cuisse, avec toute la peau croustillante que tu aimes, et, pour l’écuyer, à une seconde part de gâteau.

Tes parents, **Mara et Olek**, sont les intendants d’un des dignitaires d’Eltabbar. Depuis que tu es tout petit, vous habitez chez lui, dans trois pièces au-dessus des cuisines. Les convives de la grande salle viennent pour le voir. Il arrive que le dîner dure jusqu’au matin.

Tu t’endors avant le dessert des grandes personnes. Quand ton père te soulève, tu lui passes les bras autour du cou. Tu sens sous ta joue un peu de la colle qui lui a servi à fixer les moustaches.

<p class="replique">« Papa, j’ai oublié de te payer. »</p>

Il te dit tout bas que ta mère a déjà pris ce qu’il fallait dans les fontes du cheval.

<p class="replique">« On me l’a volé. »</p>

Ton père s’arrête au milieu de l’escalier.

<p class="replique">« C’est vrai. Eh bien, on est refaits, ta mère et moi. »</p>

Il rit si fort que ta tête est secouée sur son épaule. Tu ouvres un œil. Dans l’escalier, derrière vous, ta mère monte avec les deux parts de gâteau.

<div><a class="footnote" href="#p2">La petite porte • Sommaire</a></div>

\page
<div class="wide bas imageMaskEdge7" style="--art:380px;--focus:50%"><img src="2.webp" alt="La fée salue à sa manière le maître de maison."></div>

{{wide
##### Eltabbar · Neuf ans
}}

# La leçon de maintien

Le jour où tu entres à l’école de maître **Iven**, ta mère te fait répéter ce que tu diras le soir au maître de maison. Il paie tes études. Tu dois le remercier, lui montrer ton premier exercice et surtout t’arranger pour rester à sa droite. De l’œil gauche, il ne voit plus rien.

<p class="replique">« Et si tu as quelque chose à lui dire, regarde-le en face. Tu as une vilaine habitude de parler aux boutons des gens. »</p>

En rentrant de l’école, tu le trouves dans la cour, auprès du marbrier qui répare la margelle du puits. Il s’est accroupi pour suivre le travail du ciseau. Tu as à peine commencé tes remerciements qu’il s’assied sur ses talons et te demande de lui faire voir ta feuille.

Tu as copié quatre fois ton nom. Il prend le temps de lire les quatre.

<p class="replique">« Tu as bien fait de renoncer à la fioriture. J’en ai mis une à la fin du mien à ton âge. À présent il m’arrive de signer deux cents fois dans la journée. »</p>

En se penchant, il a laissé glisser hors de sa chemise le médaillon d’or qu’il porte toujours au cou. C’est la première fois que tu le vois d’aussi près. Tu distinguais de loin, au milieu des filigranes, une petite pierre verte qui changeait de place.

\column

Elle a des genoux.

Une fée minuscule est assise au fond du médaillon, les pieds passés entre les barreaux. Le vert vient de ses ailes repliées sur ses épaules. Elle a pris une de ses chevilles à deux mains et s’examine la plante du pied.

<p class="replique">« Qu’est-ce qu’elle a ? » demandes-tu.</p>

Le marbrier suspend son travail. Le maître de maison lève la petite cage à hauteur de son bon œil.

La fée lui fait un doigt d’honneur.

Tu te mords la joue si fort que tu as le goût du sang dans la bouche.

<p class="replique">« Elle va beaucoup mieux, à ce que je vois. »</p>

Il remet le médaillon dans sa chemise et te rend ton exercice.

À souper, ta mère veut savoir si tu as bien pensé à le regarder en face. Tu lui racontes tout. Ton père demande de quel doigt elle s’est servie et tu le lui montres. Il veut savoir si, pour un si petit doigt, on arrive tout de même à bien comprendre.

Tu lui assures que oui.

Le lendemain, une fois seul avec toi, il te fait promettre de ne jamais raconter au marbrier que ta mère a ri aussi.

<div><a class="footnote" href="#p2">La petite porte • Sommaire</a></div>

\page
<div class="wide imageMaskEdge4" style="--art:350px;--focus:50%"><img src="3.webp" alt="Les fouilles en miniature dans la maison de Senn."></div>

{{wide
##### Eltabbar · Treize ans
}}

# La maison de Senn

Tu reconnais la main du maître de maison au bas d’une gravure dans le livre de maître Iven. La fioriture de sa signature traverse le pied d’un des porteurs du cortège funèbre.

<p class="replique">« Il vous a prêté ses dessins ? »</p>

Maître Iven retourne le livre pour te faire lire le nom de l’auteur.

Dans sa jeunesse, l’homme qui paie tes études était un archéologue assez célèbre pour que, le jour où il avait présenté à Eltabbar le mobilier de la tombe de Senn, ton professeur ait vendu sa place dans la file d’attente pour le prix d’une semaine de leçons.

<p class="replique">« J’y suis retourné le lendemain. Il pleuvait. J’ai pu tout voir. »</p>

Toi, tu passes devant la maison de Senn chaque fois que tu vas chercher un livre dans le cabinet du maître. C’est une maison de terre cuite, longue comme ton avant-bras. Au milieu de la cour, une servante à tête d’oiseau tire de l’eau du puits. Sur le toit, un homme dort à l’ombre d’une toile rayée.

Le livre dit que Senn a fait reproduire sa demeure pour y vivre après sa mort. Le soir, tu demandes au maître comment Senn faisait pour rentrer chez lui.

<p class="replique">« Par la porte, je suppose. »</p>

Tu lui apportes la maison. Les quatre murs sont aveugles. Il la tourne deux fois sur ses genoux.

<p class="replique">« Passe-moi donc mes lunettes. »</p>

Vous finissez par trouver, sous la poussière, deux rainures de part et d’autre du puits. Tu tires sur la tête de la servante. Toute une partie de la cour vient avec elle. Au-dessous, un escalier peint descend jusqu’à une petite porte bleue.

Ton premier soin est de regarder au fond du trou s’il y a quelque chose à prendre.

Il y a une échelle en cuivre vert-de-gris, couchée sur les marches. Tu la sors avec les pinces à moucher les chandelles. Elle tient tout juste debout contre le mur de la cour. Le dormeur a désormais de quoi descendre de son toit.

<p class="replique">« Voilà qui va faire plaisir à mon fils, dit le maître. Quand il était petit, il se mettait dans des états épouvantables à cause de ce bonhomme là-haut. »</p>

Il te demande de dessiner l’escalier pour la prochaine édition de son livre. Tu t’y reprends à onze fois avant d’obtenir une perspective qui te satisfasse.

Ton père récupère les dix autres feuilles. Pendant des mois, au dos des menus qu’il envoie à la cuisine, on peut voir un petit escalier qui descend de travers.

<div><a class="footnote" href="#p2">La petite porte • Sommaire</a></div>

\page
<div class="wide imageMaskEdge3" style="--art:330px;--focus:50%"><img src="4.webp" alt="À travers la cloison, tu entends tes parents rire."></div>

{{wide
##### Eltabbar · Seize ans
}}

# Les prunes jaunes

Il est tard quand tu rentres. Tu as passé la soirée chez maître Iven à préparer ton examen et, sur le chemin du retour, tu as mangé les six prunes jaunes que ta mère avait glissées dans ta sacoche. Tu as encore les noyaux dans la main quand tu entends ton père dire de l’autre côté du volet de l’office qu’il aimerait bien être là le jour où le vieux perdra son autre œil.

<p class="replique">« Pour une fois, dit-il, je voudrais être le premier qu’il appelle. »</p>

Tu as la main levée pour frapper. Une des prunes avait un noyau fendu dont la pointe te pique la paume.

<p class="replique">« Tu irais, toi ? demande ta mère. »</p>

<p class="replique">« Bien sûr que j’irais. Je lui dirais qu’il a encore une bonne heure à dormir. Qu’il fait nuit noire. »</p>

Ta mère part de ce petit rire aigu qui lui coupe le souffle. Tu sais à quel moment, pour l’aider à reprendre sa respiration, ton père va lui donner deux tapes dans le dos. Tu les entends.

<p class="replique">« Tu te souviens, au printemps, quand il a cru que ça y était ? »</p>

Tu t’en souviens aussi. Un matin, à son réveil, le maître voyait une tache brune partout où il posait les yeux. Le temps que le guérisseur arrive, la tache avait disparu. Pendant les trois semaines qui avaient suivi, il s’était fait lire son courrier par ta mère.

<p class="replique">« Il me tenait le poignet, dit-elle. J’avais beau lui répéter que j’étais là, il ne voulait pas me lâcher. J’en avais la marque. »</p>

Ton père lui demande de refaire la voix.

Elle la refait. Tu reconnais jusqu’à la façon qu’il a, quand il est ému, de prononcer le nom de ta mère en deux fois.

<p class="replique">« Ma… Mara, vous êtes encore là ? »</p>

Ton père lui fait recommencer.

<p class="replique">« Tu sais ce qui me console, Olek ? Le jour où il faudra lui donner la becquée, son fils sera à l’autre bout du monde. Il n’aura que nous. »</p>

<p class="replique">« Pourvu qu’il vive vieux, alors. »</p>

Tu ressors dans la cour. Tu jettes les noyaux un à un sur le toit de la remise et tu rentres par le grand escalier.

Au matin, ta mère est assise au pied de ton lit avec une tasse de lait chaud. Ton père est allé dès l’aube faire la queue devant l’école pour te retenir une place à l’ombre. L’an dernier, un garçon s’est trouvé mal en attendant son tour de passer l’oral.

<p class="replique">« Tu as la figure toute chiffonnée, mon amour. Tu as peur ? »</p>

Tu fais oui de la tête. Elle pose la tasse par terre et se glisse à côté de toi sous la couverture, tout habillée. Vous restez là jusqu’à ce que ton père revienne te chercher.

<div><a class="footnote" href="#p2">La petite porte • Sommaire</a></div>

\page
<div class="wide bas imageMaskEdge7" style="--art:380px;--focus:50%"><img src="5.webp" alt="Le singe en ivoire au fond du hanap."></div>

{{wide
##### Eltabbar · Dix-sept ans
}}

# Les frais de port

La première lettre que tu reçois de la Porte de Baldur contient une offre d’emploi et un dessin assez grossier de deux fesses.

Les fesses appartiennent à un petit singe en ivoire que **Silas**, le fils du maître de maison, vient d’acheter à un marin. Sous le derrière du singe, le sculpteur a gravé quelques signes. Silas les a recopiés de son mieux. Si tu peux les déchiffrer avant le départ de son père, il te paiera deux pièces d’argent.

Le maître possède une seconde maison à la Porte de Baldur. De temps en temps, il s’y rend pour s’assurer que sa boutique d’antiquités, dont il a confié la tenue à Silas, fait toujours de bonnes affaires. À chacun de ses retours, ton père et lui passent des soirées entières à en éplucher les comptes.

Tu demandes à Olek ce que valent deux pièces d’argent pour ce genre de travail.

<p class="replique">« Pour le premier singe, c’est bien. Après, il faudra voir combien il le vend. »</p>

L’inscription te prend huit jours. Le sixième, tu t’aperçois que Silas a dessiné le singe les pieds en l’air et recopié les signes dans le même sens. Une fois la feuille retournée, tu reconnais une formule qu’on gravait au fond des coupes à boire pour que les convives la découvrent en les vidant.

\column

*Encore une, et je chante.*

Tu envoies ta traduction à Silas. Au retour de son père, tu reçois tes deux pièces et un mot de remerciement. Le singe s’est vendu douze pièces d’or à un armateur qui l’a fait monter au fond d’un hanap.

Pour le second travail, tu demandes un dixième du prix de vente.

Silas te répond qu’à ce tarif il attend de toi une copie de l’inscription à l’encre rouge, sa traduction sur beau papier et, pour les objets qui proviennent d’une sépulture, le nom du défunt.

*Les gens aiment pouvoir dire à leurs invités à qui appartenait le plat dans lequel on leur sert le poisson.*

Au bas de la lettre, il a ajouté une ligne qui te fait sourire.

*Dis-moi, le petit bonhomme sur le toit, tu l’as laissé dormir ou tu l’as descendu ?*

Tu prends une feuille de beau papier. À l’encre rouge, tu dessines le dormeur assis sur la margelle du puits, les pieds dans l’eau.

Cette fois, tu paies toi-même le port de la lettre.

<div><a class="footnote" href="#p2">La petite porte • Sommaire</a></div>

\page
<div class="wide imageMaskEdge5" style="--art:365px;--focus:50%"><img src="6.webp" alt="Une voix te parvient de la petite porte bleue."></div>

{{wide
##### Eltabbar · Dix-neuf ans
}}

# La petite porte

Depuis trois jours, le maître te dicte ses souvenirs de fouilles. Il aimerait que tu en tires un livre. Il a exigé que tu lui lises à haute voix, chaque matin, ce que vous avez fait la veille et il a déjà découvert à cette occasion que deux de ses meilleurs souvenirs étaient arrivés à d’autres.

Cet après-midi, il s’est endormi au milieu d’une phrase. Sa main gauche pend au bord du fauteuil. Dans la droite, posée à plat sur sa poitrine, il tient la chaîne de son médaillon.

Tu attends un peu avant de reposer ta plume. Il lui arrive de fermer l’œil assez longtemps pour retrouver un nom.

Sur la page de ton cahier, dans l’ombre que projette le bouquet de muguet sec posé près de la lampe, une petite cloche se balance.

Tu lèves la tête. Il ne reste au bouquet que des tiges nues. Les dernières fleurs sont tombées ce matin quand tu as déplacé le vase. Tu en as encore une, toute fripée, collée à ta manche.

Une deuxième clochette paraît sur la page, puis une troisième. Au fond de sa cage, la fée a passé un bras entre les barreaux. À chaque mouvement de son index une fleur vient se suspendre à la tige.

\column

Tu approches la pointe de ta plume. Du bout de l’ongle, elle te fait signe de continuer.

À toi de jouer, donc. Tu dessines une abeille.

La première clochette se referme dessus.

Quand tu soulèves la lampe, l’ombre du bouquet court sur le cahier. Il reste sur le papier six petites pattes à l’endroit où tu as dessiné ton abeille. Tu reposes la lampe. La fée a les deux mains sur la bouche.

Il te faut un moment pour trouver quoi dessiner ensuite.

Tu traces au pied du bouquet les marches de l’escalier de Senn et, tout en bas, la petite porte. Tu ajoutes une poignée, deux gonds et, parce que tu te souviens de la couleur, tu débouches ton encrier de bleu.

Deux petits coups, puis un grand, résonnent dans le bois de ton pupitre.

Tu te retournes vers le fauteuil. Le maître dort toujours. La fée a le poing levé contre un barreau. Elle attend.

Tu connais la réplique. Tu la souffles tout bas.

<p class="replique">« Complet ! »</p>

De l’autre côté de la petite porte, tout contre ta main qui tient encore la plume, une voix de femme te répond.

<p class="replique">« Même pour moi ? J’ai fait un si long voyage. »</p>

<div><a class="footnote" href="#p2">La petite porte • Sommaire</a></div>

\page
# Lexique des noms et des lieux

{{wide
### Au fil des années

| Âge | Souvenir | Page |
|:---|:---|:---:|
| 6 ans | Le prince et son écuyer à l’Oie couronnée | [3](#p3) |
| 9 ans | Le salut de la fée | [4](#p4) |
| 13 ans | L’échelle du dormeur | [5](#p5) |
| 16 ans | Le rire de tes parents derrière le volet | [6](#p6) |
| 17 ans | Tes deux premières pièces d’argent | [7](#p7) |
| 19 ans | Les trois clochettes d’ombre | [8](#p8) |
}}

### Ta famille

#### Mara

Ta mère. Elle dirige les cuisines. Quand la vue du maître de maison le fatigue, elle lui lit son courrier. Elle sait imiter sa voix à la perfection.

#### Olek

Ton père. Il tient les comptes de la maison et vérifie ceux de la boutique avec le maître. C’est à lui que tu demandes conseil pour négocier le prix de tes traductions.

### Tes études

#### Maître Iven

Ton professeur à Eltabbar. Dans l’un de ses livres, tu as reconnu la signature de l’homme qui paie tes études.

#### Le maître de maison

Le dignitaire qui emploie tes parents et vous loge tous les trois. Autrefois célèbre pour ses fouilles, il te dicte aujourd’hui ses souvenirs. Il a perdu l’usage de l’œil gauche.

#### Silas

Le fils du maître. Il tient la boutique d’antiquités de son père à la Porte de Baldur. Pour chaque objet dont tu déchiffres l’inscription, tu lui as demandé le dixième du prix de vente.

\column

### Lieux

#### Eltabbar

Capitale de Thay. Tu habites avec tes parents au-dessus des cuisines, dans la maison où tu as grandi.

#### L’Oie couronnée

L’auberge que tes parents ouvraient pour toi, les soirs de réception, derrière le volet de l’office. Pour qu’on te serve, il fallait frapper deux petits coups, puis un grand.

#### La Porte de Baldur

La ville où le maître possède une seconde maison. Il s’y rend de temps en temps pour voir comment marchent les affaires de Silas.

### Dans le cabinet du maître

#### La maquette de Senn

Une demeure de terre cuite trouvée dans une tombe. Tu as découvert sous le puits un escalier qui mène à une petite porte bleue. Le dessin de cet escalier est ta première illustration publiée.

#### La fée

Elle vit derrière les barreaux du médaillon que le maître porte au cou. Tu l’as vue faire fleurir l’ombre d’un bouquet de muguet sec sur une page de ton cahier.

<div class="wide"></div>

<div><a class="footnote" href="#p2">La petite porte • Sommaire</a></div>
