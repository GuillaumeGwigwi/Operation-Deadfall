import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const shop = JSON.parse(readFileSync(new URL('../table_imports/cavernes-du-chaos/boutiques/reserve-yelena-voss.json', import.meta.url), 'utf8'));

test('La Réserve de Yelena, catalogue et prix de départ à Pont-des-Aulnes', () => {
  assert.equal(shop.version, 1);
  assert.equal(shop.suivi, true);
  assert.equal(shop.personnel[0].nom, 'Yelena Voss');
  assert.match(shop.personnel[0].portrait, /^data:image\/webp;base64,UklGR/);
  assert.deepEqual(shop.articles.map(a => [a.nom, a.prix.po, a.stock]), [
    ['Potion de soins', 50, 6],
    ['Potion de soins supérieurs', 150, 2],
    ['Antidote', 25, 3],
    ['Potion d’escalade', 50, 2],
    ['Potion de vision nocturne', 50, 3],
    ['Potion de résistance au feu', 100, 1],
    ['Potion de pas feutrés', 45, 2],
  ]);
});

test('Soins par référence et cinq recettes sans les notes du MJ', () => {
  const [soins, superieurs, ...custom] = shop.articles;
  assert.equal(soins.objet, undefined);
  assert.equal(superieurs.objet, undefined);
  for (const { objet } of custom) {
    assert.equal(objet.cat, 'potion');
    assert.deepEqual(objet.charges, {max:1, rech:'aucune'});
    assert.doesNotMatch(JSON.stringify(objet), /Vinx|récompense|négociation|notes/i);
  }
  assert.deepEqual(custom.map(a => a.objet.consommable), [
    {type:'poison', minutes:60},
    {type:'escalade', minutes:60},
    {type:'vision', metres:18, minutes:480},
    {type:'resistance', degats:'feu', minutes:60},
    {type:'competence', competence:'Discrétion', minutes:10},
  ]);
});
