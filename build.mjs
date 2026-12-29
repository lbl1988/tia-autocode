import { copyFileSync, mkdirSync, readdirSync, rmSync, readFileSync } from 'node:fs';
import { dirname, extname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

process.chdir(dirname(fileURLToPath(import.meta.url)));
const output = 'dist';
rmSync(output, { recursive: true, force: true });
function publish(source, target = '') {
  for (const entry of readdirSync(source, { withFileTypes: true })) {
    const file = join(source, entry.name);
    const dest = join(target, entry.name);
    if (entry.isDirectory()) publish(file, dest);
    if (entry.isFile() && /\.(html|css|js|svg|png|webp|ico|jpg|csv|md|scl)$/i.test(extname(file))) {
      copy(dest, file);
    }
  }
}
function copy(dest, file = dest) {
  const path = join(output, dest);
  mkdirSync(dirname(path), { recursive: true });
  copyFileSync(file, path);
}
// The Python package, example credentials and private project files are not public assets.
publish('web');
if (!readFileSync(join(output,'index.html'),'utf8').includes('</html>')) throw new Error('Missing home page');
console.log('Static site ready in dist/');
