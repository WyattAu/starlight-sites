import { readFileSync } from 'node:fs';
import { compile } from '@mdx-js/mdx';
import remarkMath from 'remark-math';
const f = process.argv[2];
const lines = readFileSync(f, 'utf8').split('\n');
const tryParse = async (text) => { try { await compile(text, { remarkPlugins: [remarkMath] }); return true; } catch { return false; } };
// binary search smallest failing prefix
let lo = 1, hi = lines.length;
if (await tryParse(lines.join('\n'))) { console.log('whole file parses?!'); process.exit(0); }
while (lo < hi) {
  const mid = Math.floor((lo + hi) / 2);
  if (await tryParse(lines.slice(0, mid).join('\n'))) lo = mid + 1; else hi = mid;
}
console.log('first failing prefix ends at line', lo);
console.log('lines', Math.max(1, lo - 3), '-', lo + 1, ':');
console.log(lines.slice(Math.max(0, lo - 4), lo + 1).map((l, i) => `${Math.max(1, lo - 3) + i}: ${l}`).join('\n'));
