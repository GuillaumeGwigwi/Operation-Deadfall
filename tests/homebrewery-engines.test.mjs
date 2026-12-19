import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {test} from 'node:test';
import {fileURLToPath} from 'node:url';

const script = fileURLToPath(new URL('../tools/homebrewery/render_preludes.mjs', import.meta.url));

function render(engine) {
  return spawnSync(process.execPath, [script, '--stdout', '--engine', engine], {encoding: 'utf8'});
}

for (const [engine, version] of [['classic', '1.0.1'], ['official', '1.0.3']]) {
  test(engine, () => {
    const result = render(engine);
    assert.equal(result.status, 0, result.stderr);
    const {renderer, specs} = JSON.parse(result.stdout);
    assert.equal(renderer, 'Homebrewery V3 — marked-hbfm ' + version);
    assert.deepEqual(specs.map(spec => spec.id), ['cavernes', 'alaor']);
    for (const {html} of specs) {
      assert.match(html, /<h1 id="/);
      assert.match(html, /class="block descriptive"/);
      assert.match(html, /class="block wide"/);
      assert.doesNotMatch(html, /\{\{(?:note|descriptive|wide)\b/);
    }
  });
}

test('moteur inconnu refusé sans repli silencieux', () => {
  const result = render('inconnu');
  assert.notEqual(result.status, 0);
  assert.match(result.stderr, /classic ou official/);
});
