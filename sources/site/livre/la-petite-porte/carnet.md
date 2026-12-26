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
<a href="#p9"><span>Quelques-uns seulement</span><span>9</span></a>
<a href="#p10"><span>La lettre et les frais de voyage</span><span>10</span></a>
<a href="#p11"><span>La part de l’écuyer</span><span>11</span></a>
<a href="#p12"><span>Lexique des noms et des lieux</span><span>12</span></a></div>
}}

\page
<div class="wide imageMaskEdge5" style="--art:330px;--focus:50%"><img src="1.webp" alt="Olek accueille son prince au guichet de la cuisine, sous les yeux de Mara."></div>

{{wide
##### Eltabbar · Six ans
}}

# À l’Oie couronnée

Tes parents, **Mara et Olek**, s’occupent de la maison d’un dignitaire d’Eltabbar. Vous habitez tous les trois au-dessus des cuisines.

Ce soir, le maître a invité quarante personnes à dîner. Tes parents doivent servir les invités. Ils n’ont pas le temps de manger avec toi.

Alors, pour que tu te sentes moins seul, ils ont inventé un jeu. La cuisine devient une auberge, l’Oie couronnée. Tes parents jouent les aubergistes et toi, tu es un prince en voyage.

Dans la petite pièce où tu manges, un volet en bois donne sur la cuisine. C’est la porte de l’auberge. Tu grimpes sur un sac de riz pour frapper à la porte.

**Deux petits coups, puis un grand.** C’est votre signal.

<p class="replique">« Complet ! » crie ton père.</p>

Tu souris. Il dit toujours ça. Tu sais qu’il va t’ouvrir dès qu’il aura fini de se déguiser.

Le volet s’ouvre. Ce soir, ton père s’est collé sous le nez les moustaches rousses de ton soldat de bois.

<p class="replique">« Ah ! C’est vous, mon prince ! Pour vous, on a toujours une place. Vous avez fait bon voyage ? »</p>

<p class="replique">« Oh non ! Des brigands m’ont pris mon cheval ! Mon écuyer a dû me porter sur son dos jusqu’ici. »</p>

<p class="replique">« Le pauvre ! dit ta mère. Tu lui as donné à boire ? »</p>

Tu secoues la tête. Ta mère te tend deux gobelets, un pour toi et un pour ton écuyer imaginaire.

Elle t’a gardé la cuisse du canard aux figues, avec toute la peau croustillante que tu aimes. Et comme vous êtes deux, tu as droit à deux parts de gâteau.

Tu t’endors avant le dessert des grandes personnes. Quand ton père te soulève, tu lui passes les bras autour du cou. Tu sens sous ta joue un peu de la colle qui lui a servi à fixer les moustaches.

<p class="replique">« Papa, j’ai oublié de te payer. »</p>

Il te dit tout bas que ta mère a déjà pris ce qu’il fallait dans les sacoches de ton cheval.

<p class="replique">« Mais papa, les brigands m’ont pris mon cheval. »</p>

Ton père s’arrête au milieu de l’escalier.

<p class="replique">« Ah oui. Eh bien, ce soir, c’est la maison qui offre ! »</p>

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

Tu as écrit quatre fois ton nom. À la première ligne, tu as dessiné une grande boucle sous la dernière lettre. Elle prend toute la place.

<p class="replique">« Tu as bien fait d’abandonner la boucle. À ton âge, j’en ai ajouté une à ma signature. À présent il m’arrive de signer deux cents fois dans la journée. »</p>

En se penchant, il a laissé glisser hors de sa chemise le médaillon d’or qu’il porte toujours au cou. C’est la première fois que tu le vois d’aussi près. De loin, tu as toujours cru que la petite chose verte au milieu des fils d’or était une pierre.

\column

Elle a des genoux.

Le médaillon est une cage. Une fée minuscule est assise au fond, les pieds entre les barreaux. Le vert vient de ses ailes repliées sur ses épaules. Elle a pris une de ses chevilles à deux mains et s’examine la plante du pied.

<p class="replique">« Qu’est-ce qu’elle a ? » demandes-tu.</p>

Le marbrier suspend son travail. Le maître de maison lève la petite cage à hauteur de son bon œil.

La fée lui fait un doigt d’honneur.

Pour ne pas éclater de rire, tu te mords la joue jusqu’au sang.

<p class="replique">« Elle va beaucoup mieux, à ce que je vois. »</p>

Il remet le médaillon dans sa chemise et te rend ton exercice.

À souper, ta mère veut savoir si tu as bien pensé à le regarder en face. Tu lui racontes tout. Ton père demande de quel doigt elle s’est servie et tu le lui montres. Il veut savoir si, pour un si petit doigt, on arrive tout de même à bien comprendre.

Tu lui assures que oui.

Le lendemain, ton père te fait promettre de ne pas répéter au maître que ta mère a ri aussi.

<div><a class="footnote" href="#p2">La petite porte • Sommaire</a></div>

\page
<div class="wide imageMaskEdge4" style="--art:350px;--focus:50%"><img src="3.webp" alt="Les fouilles en miniature dans la maison de Senn."></div>

{{wide
##### Eltabbar · Treize ans
}}

# La maison de Senn

Dans un livre de maître Iven, tu reconnais au bas d’une gravure la signature du maître de maison. La grande boucle lui a encore joué un tour. Elle traverse le pied d’un des hommes qui portent le cercueil.

<p class="replique">« Il vous a prêté ses dessins ? »</p>

Maître Iven referme le livre et te montre le nom sur la couverture. Le maître de maison a écrit le livre entier.

Dans sa jeunesse, c’était un archéologue célèbre. Quand il a exposé à Eltabbar les objets trouvés dans la tombe de Senn, il y avait une telle foule que maître Iven a vendu sa place dans la file pour le prix d’une semaine de leçons.

<p class="replique">« J’y suis retourné le lendemain. Il pleuvait. J’ai pu tout voir. »</p>

Parmi les objets de la tombe, tu reconnais la petite maison en terre cuite qui trône dans le cabinet du maître. Elle est longue comme ton avant-bras. Au milieu de la cour, une servante à tête d’oiseau tire de l’eau du puits. Sur le toit, un homme dort à l’ombre d’une toile rayée.

Le livre dit que Senn a fait reproduire sa demeure pour y vivre après sa mort. Le soir, tu demandes au maître comment Senn faisait pour rentrer chez lui.

<p class="replique">« Par la porte, je suppose. »</p>

Tu lui apportes la maison. Il la tourne deux fois sur ses genoux. Aucun des quatre murs n’a de porte.

<p class="replique">« Passe-moi donc mes lunettes. »</p>

Vous finissez par trouver, sous la poussière, deux rainures de part et d’autre du puits. Tu tires sur la tête de la servante. Toute une partie de la cour vient avec elle. Au-dessous, un escalier peint descend jusqu’à une petite porte bleue.

Ton premier réflexe est de regarder au fond du trou s’il y a quelque chose à prendre.

Une minuscule échelle de cuivre, toute verte, est couchée sur les marches. Tu la sors avec une pince. Elle tient tout juste debout contre le mur de la cour. Le dormeur a désormais de quoi descendre de son toit.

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

Tu as préparé ton examen chez maître Iven jusque tard dans la soirée. En rentrant, tu manges les six prunes jaunes que ta mère t’a données.

Tu as encore les noyaux dans la main quand tu entends ton père parler derrière le volet de l’office.

<p class="replique">« Le jour où le vieux perdra son autre œil, j’aimerais bien être le premier qu’il appelle. »</p>

Tu allais frapper. Tu serres le poing sur les noyaux. L’un d’eux est fendu et te pique la paume.

<p class="replique">« Tu irais, toi ? demande ta mère. »</p>

<p class="replique">« Bien sûr que j’irais. Je lui dirais qu’il a encore une bonne heure à dormir. Qu’il fait nuit noire. »</p>

Ta mère part de ce petit rire aigu qui lui coupe le souffle. Tu attends les deux petites tapes que ton père lui donne dans le dos quand ça lui arrive. Tu les entends.

<p class="replique">« Tu te souviens, au printemps, quand il a cru que ça y était ? »</p>

Tu t’en souviens aussi. Un matin, une tache brune brouillait la vue du maître. Elle avait disparu avant l’arrivée du guérisseur. Pourtant, pendant trois semaines, c’est ta mère qui lui a lu son courrier.

<p class="replique">« Il me tenait le poignet, dit-elle. J’avais beau lui répéter que j’étais là, il ne voulait pas me lâcher. J’en avais la marque. »</p>

Ton père lui demande d’imiter le maître.

Elle la refait. Tu reconnais jusqu’à la façon qu’il a, quand il est ému, de prononcer le nom de ta mère en deux fois.

<p class="replique">« Ma… Mara, vous êtes encore là ? »</p>

Ton père lui fait recommencer. C’est la première fois que tu entends à quel point ils détestent cet homme.

<p class="replique">« Tu sais ce qui me console, Olek ? Le jour où il faudra lui donner la becquée, son fils sera à l’autre bout du monde. Il n’aura que nous. »</p>

<p class="replique">« Pourvu qu’il vive vieux, alors. »</p>

Tu ressors dans la cour. Tu jettes les noyaux un à un sur le toit de la remise et tu rentres par le grand escalier.

Au matin, ta mère est assise au pied de ton lit avec une tasse de lait chaud. Ton père est allé dès l’aube faire la queue devant l’école pour te retenir une place à l’ombre. L’an dernier, un garçon s’est évanoui en plein soleil.

<p class="replique">« Tu as la figure toute chiffonnée, mon amour. Tu as peur ? »</p>

Tu fais oui de la tête. Elle croit que tu as peur de l’examen. Elle pose la tasse par terre et se glisse à côté de toi sous la couverture, tout habillée. Vous restez là jusqu’à ce que ton père revienne te chercher.

<div><a class="footnote" href="#p2">La petite porte • Sommaire</a></div>

\page
<div class="wide bas imageMaskEdge7" style="--art:380px;--focus:50%"><img src="5.webp" alt="Le singe en ivoire au fond de la coupe."></div>

{{wide
##### Eltabbar · Dix-sept ans
}}

# Les frais de port

La première lettre que tu reçois de la Porte de Baldur contient une offre d’emploi et un dessin assez grossier de deux fesses.

Les fesses appartiennent à un petit singe en ivoire que **Silas**, le fils du maître de maison, vient d’acheter à un marin. Sous le derrière du singe, le sculpteur a gravé quelques signes. Silas les a recopiés de son mieux. Si tu peux les déchiffrer avant que son père parte pour la Porte de Baldur, il te paiera deux pièces d’argent.

Le maître possède une seconde maison à la Porte de Baldur. Silas y tient la boutique d’antiquités de son père. Le maître s’y rend de temps en temps pour voir comment vont les affaires. À chacun de ses retours, ton père et lui passent des soirées entières à en éplucher les comptes.

Tu demandes à Olek ce que valent deux pièces d’argent pour ce genre de travail.

<p class="replique">« Pour le premier singe, c’est bien. Après, il faudra voir combien il le vend. »</p>

L’inscription te prend huit jours. Le sixième, tu t’aperçois que Silas a dessiné le singe les pieds en l’air et recopié les signes dans le même sens. Une fois la feuille retournée, tu reconnais une formule qu’on gravait au fond des coupes à boire pour que les convives la découvrent en les vidant.

\column

*Encore une, et je chante.*

Tu envoies ta traduction à Silas. Au retour de son père, tu reçois tes deux pièces et un mot de remerciement. Un riche propriétaire de navires a payé le singe douze pièces d’or. Il l’a fait fixer au fond d’une grande coupe en argent.

Pour le second travail, tu demandes un dixième du prix de vente.

Silas te répond qu’à ce tarif il attend de toi une copie de l’inscription à l’encre rouge, sa traduction sur beau papier et, pour les objets qui proviennent d’une sépulture, le nom du défunt.

*Les gens aiment pouvoir dire à leurs invités à qui appartenait le plat dans lequel on leur sert le poisson.*

Au bas de la lettre, il a ajouté une ligne qui te fait sourire.

*Dis-moi, le petit bonhomme sur le toit, tu l’as laissé dormir ou tu l’as descendu ?*

Tu prends une feuille de beau papier. À l’encre rouge, tu dessines le dormeur assis sur la margelle du puits, les pieds dans l’eau.

Tu pourrais attendre le prochain voyage du maître. Mais tu as trop hâte que Silas voie ton dessin. Cette fois, tu paies toi-même le port de la lettre.

<div><a class="footnote" href="#p2">La petite porte • Sommaire</a></div>

\page
<div class="wide imageMaskEdge5" style="--art:365px;--focus:50%"><img src="6.webp" alt="Une voix te parvient de la petite porte bleue."></div>

{{wide
##### Eltabbar · Dix-neuf ans
}}

# La petite porte

Depuis trois jours, le maître te dicte ses souvenirs de fouilles. Il aimerait que tu en tires un livre. Chaque matin, il te fait relire à voix haute les pages de la veille. Il a déjà dû admettre que deux de ses meilleures aventures étaient arrivées à d’autres.

Cet après-midi, il s’est endormi au milieu d’une phrase. Sa main gauche pend au bord du fauteuil. Dans la droite, posée à plat sur sa poitrine, il tient la chaîne de son médaillon.

Tu attends un peu avant de reposer ta plume. Il lui arrive de fermer l’œil assez longtemps pour retrouver un nom.

Près de la lampe, un bouquet de muguet sec projette son ombre sur ton cahier. Dans cette ombre, une clochette se balance.

Tu lèves la tête. Il ne reste au bouquet que des tiges nues. Les dernières fleurs sont tombées ce matin quand tu as déplacé le vase. Tu en as encore une, toute fripée, collée à ta manche.

Une deuxième clochette paraît sur la page, puis une troisième. Au fond de sa cage, la fée a passé un bras entre les barreaux. Du bout de l’index, elle fait danser les trois fleurs sur le papier. Dans le vase, les tiges restent nues.

\column

La fée désigne ta plume. À ton tour de jouer. Tu dessines une abeille.

La première clochette se referme dessus.

Tu déplaces la lampe. L’ombre glisse sur la page. De ton abeille, il ne reste que six petites pattes à l’encre noire. La fée a les deux mains sur la bouche.

Tu hésites, puis tu dessines l’escalier de Senn. Pour la petite porte, au bas des marches, tu débouches ton encrier de bleu.

Deux petits coups, puis un grand, résonnent dans le bois de ton pupitre.

Tu te retournes vers le fauteuil. Le maître dort toujours. La fée a le poing levé contre un barreau. Elle attend.

C’est ton signal à l’Oie couronnée. Cette fois, c’est toi l’aubergiste. Tu souffles la réplique de ton père.

<p class="replique">« Complet ! »</p>

De l’autre côté de la petite porte, tout contre ta main qui tient encore la plume, une voix de femme te répond.

<p class="replique">« Même pour moi ? J’ai fait un si long voyage. »</p>

<div><a class="footnote" href="#p2">La petite porte • Sommaire</a></div>

\page
<div class="wide imageMaskEdge5" style="--art:317px;--focus:50%"><img src="7.webp" alt="Le maître dépose le médaillon de Miette dans ta main."></div>

{{wide
##### Eltabbar · Dix-neuf ans · Trois semaines plus tard
}}

# Quelques-uns seulement

Ce matin, le maître te demande s’il fait encore nuit. Le soleil lui donne en plein visage.

Tu repenses aux paroles de ton père, le soir des prunes jaunes.

<p class="replique">« Il est presque midi, monsieur. »</p>

<p class="replique">« Alors me voilà tout à fait aveugle. Approche, mon garçon. Je n’en ai plus pour longtemps et j’ai quelques mensonges à retirer de ce livre. »</p>

Tu ouvres ton cahier.

<p class="replique">« Le bracelet aux serpents, à Delhumide. Où l’ai-je trouvé ? »</p>

<p class="replique">« Au poignet de la reine. Vous avez failli perdre la main quand le couvercle est retombé. »</p>

<p class="replique">« Je l’ai acheté au marché de Delhumide. Le marchand voulait aussi me vendre la main. »</p>

<p class="replique">« Et les deux masques ? »</p>

<p class="replique">« Achetés aussi. Mais je n’en ai acheté que quelques-uns ! Ne va pas tout rayer. »</p>

À sa première fouille, il a tout fait dans les règles. Il a remis au gouverneur un plan de la tombe et la liste de son contenu.

<p class="replique">« Ses hommes ont emporté les cercueils. L’année suivante, j’ai reconnu le prince. Il montait la garde à la porte du gouverneur. »</p>

<p class="replique">« Depuis, je préfère piller une tombe moi-même plutôt que de laisser ses trésors tomber entre de mauvaises mains. Ici, à Thay, on ne fait pas dans le détail. »</p>

Il te tend une lettre cachetée. Le pli ne porte aucun nom.

<p class="replique">« Un dernier service, mon garçon. Essaie de travailler pour les gens qui m’ont écrit. Ils ont de bonnes pistes. Il leur manque un explorateur. »</p>

<p class="replique">« J’ai travaillé pour eux trente ans. J’ai parfois eu honte de leurs méthodes. Mais ils paient bien et ils t’aideront à protéger ce qui compte vraiment pour toi. »</p>

<p class="replique">« À qui puis-je en parler ? »</p>

<p class="replique">« À personne. Si tu parles, ils te tueront. »</p>

Tu attends qu’il sourie.

<p class="replique">« Enfin, ça restera entre nous. Je te connais. »</p>

Il passe sa chaîne par-dessus sa tête. Tu tends la main et il y dépose le médaillon.

<p class="replique">« Elle s’appelle Miette. Pour rien au monde je ne la confierais à quelqu’un d’autre. Ni à mon fils, ni à ta mère, ni à ton père. »</p>

Il approche un doigt de la cage.

<p class="replique">« Dis-moi, elle me fait encore son geste ? »</p>

<p class="replique">« Non, monsieur. »</p>

Miette lui tient le bout du doigt à deux mains.

<div><a class="footnote" href="#p2">La petite porte • Sommaire</a></div>

\page
<div class="wide imageMaskEdge2" style="--art:242px;--focus:47%"><img src="lettre.webp" alt="Miette se penche entre les barreaux de son médaillon pour lire la lettre avec toi."></div>

{{wide
##### Eltabbar · Dix-neuf ans · Avant le départ
}}

# La lettre et les frais de voyage

Dans ta chambre, tu brises le cachet. Miette s’accroche aux barreaux pour lire avec toi. Tu cherches d’abord la signature au bas de la feuille. Il n’y en a pas.

{{descriptive,font-size:1em
Monsieur,

Le **12 Mirtul** au matin, rendez-vous à **Pont-des-Aulnes**, dans les Marches de Gauros. Demandez à voir **Yelena Voss**. Elle habite la grande maison au toit rouge, au-dessus du lavoir.

Interrogez-la sur les troubles qui agitent le ravin. Nous avons de bonnes raisons de croire qu’un artefact en est la cause. À vous de découvrir de quoi il s’agit et de le récupérer intact.

Gardez le silence sur cette mission, y compris devant dame Voss.

Cette mission vous concerne, vous seul. Si sa véritable nature est révélée, nous la tiendrons pour un échec, avec toutes les conséquences que cela implique.

À votre retour à **Eltabbar**, voici où me faire parvenir l’objet.

<div style="margin:.6em 0 .6em 2em">Le Raton<br>7, ruelle des Trois-Dés<br>Eltabbar</div>

Le réceptionniste vous attendra au comptoir. Donnez-lui le paquet et demandez un reçu. Je vous conseille de le garder jusqu’à ce que vous ayez touché votre argent.
}}

\column

Le soir même, tu remontes chez le maître avec ton cahier. Il a fait deux fouilles dans les Marches de Gauros. Tu voudrais savoir comment il s’y est rendu.

<p class="replique">« La première fois, à cheval. La seconde, en barge jusqu’à Keluthar. Après, à pied. »</p>

<p class="replique">« Et le cheval ? »</p>

<p class="replique">« Tu as bien le plan de la première fouille ? Regarde où j’ai trouvé l’entrée de la tombe. »</p>

Tu retrouves le dessin. Au milieu d’un champ, les quatre jambes d’un cheval dépassent d’un trou.

<p class="replique">« On l’a sorti ? »</p>

<p class="replique">« Bien sûr. Il m’a fallu six hommes. Prends la barge. »</p>

Sur les quais du quartier des Entrepôts, une batelière te propose une place jusqu’à Keluthar pour une pièce d’or. Départ le 3 Mirtul à l’aube.

L’hiver dernier, tu as déchiffré le même nom sur un miroir et au dos de deux boucles d’oreilles. Silas a retrouvé une descendante de leur propriétaire. Elle lui a acheté le miroir quarante-huit pièces d’or et les boucles soixante-cinq.

Ton dixième t’a rapporté onze pièces d’or et trois d’argent. Une fois la traversée payée, il t’en reste dix d’or et trois d’argent.

À tes parents, tu dis que tu vas relever des inscriptions dans les Marches de Gauros pour le livre du maître. Olek veut savoir qui paie le voyage.

<p class="replique">« Moi. »</p>

Ton père repose sa fourchette.

<p class="replique">« Il va falloir qu’on reparle de tes tarifs. »</p>

<div class="wide"></div>

<div><a class="footnote" href="#p2">La petite porte • Sommaire</a></div>

\page
<div class="wide imageMaskEdge3" style="--art:322px;--focus:45%"><img src="pont-des-aulnes.webp" style="object-position:18% 50%" alt="Sur la place, la lavandière au ruban bleu lève les yeux vers toi. Face à toi se dresse la maison au toit rouge de Yelena Voss."></div>

{{wide
##### Du 3 au 12 Mirtul · D’Eltabbar à Pont-des-Aulnes
}}

# La part de l’écuyer

Le 3 au matin, Mara te rejoint sur le quai. Elle t’a préparé dix rations de voyage. Tu lui demandes comment tu vas faire tenir tout ça dans ton sac. Elle en retire ton deuxième encrier, deux livres et une paire de chaussures.

<p class="replique">« Comme ça. »</p>

En t’embrassant, elle te glisse encore un paquet dans la poche.

Sur le lac Thaylambar, tu passes la première journée à dessiner Eltabbar vue du large. À la tombée du jour, tu ouvres le paquet de ta mère. Deux parts de gâteau aux figues.

Tu poses le médaillon sur ton genou.

<p class="replique">« D’habitude, je mange aussi la part de l’écuyer. »</p>

Tu déposes une miette sur l’ongle de ton pouce. La fée regarde la miette, puis elle te regarde.

<p class="replique">« Pardon. »</p>

Tu lui présentes la part entière. À travers les barreaux, elle entreprend de dégager la plus grosse figue.

Le 5 au soir, la barge accoste à Keluthar. Une marchande de laine cherche quelqu’un pour tenir son registre jusqu’à Denzar. En échange, tu dormiras chaque soir à l’abri avec ses gens.

\column

Le 6, vous longez à pied la rive nord du lac. Tu paies trois pièces d’argent au premier poste fiscal de Delhumide. Dans les pâturages, tu apprends à peser une toison et à déduire le poids de la ficelle. La marchande y tient beaucoup.

Le 10, à Denzar, tu rejoins deux muletiers. Le 11, vous suivez la piste des mines jusqu’au relais des monts du Levant. Le soir, tu leur rédiges une réclamation. On leur a compté deux fois le passage du même chariot.

Le 12 à l’aube, tu ouvres ta dernière ration. Machinalement, tu partages la figue en deux.

Une heure de descente et tu aperçois Pont-des-Aulnes. Du haut du sentier, tu dessines le pont de bois, le lavoir sur l’autre rive et la grande maison au toit rouge juste au-dessus.

Tu fermes les yeux. Comment vas-tu décrire ça au maître ? Tu entends les sabots sur les planches, le torrent sous le pont et, par moments, le claquement d’un battoir. Tu notes les trois bruits dans la marge.

Au péage, un des muletiers paie ton passage pour te remercier de la lettre. **Il te reste dix pièces d’or.**

Tu traverses le pont. Au lavoir, une femme enroule un ruban mouillé autour de son poing. Elle lève les yeux vers toi.

<div class="wide"></div>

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
| 19 ans | Les aveux du maître et le médaillon | [9](#p9) |
| 19 ans | La lettre et les frais de voyage | [10](#p10) |
| 19 ans | La traversée du lac et la route des mines | [11](#p11) |
}}

### Ta famille

#### Mara

Ta mère. Elle dirige les cuisines. Quand la vue du maître de maison le fatigue, elle lui lit son courrier. Elle sait imiter sa voix à la perfection.

#### Olek

Ton père. Il tient les comptes de la maison et vérifie ceux de la boutique avec le maître. C’est à lui que tu demandes conseil pour négocier le prix de tes traductions.

### Tes études et tes travaux

#### Maître Iven

Ton professeur à Eltabbar. Dans l’un de ses livres, tu as reconnu la signature de l’homme qui paie tes études.

#### Le maître de maison

Le dignitaire qui emploie tes parents et vous loge tous les trois. Autrefois célèbre pour ses fouilles, il te dicte aujourd’hui ses souvenirs. Désormais aveugle, il t’a confié Miette.

#### La maquette de Senn

Une demeure de terre cuite trouvée dans une tombe. Tu as découvert sous le puits un escalier qui mène à une petite porte bleue. Le dessin de cet escalier est ta première illustration publiée.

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

#### Keluthar

Tu y as débarqué le 5 Mirtul, après trois jours sur le lac Thaylambar.

#### Denzar

Village de Gauros où tu as quitté la marchande de laine pour suivre la piste des mines.

#### Pont-des-Aulnes

Le hameau des Marches de Gauros où tu dois rencontrer Yelena Voss le 12 Mirtul au matin.

### La lettre et le médaillon

#### Le Raton

Le destinataire du paquet au 7, ruelle des Trois-Dés, à Eltabbar. Seule l’adresse de livraison porte ce nom. Garde le reçu jusqu’au paiement.

#### Miette

La fée qui vit dans le médaillon que le maître vient de te donner. Tu l’as vue faire fleurir l’ombre d’un bouquet de muguet sec sur une page de ton cahier.

<div class="wide"></div>

<div><a class="footnote" href="#p2">La petite porte • Sommaire</a></div>
