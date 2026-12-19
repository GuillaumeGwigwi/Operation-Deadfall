// Each version registers extensions on Marked. Load only one per process.
import {parseArgs} from 'node:util';

const {values} = parseArgs({
  options: {engine: {type: 'string'}, stdout: {type: 'boolean'}},
});
export const engine = values.engine ?? process.env.HOMEBREWERY_ENGINE ?? 'classic';
export const toStdout = values.stdout;
if (!['classic', 'official'].includes(engine)) {
  throw new Error('Moteur Homebrewery attendu : classic ou official');
}
const official = engine === 'official';
export const {hbfm} = official
  ? await import('marked-hbfm-official')
  : await import('marked-hbfm/src/index.js');
export const renderer = 'Homebrewery V3 — marked-hbfm ' + (official ? '1.0.3' : '1.0.1');
