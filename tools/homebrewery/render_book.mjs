// Un processus par moteur. Le manuscrit est fourni sur l’entrée standard.
import fs from 'node:fs';
import {hbfm, renderer} from './engine.mjs';

const md = fs.readFileSync(0, 'utf8').replaceAll('\r\n', '\n');
const pages = md.split(/^[ \t]*\\page[ \t]*$/m).map((page, index) => {
  if (!page.trim()) throw Error('Page vide ' + (index + 1));
  const errors = hbfm.validate(page);
  if (errors.length) throw Error('Page ' + (index + 1) + ' ' + JSON.stringify(errors));
  return page.split(/^[ \t]*\\column[ \t]*$/m)
    .map(column => hbfm.render(column.trim()))
    .join('<div class="column-break"></div>');
});
process.stdout.write(JSON.stringify({renderer, pages}));
