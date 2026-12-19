import { readFileSync } from 'node:fs';
import { compile } from '@mdx-js/mdx';
import remarkMath from 'remark-math';
const f = process.argv[2];
try {
  await compile(readFileSync(f, 'utf8'), { remarkPlugins: [remarkMath] });
  console.log('OK');
} catch (e) {
  const dump = (x, depth) => { if (!x || depth > 3) return; console.log('  msg:', (x.message||'').slice(0,140), '| line:', x.position?.start?.line ?? x.line, 'col:', x.position?.start?.column ?? x.column, '| rule:', x.ruleId || x.source || ''); if (x.cause) dump(x.cause, depth+1); if (x.vfileData) console.log('  vfile'); };
  console.log('top:', e.constructor.name);
  dump(e, 0);
  if (e.stack) console.log(e.stack.split('\n').slice(1,4).join('\n'));
}
