import { readFileSync } from 'node:fs';
import { compile } from '@mdx-js/mdx';


import remarkMath from 'remark-math';
const files = process.argv.slice(2);
for (const f of files) {
  try {
    await compile(readFileSync(f, 'utf8'), { remarkPlugins: [remarkMath], rehypePlugins: [] });
    console.log('OK   ', f);
  } catch (e) {
    console.log('FAIL ', f, '|', (e.message || '').slice(0, 120), '| line', e.position?.start?.line, 'col', e.position?.start?.column);
  }
}
