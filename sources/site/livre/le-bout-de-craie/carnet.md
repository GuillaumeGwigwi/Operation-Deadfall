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
.pages #p11 #craie { mask-position:50% 68% }
.pages .page .footnote { color:#745037 }
.pages .page h5 { letter-spacing:.075em; color:#584334 }
.pages .page h1 + p { break-inside:avoid-column }
/* Retrait des tirets de dialogue. */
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
  .pages .page .bas[class*="imageMaskEdge"] { mask-position:50% 70% }
  .pages .page:has(.bas)::after { display:none }
  .pages .page:has(.bas) :is(.footnote,.pageNumber) { top:18px; bottom:auto }
  .pages .page:has(.bas) .pageNumber { top:20px }
  .pages .page:has(h5) { font-size:15.6px }
  .pages .page:has(h5) p { line-height:1.28; text-wrap:pretty }
  .pages .page:has(h5) h1 { font-size:36px; margin-bottom:15px }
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
.pages .page h1 + p { display:flow-root }
.pages .page .descriptive { break-inside:avoid; }
.pages .page .descriptive p { text-align:left }
.pages .page .footnote { white-space:nowrap }
.pages #boutique img { object-position:85% center }
.pages #suite-16 img { object-position:24% center }
.pages #tour img { object-position:34% center }
.pages #voyage img { object-position:70% center }
.pages .page h4 { break-after:avoid }
.pages .page h4 + p { break-inside:avoid }
@media print, screen and (min-width:836px) {
  .pages .page:has(h5) p.replique { margin-block:.25em }
  .pages .page:has(h5) .descriptive p { font-size:14px; line-height:1.26 }
  .pages .page:has(.bas) { column-fill:balance }
  .pages :is(#p3,#p4,#p9,#p10,#p16) { font-size:16.5px }
  .pages :is(#p3,#p4,#p9,#p10,#p16) p { line-height:1.39 }
  .pages #p6 { font-size:14.9px }
  .pages #p6 p { line-height:1.23 }
  .pages #p7 p { line-height:1.41 }
  .pages #p7 .descriptive p { font-size:15px; line-height:1.32 }
  .pages #p16 { font-size:17.5px }
  .pages #p19 p { line-height:1.24 }
  .pages #p18 table { font-size:14px; margin-bottom:15px }
  .pages #p18 table td { padding:.28em .5em }
  .pages #p16 #suite-16 img { object-position:48% center }
  .pages #p16 p { line-height:1.55 }
  .pages :is(#p4,#p9) p { line-height:1.48 }
  #sommaire { columns:2; column-gap:32px }
}
@media screen and (max-width:835px) {
  .pages .page .footnote { font-size:11px }
  .pages #p7 #sommier { height:45.5vw; mask-position:50% 69% }
  .pages #p11 #craie { height:33.4vw }
  .pages #p15 #voyage { height:31vw }
  .pages #p11 #craie, .pages #p8 #maison { mask-position:50% 68% }
  .pages #p3 #cour, .pages #p5 #suite-5 { height:33.4vw }
  .pages #p5 #suite-5 img { object-position:50% 0% }
  .pages #p18 table { table-layout:auto; font-size:14px }
  .pages #p18 table td { padding:.35em; line-height:1.2; hyphens:none }
  .pages #p18 table :is(td,th):first-child { width:23%; white-space:nowrap }
  .pages #p18 table :is(td,th):last-child { width:14% }
  .pages .page .wide.panorama[class*="imageMaskEdge"] { height:28vw }
}
</style>

{{frontCover}}

<img src="0.webp" alt="Le regard baissé, tu dessines à la craie jaune la poupée d’Iva dans ses grands souliers. Par la fenêtre, on aperçoit le canal." style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-1">

<h1 style="font-size:min(10vw,2.2cm);line-height:1;margin:0;-webkit-text-stroke:min(.7vw,5px) #11262a">Le bout de craie</h1>

<h2 style="font-size:min(6vw,.88cm);line-height:1.15;margin:0;-webkit-text-stroke:min(.55vw,4px) #11262a">Carnet d’Eltabbar</h2>

<div style="height:min(84vw,680px)"></div>

<div class="pageNumber" style="display:none"></div>

\page

<div class="wide imageMaskEdge3" style="--art:578px;--focus:30%"><img src="ville.webp" alt="La forteresse Eltab au-dessus des toits de la capitale."></div>

<h1>Sommaire</h1>

{{wide
<div id="sommaire" style="font-size:1.2em"><a href="#p3"><span>La cour des Trois-Auges</span><span>3</span></a>
<a href="#p4"><span>Les deux cuivres</span><span>4</span></a>
<a href="#p5"><span>La Patiente</span><span>5</span></a>
<a href="#p6"><span>Le prix d’une place</span><span>6</span></a>
<a href="#p7"><span>Le lit des Savel</span><span>7</span></a>
<a href="#p8"><span>La maison à l’oreille fendue</span><span>8</span></a>
<a href="#p9"><span>La rentrée</span><span>9</span></a>
<a href="#p10"><span>La leçon de botanique</span><span>10</span></a>
<a href="#p11"><span>Le bout de craie</span><span>11</span></a>
<a href="#p12"><span>La dernière chandelle</span><span>12</span></a>
<a href="#p13"><span>Toutes les vacances</span><span>13</span></a>
<a href="#p14"><span>Le double fond</span><span>14</span></a>
<a href="#p15"><span>De l’autre côté du lac</span><span>15</span></a>
<a href="#p16"><span>Le puits</span><span>16</span></a>
<a href="#p17"><span>Le dernier paquet</span><span>17</span></a>
<a href="#p18"><span>Les personnages</span><span>18</span></a>
<a href="#p19"><span>Les lieux</span><span>19</span></a></div>
}}

\page

<div id="cour" class="wide panorama imageMaskEdge1" style="--art:286px;--focus:50%"><img src="1.webp" alt="Dans la cour du lavoir, Eni, Boro et toi faites la course avec vos bateaux en coques de noix."></div>

{{wide
##### Quartier des canaux · Les étés de ton enfance
}}

# La cour des Trois-Auges

Quand il pleut sur Eltabbar, le toit de tes parents fuit. Ton père pose une tasse au milieu de la table. À force, tu connais le bruit des gouttes. Même dans le noir, tu sais quand la tasse est presque pleine.

Tu as grandi au-dessus du lavoir, dans les deux pièces où vivent tes parents. Vous êtes tous les trois des goliaths de la terre. Tu as les grandes taches couleur de craie de ton père. Sur ta peau brune et rosée, elles descendent de ton crâne chauve jusqu’au cou. Chez ta mère, de fines lignes ocre ondulent des tempes à la nuque.

Tes parents tiennent un petit atelier près du bazar. Sur l’enseigne, on lit « La Reliure ». Ton père, Varek, recoud les pages. Ta mère, Dorna, pose les couvertures et tient les comptes. Les scribes du quartier leur confient leurs registres. Les étudiants passent aussi, surtout avant les examens. La boutique vous fait vivre, mais une année à la Tour de l’Arcane coûte bien trop cher pour vous.

En bas, derrière les auges, tu jouais aux écluses avec Eni et Boro. Eni faisait les bateaux avec des coques de noix. Boro, dont la mère cuisait le pain de la cour, apportait de la pâte pour boucher les trous de vos barrages. Toi, tu soulevais une extrémité de l’auge cassée. À ton signal, toute une flotte prenait le large.

Un jour, l’eau a emporté la clef du lavoir. Vous l’avez cherchée à six mains dans la vase. C’est Eni qui l’a trouvée. Elle a serré la clef dans son poing. « Si vous la voulez, il faudra payer ! »

<p class="replique">— Avec quoi ? a demandé Boro.</p>

<p class="replique">— Du pain chaud.</p>

<p class="replique">— C’est toujours moi qui paie, alors !</p>

Eni travaille aujourd’hui sur un bac. Quand elle te voit sur le quai, elle tend encore la main. Si tu as du pain, elle en casse la moitié pour Boro.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>

\page

<div id="boutique" class="wide bas panorama imageMaskEdge3" style="--art:286px;--focus:50%"><img src="2.webp" alt="Teren te paie pour avoir trié les bouts de chandelle."></div>

{{wide
##### À sept ans · La boutique de Teren
}}

# Les deux cuivres

Le matin de tes sept ans, tu as attendu que Varek ait fini de lacer ses bottes. Dès qu’il était debout, il fallait presque courir pour lui parler.

<p class="replique">— Papa, tu pourrais me donner un petit boulot ? Un vrai. Boro, sa mère le paie pour porter le pain.</p>

<p class="replique">— Tu veux travailler aujourd’hui ? Même avec la tarte aux prunes que ta mère a mise au four ?</p>

Tu lui as demandé combien de temps une tarte mettait à cuire. Il a regardé Dorna. Elle riait déjà. Une heure plus tard, Varek t’a emmené chez ton oncle Teren. C’est le frère de ta mère. Il fabrique et vend des chandelles. Pour ton premier matin, ton oncle t’a donné une caisse de bouts de bougie à trier par couleur. À midi tu avais gagné deux cuivres et tu sentais assez fort le suif pour que Boro te demande si on pouvait t’allumer.

À la fin d’une livraison, il y avait toujours quelque chose à ranger.

Bientôt tu as fait la tournée des deux boutiques. Dans ton panier, Dorna mettait les livres réparés pour les scribes et les étudiants. Par-dessus, Teren posait ses chandelles roulées dans un linge. S’il faisait chaud, tu commençais par les bougies. Une fois, une bougie avait fondu sur le livre d’un étudiant. Tu avais passé la soirée à enlever la cire.

Teren connaissait les gens par leurs commandes. Les mèches les plus fines allaient à une femme qui brodait tard pour finir un trousseau. Il lui glissait les fins de bobine au fond du sac. Un jour de gel, il a porté lui-même la commande d’un batelier qui lui devait trois mois d’argent. « Sa femme vient de rentrer avec un petit, t’a-t-il dit. Ils auront besoin de lumière cette nuit. »

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>

\page

<div id="suite-5" class="wide panorama imageMaskEdge5" style="--art:280px;--focus:0%"><img src="3.webp" alt="Derrière la porte de la salle de pesée, tu retiens un sourire en écoutant les deux associés."></div>

{{wide
##### Eltabbar · Les tournées de Teren
}}

# La Patiente

Un soir, chez un client, deux hommes parlaient dans la pièce où l’on pesait les marchandises. Tu attendais derrière la porte qu’on signe ton reçu. En rentrant, tu as répété à Teren la dispute qui te faisait encore rire. Un patron avait appelé sa nouvelle barque <i>La Patiente</i> et son associé menaçait déjà de la rebaptiser <i>On attend toujours</i>.

<p class="replique">— Attends. Lequel des deux a dit qu’elle partait jeudi ?</p>

<p class="replique">— Celui qui tousse. L’autre a dit que ça lui laissait deux jours.</p>

<p class="replique">— Jeudi ? Merci, je croyais qu’elle partait demain.</p>

La fois suivante, c’est lui qui t’a demandé de rester un peu derrière la porte. Cela revenait de temps en temps, entre deux courses ordinaires. Tu écoutais discrètement, puis tu lui rapportais tout, même les phrases dont tu ne comprenais pas un mot. Il suspendait ses comptes pour t’écouter. À la maison, quand tu racontais ta journée, ton père te demandait surtout si ton oncle pensait à te faire manger.

En grandissant, tu as appris à lire sur les factures de Teren. À la boutique de tes parents, tu t’es mis à réparer les livres. Un jour, Dorna t’a donné le cahier de prières d’un vieux scribe. Plusieurs pages se détachaient. Ta mère t’a montré comment recoudre la première, puis elle t’a laissé finir. Quand le scribe est revenu, c’est toi qui lui as rendu son cahier.

Un soir, tu aidais Teren à fermer sa boutique. Un courant d’air a soufflé la dernière bougie. Tu as tendu la main vers la mèche et elle s’est rallumée.

<p class="replique">— C’est toi qui as fait ça ? a demandé ton oncle.</p>

<p class="replique">— Je crois.</p>

<p class="replique">— Attends. Essaie encore.</p>

Teren a soufflé la bougie. Cette fois, il vous a fallu une heure pour la rallumer. Quand la flamme a enfin pris, ton oncle a crié de joie. Le voisin a cogné au mur.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>

\page

<div id="ecolage" class="wide panorama imageMaskEdge2" style="--art:250px;--focus:50%"><img src="4.webp" alt="Près du bac, Teren te tend le billet."></div>

{{wide
##### Il y a un an · La veille du vol
}}

# Le prix d’une place

Cette fois-là, tu écoutais à ta propre porte. Tu montais te coucher avec une cruche d’eau. Sur le palier, tu as entendu Teren prononcer ton nom et tu t’es arrêté, la joue contre le bois.

<p class="replique">— Varek, je peux le faire entrer à la Tour de l’Arcane.</p>

<p class="replique">— À l’école de magie ?</p>

<p class="replique">— Oui. Les services qu’il rend depuis toutes ces années, ça peut compter.</p>

<p class="replique">— Tu as vu les frais ? Même en travaillant tous les jours jusqu’à l’hiver, je paierais à peine ses livres.</p>

Tu as entendu ton père se lever. Sa voix était tout près de la porte.

<p class="replique">— Et d’où tu sors ça, Teren ?</p>

<p class="replique">— Demande-lui déjà s’il a envie d’y aller.</p>

Tu as entendu ta mère poser ses ciseaux. « Moi, je veux bien qu’il essaie, a dit Dorna. Parle-lui demain. » Tu as attendu qu’ils changent de sujet avant d’entrer.

Le lendemain, Teren est venu te chercher avant l’ouverture de la boutique. Il portait sa bonne veste brune, celle dont il ne ferme que le bouton du milieu. Vous avez attendu le bac devant un étal de livres. L’été précédent, à cette même place, tu avais vu un Mage Rouge descendre à quai. Un marchand avait tiré un tabouret à l’ombre pour lui. Quand le mage avait donné son avis sur une affaire du bazar, jusqu’aux porteurs s’étaient tus pour l’écouter. Tu te rappelais avoir cherché des yeux ton père. Il attendait toujours, un paquet sous le bras, qu’on veuille bien lui signer son reçu.

<p class="replique">— Et toi, tu voudrais apprendre la magie ? a demandé Teren.</p>

<p class="replique">— Qui ne le voudrait pas ? Tu as vu les gens au bazar ? Quand un mage parle, tout le monde l’écoute. Moi aussi, j’aimerais qu’on me demande mon avis un jour.</p>

<p class="replique">— Alors lis ça, a dit ton oncle.</p>

Il t’a tendu un billet plié. À l’intérieur, il était question d’une épée.

<p class="replique">— Elle appartient à qui ?</p>

<p class="replique">— Aux Savel.</p>

<p class="replique">— Alors tu me demandes de la voler.</p>

Teren a pris le temps de reboutonner sa veste. Le fil s’est cassé. Il a mis le bouton dans sa poche.

<p class="replique">— Oui. Si tu la rapportes ce soir, tu auras ta place à la Tour. Si tu refuses, tu pourras toujours travailler avec moi. Mais écoute, je fais des livraisons à cette école depuis des années. C’est la première fois qu’on y propose une place à quelqu’un de chez nous.</p>

La cloche du bac a sonné. Teren t’a laissé prendre le premier bateau seul, avec le billet. Sur l’autre rive, l’impasse des Cuves donnait presque en face du débarcadère.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>

\page

<div id="sommier" class="wide bas imageMaskEdge4" style="--art:371px;--focus:0%"><img src="5.webp" alt="Sous le lit des Savel, tu découvres la lame enveloppée de tissu à la place d’une latte."></div>

{{wide
##### Quartier des canaux · Le jour du vol
}}

# Le lit des Savel

{{descriptive
Impasse des Cuves, porte verte. Chez les Savel, un vieil espadon soutient le lit près du poêle. Apporte-le ce soir à l’arrière-boutique de ton oncle. Prends une planche pour le remplacer.

Le Parafe
}}

Tu connaissais la porte. Lise Savel lavait les tabliers des bouchers. Elle conservait dans une boîte à sel les boutons perdus dans son baquet. Une fois par mois, on venait y chercher les siens. Dorna y avait retrouvé un fermoir de ton premier manteau. La fille de Lise s’appelle Iva. Petite, elle courait derrière ta bande pour récupérer les coques de noix écrasées. Quand tu es passé cet après-midi-là, Lise frottait son linge aux auges. Iva, assise sur le seuil, essayait de faire tenir une poupée debout dans ses souliers à elle. Elle t’a laissé entrer comme elle l’avait toujours fait.

Les Savel dormaient à trois dans ce lit. Tu t’es allongé par terre pour regarder dessous. Entre deux lattes, un vieux chiffon entourait une barre de fer qui soutenait le matelas. À une extrémité, tu as reconnu la garde rouillée de l’espadon.

Tu as soulevé le matelas et dégagé l’épée. À sa place, la latte de frêne que tu avais apportée s’est emboîtée avec un petit claquement sec. Tu as appuyé de tout ton poids dessus avant de rabattre la couverture. Iva était toujours sur le seuil. Elle t’a demandé de lui nouer un lacet. Tu l’as fait d’une main, l’autre serrée sur le paquet sous ton manteau.

À la nuit, tu as remis la lame enveloppée à un commis dans l’arrière-boutique de Teren. Il t’a donné un reçu et une invitation pour le lendemain matin. Dans la case réservée à l’expéditeur, le commis avait écrit « Maison Savel ». Tu as retourné le reçu. Tu avais déjà vu assez de factures de ton oncle pour savoir ce qui manquait. Personne n’avait payé les Savel.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>

\page

<div id="maison" class="wide imageMaskEdge1" style="--art:410px;--focus:0%"><img src="6.webp" alt="Le Potier, en robe écarlate, penche son crâne tatoué au-dessus du bassin."></div>

{{wide
##### Le lendemain matin · Rue des Cadrans, quartier des mages
}}

# La maison à l’oreille fendue

Un lièvre de terre cuite surmontait la porte du numéro six. Une de ses oreilles s’était fendue au four. À l’intérieur, une galerie vitrée entourait un bassin presque à sec. De petits poissons blancs se serraient à l’ombre de la dernière feuille de nénuphar. Le Mage Rouge avait retroussé les manches de sa robe écarlate. Quand il se penchait pour attraper un poisson avec sa tasse, tu voyais les tatouages de son crâne se refléter dans l’eau. Il déposait chaque poisson dans une soupière pleine d’eau.

Dans les salons du quartier des mages, tu marchais à petits pas. Tes bottes résonnaient sur le marbre.

<p class="replique">— Occupe-toi du dernier, veux-tu ? Mes doigts sont trop courts.</p>

Une fois le poisson dans l’eau, il t’a tendu un linge propre. Sur la table, à côté du pain entamé, il y avait l’épée des Savel. Tu as reconnu l’encoche que la vis du lit avait creusée dans la garde.

<p class="replique">— Appelle-moi le Potier, a dit le mage. Pour tes missions, continue d’écrire au Parafe.</p>

<p class="replique">— C’est vous qui vouliez cette épée ?</p>

<p class="replique">— Oui. Elle est à toi maintenant.</p>

<p class="replique">— Pourquoi me l’avoir fait apporter, alors ?</p>

Il a retiré un brin de filasse collé à la garde. Son pouce a laissé une empreinte humide sur le fer.

<p class="replique">— J’avais besoin de l’examiner. Tu as fait ta part. Ton inscription à la Tour est payée. Quand le Parafe te confiera une mission, prends l’épée avec toi.</p>

Il t’a offert une tartine pour le chemin. Elle était encore chaude quand la porte s’est refermée. En passant devant la porte verte des Savel, tu as changé l’épée d’épaule. Tu avais une place à la Tour. Eux avaient toujours ta planche sous leur matelas.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>

\page

<div id="rentree" class="wide panorama bas imageMaskEdge3" style="--art:299px;--focus:50%"><img src="7.webp" alt="Varek cale ton pupitre dans la salle de classe."></div>

{{wide
##### Tour de l’Arcane · Premier trimestre
}}

# La rentrée

Le jour de la rentrée, Dorna avait élargi ta robe bleu nuit aux épaules. « Essaie de ne pas trop grandir avant l’été », t’avait-elle dit. Varek t’a accompagné jusqu’au quartier des apprentis. Il voulait voir la salle où tu travaillerais. À la porte, l’huissier lui a demandé ce qu’il venait réparer. Ton père a ouvert la bouche. C’est toi qui as répondu « Il vient avec moi ». Dans la salle déserte, il est resté un moment à ajuster une cale sous ton pupitre bancal. Ça, il savait le faire à la perfection.

Le Parafe a repris ses lettres au milieu du premier trimestre. Une course après les leçons, parfois deux mois entiers sans nouvelles. Tu savais désormais à qui remettre tes comptes rendus. Tu reconnais ses billets au toucher. Un bord dépasse toujours du pli. Il connaît tes heures de cours. Pour tes frais, il répond au sou près. Quand tu lui demandes pour qui tu travailles, il passe à autre chose. Tu ne lui connais ni visage ni voix.

À la Tour, tu partages une table avec Miren et Olek. La mère de Miren copie des livres. Le père d’Olek en achète par caisses entières. Miren se prépare aux examens en apprenant son cours aux autres. Olek saute le déjeuner pour suivre les répétitions de la petite chorale de l’école. Quand il revient, il trouve sur ses livres la moitié d’une galette. Miren et toi lui en gardez toujours un morceau. Olek fait encore semblant de croire que vos galettes apparaissent par magie.

Au premier exercice oral, Olek est resté debout devant le pupitre, bouche ouverte. Il connaissait la formule. Tu l’avais entendu la chanter dans l’escalier. Miren a battu doucement la mesure sur son genou, sous la table. Il a repris son souffle au quatrième temps et les mots sont venus. Depuis, lorsque Miren s’emballe en récitant ses leçons, Olek bat la même mesure, très lentement. Ça la fait rire au milieu des mots les plus savants.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>

\page

<div id="tour" class="wide panorama imageMaskEdge5" style="--art:320px;--focus:50%"><img src="8.webp" alt="Près du muguet, les arceaux d’or de la garde enserrent un joyau rouge sombre et opaque."></div>

{{wide
##### Tour de l’Arcane · Quelques mois plus tard
}}

# La leçon de botanique

Le jour où votre maîtresse a apporté un brin de muguet fané, tu portais l’espadon des Savel. La rouille, tombée par plaques, avait révélé une lame noire veinée de cramoisi et bordée d’épines. Là où la garde croisait la lame, de fins arceaux d’or formaient une cage autour d’un joyau opaque, rouge sombre. Tu reconnaissais toujours l’encoche laissée par le lit.

Tu connaissais bien le muguet. Chaque printemps, il en poussait derrière le lavoir. Le matin de ta rentrée, Eni t’en avait glissé un brin à la boutonnière pour te porter chance.

<p class="replique">— À la maison, on le dessine sur les cartes de vœux, a dit Olek.</p>

<p class="replique">— Moi aussi, j’en ai déjà dessiné, a dit Miren. Ma mère me laissait faire les petites cloches pendant qu’elle copiait le chapitre sur les poisons.</p>

<p class="replique">— Tire le volet à demi, t’a dit Miren. Regarde l’ombre.</p>

La tige était sèche et les fleurs étaient tombées. Pourtant, dans son ombre sur la table, tu voyais encore trois clochettes. La maîtresse vous avait parlé de ce signe la veille. Une fleur touchée par la magie des fées peut garder l’ombre de ses pétales. Tu as tourné ton épée vers la fenêtre. Dans l’ombre de la garde, les trois mêmes clochettes se balançaient.

<p class="replique">— Tu as trouvé ? a demandé Miren.</p>

<p class="replique">— Oui. Tu peux rouvrir.</p>

Olek a dessiné trois clochettes dans la marge de ses notes. Il dessine très mal. Tu as gardé la page.

Ce soir-là, en rentrant dans ta chambre du quartier des apprentis, tu as posé l’espadon près de la fenêtre. Tu as murmuré « Tu m’entends ? » et une clochette d’ombre a tourné sur sa tige. Tu as essayé de nouveau. Rien. Depuis, tu te demandes si quelqu’un a pu enfermer une fée dans cette lame. Tu gardes cette idée pour toi.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>

\page

<div id="craie" class="wide panorama imageMaskEdge2" style="--art:287px;--focus:50%"><img src="9.webp" alt="L’espadon apparaît dans ta main à La Reliure."></div>

{{wide
##### Eltabbar · Ces derniers jours
}}

# Le bout de craie

La première fois que l’épée est venue, tu étais à l’atelier de tes parents. Tu l’avais laissée sous clef dans le coffre de ta chambre. Ta mère voulait mesurer une toile de reliure et tu cherchais à tâtons, derrière toi, la longue règle de bois. Tu as pensé à la lame, de la même longueur. Tu as senti du métal froid dans ta main. Tu tenais ton épée. Dorna a levé les yeux.

<p class="replique">— Pour l’amour du ciel, prends au moins le côté qui ne coupe pas.</p>

Tu as recommencé de l’autre côté du canal, puis depuis le bac d’Eni, après avoir laissé l’épée à terre. Désormais, où que tu sois, il te suffit de l’appeler pour qu’elle paraisse à ton côté.

Ta dernière course te conduisait dans une réserve de craie. Le Parafe voulait connaître la marque inscrite sur un paquet. Tu devais attendre la livraison et la recopier. En attendant, tu as pris un bout de craie jaune. Tu as dessiné sur la face intérieure du volet une poupée dans des souliers trop grands. À voix basse, tu lui as dit « Un lacet double, cette fois. » Puis tu l’as effacée du revers de la manche. Dans ton compte rendu, tu n’as inscrit que la marque du ballot.

{{descriptive
Bien reçu. La prochaine fois, tiens la lame du côté de la fenêtre. J’ai entendu ce que tu disais à la poupée, mais ta manche m’a caché la marque du ballot. Au retour, tu as pris le bac jusqu’à la troisième écluse. C’est là que je t’aurais fait chercher si tu avais eu du retard.

Le Parafe
}}

Tu es retourné rue des Cadrans avec le billet. Le bassin était de nouveau plein. De petits poissons blancs nageaient entre les nénuphars.

<p class="replique">— Jusqu’où pouvez-vous me suivre ?</p>

<p class="replique">— Partout où la lame est avec toi, a dit le Potier. Pendant tes missions, nous voyons et entendons ce qui se passe autour d’elle.</p>

<p class="replique">— Qui ça, « nous » ?</p>

Le Potier a jeté une pincée de nourriture aux poissons. Tu as attendu qu’il se retourne.

<p class="replique">— Pour tes rapports, tu as déjà l’adresse du Parafe.</p>

Il s’est essuyé les doigts sur son tablier avant de te rendre ton billet.

<p class="replique">— L’épée répond quand tu l’appelles. De notre côté, on sait où tu es et comment se passent nos affaires. Ça me paraît juste.</p>

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>

\page

<div id="vacances" class="wide panorama imageMaskEdge4" style="--art:282px;--focus:50%"><img src="10.webp" alt="Miren et Olek regardent la chandelle du milieu s’allumer."></div>

{{wide
##### Tour de l’Arcane · Premier matin de vacances
}}

# La dernière chandelle

Voilà un an que tu portes la robe bleu nuit de la Tour. Ce matin, personne n’a sonné la cloche des cours. Tu trouves pourtant Miren et Olek dans la salle d’étude. Sur la table, Olek a disposé trois bouts de chandelle dans des coquetiers. Entre les trois, Miren a posé son cahier ouvert.

<p class="replique">— Celle du milieu, dit-elle. Et cette fois, essaie de me laisser mes notes.</p>

Hier, tu as noirci le coin de sa page en essayant d’allumer la mèche. Tu as passé la soirée à remplacer la page. On voit encore les deux points de fil blanc que tu as faits pour la recoudre.

Tu lèves la main. Le suif ramollit et la mèche se couche. À la boutique, Teren aurait attendu qu’elle refroidisse pour la redresser. Tu attends. À côté de toi, Olek attend aussi. Quand la mèche tient enfin, tu reprends le geste, plus petit. Une flamme droite éclaire les deux points de couture. De part et d’autre, les autres mèches sont encore blanches.

<p class="replique">— Tu vois, dit Miren en reprenant son cahier, je peux encore lire jusqu’au bout de la ligne.</p>

<p class="replique">— Heureusement, dit Olek. On allait manquer de cahiers bien avant de manquer de bougies.</p>

Vous partagez une galette assis sur la table. De retour dans ta chambre, tu trouves une petite lettre sur la commode. Le papier est plié bord à bord. Ça change des billets du Parafe. Tu reconnais l’écriture. Cet homme a déjà signé un de tes rapports. Il est deux rangs au-dessus de toi. Un jour, le Potier a parlé d’une lettre que cet homme attendait de Delraz, le zulkir de l’Enchantement. Tu te demandes encore ce qui les lie.

{{descriptive
Je dois une faveur à Yelena Voss. Je vous demande de la lui rendre à ma place.

Le 12 Mirtul au matin, présentez-vous chez elle à Pont-des-Aulnes. Découvrez ce qui trouble les alentours du village.

Si la magie est à l’œuvre, trouvez-en la source et rapportez-la intacte. Dame Voss n’a pas à le savoir.

Si vous trouvez quelque chose, livrez-le à l’atelier du Potier.

Cette mission ne concerne que vous. Si sa véritable nature est révélée, je la tiendrai pour un échec, avec toutes les conséquences que cela implique.
}}

Tu relis la dernière ligne. Sur ta manche bleue, il reste une petite trace de suie. Tu la frottes du pouce avant de replier la lettre.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>

\page

<div id="preparatifs" class="wide bas imageMaskEdge1" style="--art:353px;--focus:0%"><img src="11.webp" alt="Dorna et toi à La Reliure, la veille du départ."></div>

{{wide
##### La Reliure · 1er Mirtul
}}

# Toutes les vacances

Le 1er Mirtul, au dépôt des convois, tu demandes à un muletier combien de jours il faut pour gagner Pont-des-Aulnes à pied. Tu lui demandes si tu peux marcher avec ses mules jusqu’à Denzar. Il acquiesce, retourne un bordereau et te dessine le lac Thaylambar. Son doigt suit la rive ouest jusqu’à Keluthar.

<p class="replique">— Quatre jours jusque-là. Ensuite, on longe le lac par le nord et on coupe à travers les pâturages de Delhumide. Compte encore cinq jours jusqu’à Denzar. Là, tu prends la piste des mines.</p>

Tu notes les dates au dos du bordereau. Départ d’Eltabbar le 2 Mirtul à l’aube, Keluthar le 5 au soir, Denzar le 10. Le 11, tu auras toute la journée pour rejoindre la dernière halte au-dessus de la vallée. Le 12 au matin, il te restera une heure de descente jusqu’au pont.

Tu avais pensé dire à tes parents que tu passerais quelques jours à la Tour. Tu refais le compte. Rien que pour l’aller et le retour, tu seras absent près de trois semaines. Tu ne sais même pas combien de temps tu resteras au village.

À l’atelier de tes parents, « La Reliure », Dorna te demande si tu peux aider ton père demain. Il y a tout un lot de registres à livrer.

Tu pourrais leur dire où tu vas. Si tu ne rentrais pas, ton père saurait au moins auprès de qui se renseigner. Seulement, tu le connais. Dès ce soir, il irait trouver le muletier pour lui demander de veiller sur toi. Et le muletier lui demanderait ce qu’un apprenti de la Tour peut bien avoir à faire sur la route des mines.

<p class="replique">— Alors, je peux compter sur toi demain ?</p>

Tu regardes ton père mesurer le dos d’un registre. Il attend ta réponse, le pouce sur la règle.

<p class="replique">— Je vais devoir réviser du matin au soir pendant toutes les vacances. Je reste à la Tour.</p>

<p class="replique">— Tu rentreras quand même pour les repas ?</p>

<p class="replique">— Je mangerai là-bas.</p>

Dorna prend son crayon et raye ton nom sur la feuille des tournées. Tu lui demandes de te laisser le crayon. Sur une chute de carton, tu traces le contour du fond de ton sac et tu demandes à Varek de t’en découper deux exemplaires.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>

\page

<div id="depart" class="wide imageMaskEdge3" style="--art:270px;--focus:50%"><img src="12.webp" alt="La toile, le fil et les provisions de la route."></div>

{{wide
##### Eltabbar · Avant le départ pour Pont-des-Aulnes
}}

# Le double fond

Pendant qu’il les coupe, Dorna sort de son tiroir une enveloppe à ton nom. Chaque fois que tu avais cent cuivres de côté, elle te les changeait contre une pièce d’or. La première fois, tu avais recompté les dix piles de dix avant de la laisser en prendre une seule. Le jour de ta rentrée à la Tour, tu avais déjà cinq pièces d’or.

Cette année, tu as continué à recoudre des cahiers. À la Tour, les apprentis te les apportent surtout avant les examens. Pour douze cuivres, tu refais la couture et tu remets les feuillets dans l’ordre. Olek avait oublié de numéroter les pages de son cahier de botanique. Tu as dû lui faire chanter tout le cours pour savoir dans quel ordre allaient les feuillets.

Douze cahiers à douze cuivres t’ont rapporté une pièce d’or, quatre d’argent et quatre de cuivre. Avec les cinq pièces d’or mises de côté avant la rentrée, ça te fait six pièces d’or, quatre d’argent et quatre de cuivre d’économies.

Avant que tu partes, Dorna ajoute une pièce d’or pour tes repas à la Tour. Tu as déjà la main sur la poignée quand elle te rappelle.

<p class="replique">— Si tu finis tôt un soir, passe à la maison. On te gardera une assiette.</p>

Sur le seuil, tu fais le compte. Avec la pièce de ta mère et les deux pièces d’or jointes à la lettre pour les frais de route, tu arrives à neuf pièces d’or, quatre d’argent et quatre de cuivre. Tu mets de côté trois pièces d’argent pour le premier péage. C’est le tarif habituel. Si le percepteur demande davantage, tu paieras. Tu préfères garder pour toi ce que la lettre dit de Yelena Voss.

Au bazar, tu dépenses deux cuivres pour un pain et cinq pour une chute de toile cirée. De retour dans ta chambre, tu enveloppes la lettre dans la toile et tu glisses le pli entre les deux cartons. Tu les couds ensemble au fil poissé en laissant une petite boucle dans un coin. Il te suffit de tirer dessus pour soulever le double fond.

Avec la lettre, tu as reçu un bon pour onze rations de voyage. Tu les as retirées au dépôt des convois. Chaque paquet contient du biscuit, du mouton séché et une poignée d’abricots secs. Tu marques dix paquets à la craie, un pour chaque jour du 2 au 11 Mirtul. Tu ranges le dernier sous ta chemise de rechange, pour le cas où le convoi prendrait du retard.

Avant de te coucher, tu ranges l’espadon dans le coffre de ta chambre et tu tournes la clef. Tu gardes les sept cuivres dans ta poche pour le bac.

<strong>Au départ, tu as 9 pièces d’or, 3 pièces d’argent et 7 pièces de cuivre, poche et bourse comprises.</strong>

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>

\page

<div id="voyage" class="wide panorama imageMaskEdge5" style="--art:287px;--focus:50%"><img src="13.webp" alt="Au-delà des barges, les quartiers de Keluthar s’étagent sur la colline au-dessus des quais et des remparts."></div>

{{wide
##### Du 2 au 5 Mirtul · Le lac Thaylambar
}}

# De l’autre côté du lac

Au réveil, tu as déjà tes bottes aux pieds. Tu t’es relevé trois fois cette nuit pour voir si le jour pointait et la dernière fois, tu as gardé tes bottes.

Tu passes la sangle du fourreau sur ton épaule. Le fourreau vide te bat contre la hanche. Tu raccourcis la sangle de deux trous. L’espadon, lui, reste sous clef à la Tour. Quand tu en auras besoin, il te suffira de l’appeler.

Tu remplis ta gourde et tu emportes le pain pour le déjeuner. Tu donnes deux cuivres au passeur et tu traverses le quartier des Entrepôts au pas de course. Quand tu arrives au dépôt, le muletier est encore en train de déjeuner. Il te fait une place sur le banc. Tu t’assieds. Au bout d’un moment, il retient son bol des deux mains.

<p class="replique">— Tu veux bien arrêter de faire sauter mon bol ?</p>

C’est la première fois de ta vie que tu sors d’Eltabbar.

Tu connais la porte pour y avoir livré des chandelles au corps de garde. Jusqu’ici, tu faisais signer le reçu et tu reprenais le chemin du bazar. Ce matin, le garde te reconnaît, te salue et tu passes sous la voûte avec les mules. Tu souris encore bien après la dernière maison.

Dans les broussailles, le chemin monte un peu. À chaque tournant tu te retournes pour chercher la Tour de l’Arcane. Tu l’aperçois longtemps au-dessus des toits. Puis, pendant que tu aides à ramasser les oignons échappés d’un sac, Eltabbar disparaît.

Le lac Thaylambar, lui, est toujours là le lendemain. Et le surlendemain. Depuis les quais, tu t’étais souvent demandé ce qu’il y avait de l’autre côté. À présent tu aimerais bien savoir ce qu’il faut faire pour en voir le bout.

À ta gauche se dressent les falaises du Second Escarpement. Le muletier te montre une trouée dans les nuages. Tout en haut, tu distingues les sommets de Thaymount, le plateau où vit Szass Tam.

<p class="replique">— On peut monter par où ?</p>

<p class="replique">— Tu as une invitation ?</p>

<p class="replique">— Non.</p>

<p class="replique">— Alors on va longer le lac.</p>

Le 5 au soir, à Keluthar, tu descends au bord de l’eau. Loin au sud, une averse tombe en plein soleil. Tu essaies de deviner si elle passe au-dessus de chez toi. Tu espères que quelqu’un a pensé à mettre la tasse sur la table.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>

\page

<div id="suite-16" class="wide panorama bas imageMaskEdge2" style="--art:306px;--focus:50%"><img src="14.webp" alt="À la halte de midi, tu gardes un œil sur le puits."></div>

{{wide
##### Du 6 au 10 Mirtul · De Delhumide à Denzar
}}

# Le puits

Au premier poste fiscal de Delhumide, tu vois un marchand présenter une lettre cachetée. Le soldat la lit et lui fait signe de passer. Quand vient ton tour, il te demande si tu as quelque chose à lui montrer. Tu te rappelles les mots « Dame Voss n’a pas à le savoir ». Tu lui tends les trois pièces d’argent que tu avais préparées.

Dans les pâturages de Delhumide, tu prends l’habitude de marcher en tête. Tu aimes être le premier à découvrir ce qu’il y a derrière la prochaine colline. Un matin, tu repères une cour pavée, un puits et deux grands pans de mur qui donneraient de l’ombre à toute la caravane. Tu reviens en courant annoncer que tu as trouvé où déjeuner.

Le muletier demande au berger du coin si on peut y faire boire les bêtes.

<p class="replique">— Moi, j’y vais plus. La dernière fois, pendant que je remontais le seau, quelqu’un tirait à l’autre bout.</p>

Vous mangez en plein soleil. De ta place, tu vois très bien le puits. Tu le surveilles jusqu’au départ.

Le 10 Mirtul, tu arrives à Denzar, sur la rivière Gauros. Les muletiers déchargent les ballots de toile qui t’ont servi de dossier pendant les haltes. Tu les aides une dernière fois. Ton compagnon de route te présente à une femme qui monte le lendemain livrer du grain aux mines. Elle accepte que tu fasses un bout de chemin avec elle.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>

\page

<div id="suite-17" class="wide imageMaskEdge4" style="--art:459px;--focus:50%"><img src="pont-des-aulnes.webp" alt="À la suite des muletiers, tu découvres le pont de bois et la maison au toit rouge sur l’autre rive."></div>

{{wide
##### Les 11 et 12 Mirtul · Les marches de Gauros
}}

# Le dernier paquet

Le sentier se rétrécit à mesure que vous montez dans les contreforts des monts du Levant. Pour laisser passer les mules qui redescendent chargées de minerai, il faut parfois se ranger contre la roche. Quand tu t’arrêtes pour examiner une empreinte dans la boue, la femme te rappelle. Elle veut gagner le relais avant la nuit. Dans ces collines, les gnolls connaissent aussi les heures de passage des convois.

Au relais, le soir du 11, tu déplies le bordereau sur lequel le muletier t’avait dessiné le lac. Avec ton bout de craie, tu ajoutes le puits, les falaises et, au bord de l’eau, une toute petite silhouette au crâne rond, avec ta sacoche en bandoulière. Du doigt, tu refais le chemin en sens inverse jusqu’à Eltabbar. Tu souris. Tu as fait tout ça à pied.

« Je reste à la Tour. » Tu revois ta mère rayer ton nom de la feuille des tournées. Tu aurais aimé lui montrer le dessin. Tu le replies et le glisses au fond de ta sacoche.

Le 12 à l’aube, assis sur le banc du relais, tu ouvres ta dernière ration. À côté de toi, une cuillère tinte contre un bol. Tu poses la main sur ton genou.

Une heure de descente et tu arrives à Pont-des-Aulnes. Devant toi, les premiers muletiers de la journée font la queue au pont.

<strong>À l’entrée du village, avant le péage du pont, il te reste 9 pièces d’or et 5 pièces de cuivre.</strong>

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>

\page

{{wide
##### Repères · Du lavoir à la Tour
}}

<span id="lexique"></span>

# Lexique des noms et des lieux

{{wide
### Ton premier voyage

| Mirtul | Étape | Page |
|:---|:---|:---:|
| 1er | À La Reliure, tu annonces tes révisions. | [13](#p13) |
| 2 | Tu quittes Eltabbar avec les muletiers. | [15](#p15) |
| 5 | Tu longes le lac jusqu’à Keluthar. | [15](#p15) |
| 6 au 10 | Tu traverses Delhumide et rejoins Denzar. | [16](#p16) |
| 11 et 12 | Tu passes la nuit au relais et descends au pont. | [17](#p17) |
}}

### Les personnages

#### Boro

Ton ami d’enfance. Sa mère cuit le pain de la cour. Il apportait la pâte crue pour colmater vos écluses.

#### Delraz

Zulkir de l’Enchantement. L’homme qui t’envoie à Pont-des-Aulnes est en contact avec lui.

#### Dorna

Ta mère. À l’atelier, elle pose les couvertures et tient les comptes. Teren est son frère.

#### Eni

Ton amie d’enfance. Elle fabriquait des bateaux en coques de noix. Aujourd’hui, tu peux la croiser sur le bac où elle travaille.

#### Iva Savel

La fille de Lise. Le jour où tu as emporté l’épée, elle t’a demandé de lui nouer un lacet.

#### Lise Savel

Lavandière de l’impasse des Cuves et mère d’Iva. Chez les Savel, la vieille épée servait de traverse au lit familial.

#### Miren

Ta camarade de paillasse à la Tour, fille d’une copiste. Elle révise en expliquant les leçons aux autres. C’est elle qui t’a fait remarquer l’ombre du muguet.

\column

#### Olek

Ton camarade de paillasse. Il chante dans la chorale de la Tour et retient les formules en les mettant en musique.

#### Parafe (le)

La signature au bas de tes ordres de mission. Tu reconnais le pli de ses billets. Sa voix et son visage te sont inconnus.

#### Potier (le)

Le Mage Rouge de la rue des Cadrans. Il t’a rendu l’épée et t’a confirmé qu’elle permet à ceux qui t’emploient de te retrouver et de suivre tes missions.

#### Teren

Ton oncle, frère de Dorna et fabricant de chandelles. Il t’a donné ton premier travail, puis t’a proposé une place à la Tour en échange de l’épée des Savel.

#### Varek

Ton père. Il recoud les livres à la boutique familiale. C’est lui qui t’a conduit chez Teren quand tu lui as demandé ton premier travail.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>

\page

{{wide
##### Lexique · D’Eltabbar à Gauros
}}

# Les lieux

#### Boutique de Teren

La chandellerie où tu as appris à lire sur les factures de ton oncle. C’est dans l’arrière-boutique que tu as remis l’épée à un commis.

#### Cour des Trois-Auges

Ta cour d’enfance, dans le quartier des canaux. Ta famille habite les deux pièces au-dessus du lavoir.

#### Delhumide

La province de pâturages et de ruines que tu traverses au nord du lac.

#### Denzar

Village de Gauros où tu as quitté le convoi pour prendre la piste des mines.

#### Eltabbar

Capitale de Thay et ville où tu as grandi, entre le bazar où tu livrais les livres et les bancs de la Tour.

#### Gauros

Province minière des monts du Levant où se trouve Pont-des-Aulnes.

#### Impasse des Cuves

Ruelle du quartier des canaux, presque en face du débarcadère. La porte verte est celle des Savel.

#### Keluthar

Ta halte du 5 Mirtul, sur la rive nord-ouest du lac.

#### Lac Thaylambar

Le lac qui borde Eltabbar. Tu en as longé les rives ouest et nord.

\column

#### Maison à l’oreille fendue

La demeure du Potier, au 6, rue des Cadrans. Le lièvre de terre cuite au-dessus de la porte permet de la reconnaître.

#### Pont-des-Aulnes

Le village où tu dois retrouver Yelena Voss le 12 Mirtul au matin.

#### Quartier des apprentis

Tu y as ta chambre et tu y étudies à la Tour de l’Arcane.

#### Quartier des canaux

Ton quartier. On y trouve le lavoir des Trois-Auges, le bac d’Eni et la maison des Savel.

#### Quartier des mages

Le quartier où le Potier t’a reçu le lendemain du vol, chez lui, rue des Cadrans.

#### La Reliure

L’atelier de tes parents, près du bazar. Tu y as appris à réparer les livres que tu livrais avec les chandelles de Teren.

#### Réserve de craie

L’entrepôt où tu as dessiné une poupée sur un volet. Le Parafe t’en a reparlé alors que tu l’avais effacée.

#### Rue des Cadrans

La rue du Potier, dans le quartier des mages. Son bassin aux petits poissons blancs se trouve derrière le numéro six.

#### Thaymount

Plateau volcanique au-dessus du Second Escarpement, où vit Szass Tam.

#### Tour de l’Arcane

Ton école de magie à Eltabbar. Au cours de botanique, tu y as reconnu dans l’ombre de ta lame les signes de la magie féérique.

<div class="wide"></div>

<div><a class="footnote" href="#p2">Le bout de craie • Sommaire</a></div>
