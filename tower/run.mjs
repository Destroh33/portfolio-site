import { spawnSync } from 'node:child_process'
import { existsSync } from 'node:fs'
import { join } from 'node:path'

const win = process.platform === 'win32'
const venv = join('tower', '.venv')
const python = join(venv, win ? 'Scripts/python.exe' : 'bin/python')
const run = (cmd, args) => spawnSync(cmd, args, { stdio: 'inherit' }).status === 0

if (!existsSync(python)) {
  console.log('First run: setting up Blender for Python (about 500 MB, once).')
  const options = win ? [['py', ['-3.13']], ['python3.13', []], ['python', []]] : [['python3.13', []], ['python3', []]]
  const found = options.find(([c, a]) => spawnSync(c, [...a, '-c', 'import sys; sys.exit(sys.version_info[:2] != (3, 13))']).status === 0)
  if (!found) {
    console.log(`\nThis needs Python 3.13. ${win ? 'Install it with:\n  winget install Python.Python.3.13\nthen open a new terminal and run this again.' : 'Install it and run this again.'}`)
    process.exit(1)
  }
  if (!run(found[0], [...found[1], '-m', 'venv', venv]) || !run(python, ['-m', 'pip', 'install', '-r', 'tower/requirements.txt'])) process.exit(1)
}
process.exit(run(python, ['tower/build.py', ...process.argv.slice(2)]) ? 0 : 1)
