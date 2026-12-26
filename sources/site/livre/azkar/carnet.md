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

  .pages #p9 { font-size:15px }
  .pages #p9 p { line-height:1.26 }
  .pages .page:has(.bas) .bas[class*="imageMaskEdge"] {
    position:absolute; inset:auto 0 0; width:100%; margin:0; transform:none;
  }
  .pages .page .bas[class*="imageMaskEdge"] img { transform:none }
  .pages .page .bas[class*="imageMaskEdge"] { mask-position:50% 66% }
  .pages .page:has(.bas)::after { display:none }
  .pages .page:has(.bas) :is(.footnote,.pageNumber) { top:18px; bottom:auto }
  .pages .page:has(.bas) .pageNumber { top:20px }
  .pages .page:has(h5) { font-size:15.6px }
  .pages .page:has(h5) p { line-height:1.32; text-wrap:pretty }
  .pages .page:has(h5) h1 { font-size:39px; margin-bottom:15px }
  .pages #p5 p { line-height:1.24 }
  .pages #p3 { font-size:15px }
  .pages #p3 p { line-height:1.26 }
  .pages #p4 p { line-height:1.25 }
  .pages #p10 { font-size:16.5px }
  .pages #p6 p { line-height:1.42 }
  .pages #p8 { font-size:14.6px }
  .pages #p8 p { line-height:1.24 }
  .pages #p10 p { line-height:1.44 }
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

<img src="0.webp" alt="Azkar observe la bulle dans la tare de verre au couchant." style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-1">

<h1 style="font-size:min(10vw,2.2cm);line-height:1;margin:0;-webkit-text-stroke:min(.7vw,5px) #11262a">La tare de verre</h1>

<h2 style="font-size:min(6vw,.88cm);line-height:1.15;margin:0;-webkit-text-stroke:min(.55vw,4px) #11262a">Azkar Vyr</h2>

<div style="height:min(84vw,680px)"></div>

<div class="pageNumber" style="display:none"></div>

\page

<div class="wide imageMaskEdge3" style="--art:535px;--focus:0%"><img src="ville.webp" alt="La forteresse Eltab au-dessus des toits de la capitale."></div>

<h1>Sommaire</h1>

{{wide
<div id="sommaire" style="font-size:1.22em"><a href="#p3"><span>Le poids du verre</span><span>3</span></a>
<a href="#p4"><span>La main du maître</span><span>4</span></a>
<a href="#p5"><span>La balance du marchand</span><span>5</span></a>
<a href="#p6"><span>La signature d’Odran</span><span>6</span></a>
<a href="#p7"><span>Le coffret de l’enchanteresse</span><span>7</span></a>
<a href="#p8"><span>Une première commande</span><span>8</span></a>
<a href="#p9"><span>La robe rouge</span><span>9</span></a>
<a href="#p10"><span>La dernière halte</span><span>10</span></a>
<a href="#p11"><span>Lexique des noms et des lieux</span><span>11</span></a></div>
}}

\page

<div class="wide imageMaskEdge5" style="--art:406px;--focus:50%"><img src="1.webp" alt="Azkar et Ilyra devant la balance."></div>

{{wide
##### Eltabbar · La maison des Vyr · 9 ans
}}

# Le poids du verre

Ton père t’emmène pour la première fois chez un client.

Depuis le matin, ton père, Malrec Vyr, attend son tour dans la cour d’un riche marchand d’Eltabbar. Il a apporté des échantillons de cuivre qu’il a purifiés par magie. Il t’a confié le coffret qui les contient. À midi, quand le marchand vient enfin vous chercher, un homme en robe rouge entre dans la cour. Le marchand passe devant vous, s’incline devant le nouveau venu et le conduit chez lui.

Ton père te prend le coffret des mains.

<p class="replique">« Viens, Azkar. On va manger. »</p>

À l’auberge, tu lui demandes si le Mage rouge sait mieux purifier le cuivre que lui.

<p class="replique">« La dernière fois qu’il a essayé devant moi, il a brûlé le creuset. C’était mon élève. »</p>

Tu attends qu’il rie. Il continue de manger.

Malrec est un mage de rang modeste. Il gagne assez pour te faire donner de bonnes leçons et il compte bien te voir porter la robe rouge un jour. Jusqu’à ce matin, tu croyais que cela voulait dire devenir meilleur magicien que lui.

Ta mère, Ilyra, prépare des poudres et des onguents dans son atelier. Le lendemain, tu la trouves penchée sur sa balance. Dans un plateau repose une coupelle vide. Dans l’autre, une petite larme de verre vert, avec une bulle d’air au milieu.

<p class="replique">« Regarde bien les plateaux, dit-elle. Que se passe-t-il si j’enlève la coupelle ? »</p>

Tu lui montres du doigt le côté qui va descendre. Elle retire la coupelle. Tu as vu juste.

<p class="replique">« La goutte de verre pèse exactement autant que la coupelle. C’est ce qu’on appelle une tare. Grâce à elle, je peux peser la poudre sans compter le poids du récipient. J’aimerais en avoir une deuxième au cas où celle-ci se briserait. Tu saurais m’en faire une ? »</p>

Tu examines la larme à la lumière.

<p class="replique">« Je ne sais pas comment faire la bulle. »</p>

<p class="replique">« Et à ton avis, est-ce que la balance y verra quelque chose ? »</p>

Tu passes l’après-midi à essayer des cailloux de la cour. Vers le soir, tu en trouves un qui équilibre la coupelle à la perfection.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Azkar Vyr • Sommaire</a></div>

\page

<div class="wide bas imageMaskEdge7" style="--art:416px;--focus:50%"><img src="2.webp" alt="Odran observe Azkar courber une aiguille."></div>

{{wide
##### Eltabbar · Tes années d’étude · Vers 15 ans
}}

# La main du maître

Le jour où tu quittes la maison pour aller étudier la magie, ta mère te glisse la larme de verre dans la main. Tu lui demandes comment elle fera pour ses poudres. Elle te montre le caillou, tout lisse à force d’avoir servi.

Ton maître s’appelle Odran Vel. Au début de ton premier hiver auprès de lui, il distribue une aiguille d’acier à chaque élève. Il vous accorde une heure pour rendre le métal assez souple pour en faire un anneau à mains nues.

Au bout de quelques minutes, tu te piques le doigt. Tu portes la blessure à ta bouche et, quand tu regardes de nouveau, le sang a déjà cessé de couler.

Odran s’arrête devant ta table.

<p class="replique">« Tu attends qu’elle se plie toute seule ? »</p>

<p class="replique">« Maître, si je perçais un trou dans une feuille de cuivre, il y serait encore demain. Comment se fait-il que dans mon doigt, le trou se referme ? »</p>

Odran s’assied à côté de toi. Depuis une mauvaise fièvre, sa main gauche tremble. Tu l’as souvent vu se tenir le poignet de l’autre main pour tracer un cercle au tableau. Cette fois, il te tend la main et te laisse l’examiner.

<p class="replique">« Voilà dix ans que je cherche à comprendre pourquoi mon corps a su se débarrasser de la fièvre et n’a jamais su guérir cette main. Si tu trouves la réponse, Azkar, viens me voir. J’aimerais bien pouvoir me raser tout seul. »</p>

À la fin de l’heure, tu lui remets un anneau d’acier un peu de travers. Il le passe à son petit doigt.

Au fil des années, tu apprends auprès d’Odran à changer la nature des métaux, à durcir le bois et à rendre la pierre aussi malléable que l’argile. Quand vient le moment de choisir ta spécialité, tu restes avec lui pour étudier la transmutation du vivant.

La question qui te tient éveillé certains soirs est celle qu’Odran te conseille de réserver à vos leçons particulières. Si tu savais réparer une blessure mortelle, de combien de temps disposerais-tu pour le faire après le dernier battement du cœur ?

<div class="wide"></div>

<div><a class="footnote" href="#p2">Azkar Vyr • Sommaire</a></div>

\page

<div class="wide imageMaskEdge4" style="--art:420px;--focus:50%"><img src="3.webp" alt="Azkar ajuste la tare du marchand."></div>

{{wide
##### Eltabbar · L’atelier de ton père · Vers 24 ans
}}

# La balance du marchand

Tes études terminées, tu reviens chez tes parents et tu commences à travailler avec ton père. Malrec te cède la moitié de son établi. La première semaine, il te confie trois lingots à purifier. La deuxième, il te présente un marchand d’épices qui menace de traîner son apprenti devant un juge.

<p class="replique">« Chaque soir, il me manque du safran. Le garçon jure qu’il pèse tout ce qu’il vend et qu’il inscrit chaque vente dans le livre. Alors je voudrais savoir si quelqu’un a jeté un sort à ma balance. »</p>

Tu reconnais aussitôt l’enchantement. Le marchand l’a fait poser lui-même pour protéger les plateaux de cuivre contre la corrosion. Tu vérifies les poids un à un, puis les deux plateaux. Tout est juste.

<p class="replique">« Montrez-moi comment vous vendez votre safran. »</p>

Le marchand tire de sa sacoche une pile de petits carrés de papier. Il en dépose un sur le plateau de gauche et pose une tare à droite pour compenser le poids du papier. Tu repenses au caillou de ta mère. Le plateau de droite vient de descendre.

<p class="replique">« Depuis quand utilisez-vous ce papier ? »</p>

<p class="replique">« Depuis le début du mois. J’ai trouvé un fournisseur qui me le fait à moitié prix. »</p>

Le nouveau papier est plus fin que l’ancien. À chaque pesée, l’apprenti doit ajouter un peu trop de safran pour équilibrer la balance. Tu limes la tare jusqu’à ce que les deux plateaux restent à la même hauteur.

Le marchand repart avec sa balance. Une heure plus tard, l’apprenti passe la tête par la porte.

<p class="replique">« C’est vous, Azkar ? »</p>

Il te tend un petit paquet de papier plié en quatre. À l’intérieur, il y a juste assez de safran pour parfumer le riz du soir.

Dans les mois qui suivent, plusieurs marchands du bazar viennent te faire examiner des objets enchantés. Tous te demandent par ton prénom.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Azkar Vyr • Sommaire</a></div>

\page

<div class="wide bas imageMaskEdge2" style="--art:468px;--focus:50%"><img src="4.webp" alt="Azkar veille sur la main de son maître."></div>

{{wide
##### Eltabbar · Ton atelier · Vers 33 ans
}}

# La signature d’Odran

Il y a trois ans que tu as loué ta propre boutique. Tu passes tes journées à expertiser des objets pour les marchands d’Eltabbar. Le jeudi soir, tu fermes plus tôt. Odran vient dîner et vous consacrez la soirée à étudier les tremblements de sa main.

À chaque visite, ton maître écrit son nom en haut d’une feuille. Tu essaies un sort, puis il signe une seconde fois. Tu as des tiroirs pleins de ces feuilles. Sur certaines, les deux signatures se ressemblent tant que il faut les regarder à la loupe pour voir la moindre différence.

Ce soir, pour la première fois, la pointe de la plume reste immobile au-dessus du papier.

Tu retiens ton souffle. Une goutte d’encre tombe sur la feuille.

<p class="replique">« Azkar, je n’arrive plus à bouger les doigts. »</p>

Tu lèves le sort aussitôt. Odran ouvre et ferme la main plusieurs fois, puis il reprend sa plume. Le tremblement est revenu. Tu regardes avec soulagement les lettres inégales de son nom apparaître sous la tache.

<p class="replique">« Je crois qu’on va s’arrêter là pour ce soir », dis-tu.</p>

Odran retourne la feuille.

<p class="replique">« Avant de dîner, écris-moi donc comment tu t’y es pris. Je voudrais y réfléchir chez moi. »</p>

Vous continuez à travailler ensemble pendant les années qui suivent. Un soir, Odran te demande de réunir tes meilleures observations. Il veut les faire lire à un Mage rouge qui s’intéresse à la transmutation du vivant. C’est la première fois qu’il te propose de présenter tes propres travaux à la cour.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Azkar Vyr • Sommaire</a></div>

\page

<div class="wide imageMaskEdge6" style="--art:448px;--focus:50%"><img src="5.webp" alt="Azkar écoute vibrer la charnière du coffret."></div>

{{wide
##### Eltabbar · L’hiver dernier · Vers 37 ans
}}

# Le coffret de l’enchanteresse

Un soir d’hiver, une vieille dame se présente à ton atelier avec un coffret de bois sous le bras. Elle te demande de tirer les rideaux avant de le poser sur ton établi.

<p class="replique">« J’ai enchanté ce coffret il y a trente ans. Hier, il est tombé dans l’escalier. Depuis, impossible de l’ouvrir. »</p>

Elle pose le pouce sur une charnière et fredonne une note grave. Tu sens le bois vibrer sous tes doigts. La serrure reste bloquée.

<p class="replique">« D’ordinaire, ça suffit. Pourriez-vous le réparer ? Je voudrais garder pour moi ce qu’il contient. »</p>

Tu lui demandes de recommencer. Cette fois, tu colles l’oreille au couvercle. Au milieu de la note, tu entends un léger grésillement. Tu le connais bien. Enfant, tu tirais le même son des verres fêlés que ta mère te laissait pour jouer.

À la loupe, tu découvres une fissure dans le bronze de la charnière, juste sous le pouce de ta cliente. Tu rapproches les bords de la fente avec une petite pince et tu lui demandes de chanter encore une fois. Le pêne glisse. Elle retient le couvercle de la main.

Il te faut une bonne heure pour ressouder le bronze par magie sans abîmer le bois. Quand tu as fini, tu passes dans la pièce voisine pour laisser ta cliente vérifier le contenu du coffret. Tu l’entends ouvrir et refermer la serrure trois fois.

Elle te paie, remet ses gants et s’apprête à sortir quand tu lui demandes à quel nom établir le reçu.

<p class="replique">« Écrivez donc <em>l’enchanteresse</em>. Je saurai que c’est moi. »</p>

Quand tu relèves la tête, la porte se referme. Tu gardes le reçu.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Azkar Vyr • Sommaire</a></div>

\page

<div class="wide imageMaskEdge8" style="--art:307px;--focus:25%"><img src="6.webp" alt="Le traité ouvert dans la bibliothèque du Mage rouge."></div>

{{wide
##### Eltabbar · Trois jours plus tard · Vers 37 ans
}}

# Une première commande

Tu t’apprêtes à fermer l’atelier quand l’enchanteresse revient. Cette fois, elle a apporté de quoi dîner. Elle déballe deux chaussons à la viande encore chauds et te demande si quelqu’un d’autre a la clef de la boutique.

<p class="replique">« Mon propriétaire. Il habite à l’autre bout de la ville. »</p>

Elle tourne la clef dans la serrure et s’installe en face de toi.

Elle écarte les miettes et pose sur la table deux petites boucles de ceinture en argent. Même feuille de vigne gravée sur le fermoir, même défaut sur la troisième nervure.

<p class="replique">« On me demande si ces deux boucles ont été coulées dans le même moule. Combien prendriez-vous pour le découvrir ? »</p>

Tu retournes les boucles. À l’endroit où tu t’attendais à trouver le poinçon de l’orfèvre, le métal a été soigneusement poli.

<p class="replique">« Ça dépend. Est-ce que les propriétaires savent que vous les avez ? »</p>

<p class="replique">« L’un d’eux me les a confiées toutes les deux. C’est lui qui paiera vos honoraires. »</p>

<p class="replique">« Comment a-t-il entendu parler de moi ? »</p>

Elle ramasse du bout du doigt une miette de pâte sur sa manche.

<p class="replique">« L’autre soir, je vous ai demandé de réparer mon coffret. Vous auriez pu exiger de voir ce qu’il contenait. Vous m’avez laissée seule avec lui. »</p>

<p class="replique">« C’est ce que vous lui avez raconté ? »</p>

<p class="replique">« Oui. Et depuis, deux autres personnes m’ont demandé si vous accepteriez de travailler pour elles aussi. À condition que tout passe par moi. »</p>

Tu acceptes d’examiner les boucles et tu lui donnes ton prix. Pour le reste, tu verras quand elle t’apportera le travail.

Il te manque un livre pour distinguer les traces de moulage des marques laissées par les outils de l’orfèvre. À ta connaissance, le seul exemplaire à Eltabbar appartient à un Mage rouge qui t’a déjà refusé deux fois l’accès à sa bibliothèque. Tu préviens l’enchanteresse que ton client risque d’attendre longtemps.

Le lendemain matin, l’intendant du mage vient te chercher en voiture. Dans la bibliothèque, le traité est ouvert à la bonne page. Les dessins te permettent de reconnaître sur les deux fermoirs la marque d’un même moule ébréché. Tu repars avec la réponse que ton client attendait.

Quelques semaines plus tard, l’enchanteresse te demande de comparer l’empreinte d’un sceau avec celle d’une lettre conservée au palais. Cette fois, il suffit de deux heures pour que tu aies la lettre entre les mains.

Pour ces deux expertises, tu as touché jusqu’au dernier sou de ce que tu avais demandé. Tu ignores encore qui t’a payé. Une chose surtout t’intrigue. Tu te souviens très bien d’avoir donné à l’enchanteresse le titre du traité. Tu ne lui as jamais dit quel chapitre tu voulais lire.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Azkar Vyr • Sommaire</a></div>

\page

<div class="wide imageMaskEdge1" style="--art:383px;--focus:27%"><img src="7.webp" alt="L’enchanteresse remet le billet à Azkar."></div>

{{wide
##### Eltabbar · Le soir du départ · 38 ans
}}

# La robe rouge

Tu viens de prendre le thé chez Odran Vel. Il y a plusieurs mois, sur son conseil, tu as envoyé une copie de tes travaux à la cour. Ton ancien maître porte encore au petit doigt l’anneau que tu lui as fait pendant ton premier hiver chez lui. En te raccompagnant, il t’a demandé où tu en étais de tes démarches pour obtenir la robe rouge.

<p class="replique">« On m’a confirmé que mes notes étaient bien arrivées. J’attends toujours qu’on veuille bien me recevoir. »</p>

Odran a soupiré.

<p class="replique">« Tu es prêt, Azkar. Si j’avais encore mes entrées à la cour, il y a longtemps que tu aurais eu cette entrevue. »</p>

En rentrant à l’atelier, tu trouves l’enchanteresse assise sur le pas de ta porte. Elle te suit à l’intérieur et te tend un billet.

{{descriptive
Rends-toi dans les marches de Gauros. Le 12 Mirtul au matin, présente-toi sur le pont du hameau où vit Yelena Voss. Quelqu’un te demandera de vérifier un reçu. Cette personne te décrira l’objet que tu dois récupérer et te dira où le rapporter.

Cette mission ne concerne que toi. Si sa véritable nature est révélée, elle sera considérée comme un échec, avec toutes les conséquences que cela implique.
}}

Tu tends le billet à l’enchanteresse.

<p class="replique">« Vous savez ce que je vais chercher ? »</p>

<p class="replique">« On m’a dit que vous l’apprendriez sur place. Si vous rapportez l’objet, vous aurez votre récompense. Cette fois, on m’a demandé ce que vous aimeriez recevoir. »</p>

Tu repenses au livre ouvert à la bonne page, à la lettre du palais et à la conversation que tu viens d’avoir avec Odran.

<p class="replique">« J’aimerais que quelqu’un accepte enfin de me recevoir pour examiner ma candidature au rang de Mage rouge. »</p>

L’enchanteresse prend le temps de replier le billet avant de te le rendre.

<p class="replique">« Je transmettrai votre demande, Azkar. C’est tout ce que je peux vous promettre. »</p>

Ces gens ont réussi à te faire entrer dans la bibliothèque d’un Mage rouge en une nuit. S’ils peuvent aussi te faire recevoir à la cour, tu as bon espoir de gagner ta robe.

Tu fermes l’atelier et tu vas retenir une place dans la première caravane en partance pour Gauros.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Azkar Vyr • Sommaire</a></div>

\page

<div class="wide bas imageMaskEdge3" style="--art:586px;--focus:71%"><img src="8.webp" alt="La dernière halte au-dessus de la vallée."></div>

{{wide
##### 11 Mirtul 1483 CV · Marches de Gauros · 38 ans
}}

# La dernière halte

Le muletier dételle ses bêtes quand tu le rejoins pour lui demander à quelle heure vous repartirez demain. Il te montre un petit groupe de maisons au fond de la vallée. Dans la lumière du soir, tu distingues le chemin qui descend jusqu’à la rivière.

<p class="replique">« C’est là qu’habite Yelena Voss. Si tu veux être au pont demain matin, tu iras plus vite à pied. Il me faut une bonne heure rien que pour charger ces deux bourriques. »</p>

Après le souper, tu prépares ton sac. Tu ranges ta loupe, tes pinces et tes outils de graveur. En fouillant dans ta poche pour retrouver le billet, tu en sors la petite larme de verre vert.

Tu te demandes si ton père se souvient encore de ce marchand de cuivre qui vous avait fait attendre toute une matinée. Tu aimerais bien voir la tête de Malrec le jour où tu rentreras chez lui en robe rouge.

Tu glisses le billet et la tare dans ta poche, puis tu demandes au muletier de te réveiller à l’aube.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Azkar Vyr • Sommaire</a></div>

\page

# Lexique des noms et des lieux

{{wide
### Au fil des années

| Âge | Souvenir | Page |
|:---|:---|:---:|
| 9 ans | Le caillou qui équilibre la coupelle d’Ilyra | [3](#p3) |
| Vers 15 ans | Ta première leçon de transmutation | [4](#p4) |
| Vers 24 ans | Tes débuts chez Malrec | [5](#p5) |
| Vers 33 ans | Tes recherches avec Odran | [6](#p6) |
| Vers 37 ans | La visite de l’enchanteresse | [7](#p7) |
| Vers 37 ans | Les deux boucles en argent | [8](#p8) |
| 38 ans | Ta demande d’entrevue | [9](#p9) |
| 38 ans | La veille du rendez-vous | [10](#p10) |
}}

### Personnages

#### Azkar Vyr

Tu as 38 ans. Transmutateur à Eltabbar, tu gagnes ta vie en expertisant des objets enchantés. Tu espères bientôt porter la robe rouge.

#### Enchanteresse (l’)

Tu as réparé son coffret. Depuis, elle te propose du travail pour le compte de clients que tu n’as jamais rencontrés. Tu ignores son nom.

#### Ilyra Vyr

Ta mère. Elle prépare des poudres et des onguents. Elle t’a donné la petite tare de verre vert que tu gardes dans ta poche.

#### Malrec Vyr

Ton père. Ce mage de rang modeste purifie les métaux pour les marchands d’Eltabbar. Un de ses anciens élèves porte aujourd’hui la robe rouge.

#### Odran Vel

Ton maître de transmutation. Depuis des années, vous cherchez ensemble un moyen de guérir les tremblements de sa main gauche. Il te juge prêt à devenir Mage rouge.

#### Yelena Voss

Une habitante du hameau où tu as rendez-vous. Tu ne connais d’elle que son nom.

### Relations

#### Tes clients

L’enchanteresse parle en leur nom. Ils ont des entrées au palais et paient bien. Tu leur as demandé de t’obtenir une entrevue à la cour. Tu attends leur réponse.

#### Mages rouges

Les mages qui gouvernent Thay. Tu cherches à obtenir une entrevue pour présenter ta candidature.

### Lieux

#### Eltabbar

Capitale de Thay. Tu y as grandi, étudié la magie et ouvert ton atelier.

#### Marches de Gauros

La région où te conduit ta dernière commande. Le 12 Mirtul au matin, sur le pont du hameau où vit Yelena Voss, quelqu’un te demandera de vérifier un reçu.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Azkar Vyr • Sommaire</a></div>
