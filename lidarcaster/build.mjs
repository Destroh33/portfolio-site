import { cpSync, mkdtempSync, readdirSync, readFileSync, writeFileSync } from 'node:fs'
import { execSync } from 'node:child_process'
import { join, resolve } from 'node:path'
import { tmpdir } from 'node:os'

const from = process.argv[2]
if (!from) {
  console.log('Usage: node lidarcaster/build.mjs path/to/Lidarcaster')
  process.exit(1)
}
const work = mkdtempSync(join(tmpdir(), 'lidarcaster-'))
cpSync(from, work, { recursive: true, filter: (f) => !/node_modules|\.git$|_to_delete/.test(f) })
for (const f of ['index.html', 'touch.js']) cpSync(join('lidarcaster', f), join(work, f))
for (const f of readdirSync(work).filter((f) => f.endsWith('.js'))) {
  const code = readFileSync(join(work, f), 'utf8')
  writeFileSync(join(work, f), code.replace(/(['`])\/models\//g, 'import.meta.env.BASE_URL + $1models/'))
}
execSync('npm install', { cwd: work, stdio: 'inherit' })
execSync(`npx vite build --base=/lidarcaster/ --emptyOutDir --outDir "${resolve('public/lidarcaster')}"`, { cwd: work, stdio: 'inherit' })
