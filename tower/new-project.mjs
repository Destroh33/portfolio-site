import { readdirSync, readFileSync, writeFileSync, existsSync } from 'node:fs'

const title = process.argv.slice(2).join(' ').trim()
if (!title) {
  console.log('Usage: npm run new-project "My Game"')
  process.exit(1)
}
const id = title.toLowerCase().replace(/&/g, ' and ').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')
const page = `projects/${id}.md`
const scene = `tower/dioramas/${id}.py`
if (existsSync(page)) {
  console.log(`${page} already exists.`)
  process.exit(1)
}
const orders = readdirSync('projects').filter((f) => f.endsWith('.md')).map((f) => +(readFileSync(`projects/${f}`, 'utf8').match(/^order:\s*(-?[\d.]+)/m)?.[1] ?? 0))
writeFileSync(page, `---
title: ${JSON.stringify(title)}
order: ${Math.min(...orders, 10) - 1}
role: "Engine, team size, award"
kind: game
show: true
background: "#7ab8ff"
text: "#10295f"
accent: "#d92f7c"
links: []
highlights: []
---

What it is, then what you made.
`)
if (!existsSync(scene)) writeFileSync(scene, readFileSync('tower/dioramas/_starter.py', 'utf8').replace("'NAME'", `'${title.toUpperCase().replace(/'/g, "\\'")}'`))
console.log(`
Made ${page}
Made ${scene}

The project is on the site already, on a "coming soon" floor.

Next:
  1. Write the text in ${page}
  2. Shape the floor in ${scene}
  3. npm run look ${id}       quick picture, saved to tower/looks/${id}.jpg
  4. npm run diorama ${id}    the real thing, takes a few minutes
`)
