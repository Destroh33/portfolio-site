import { getFloors, games, ME } from '../site'

export async function GET() {
  const floors = await getFloors()
  const lines = [
    `# ${ME.name}`,
    '',
    ME.description,
    '',
    '## Links',
    ...ME.links.map((l) => `- ${l.label}: ${new URL(l.url, 'https://krishna-tholudur.vercel.app')}`),
    '',
    '## Projects',
    ...floors.flatMap((f) => [`### ${f.title}`, f.role, (f.entry.body ?? '').trim(), ...f.highlights.map((h) => `- ${h}`), ...f.links.map((l) => `- ${l.label}: ${l.url}`), '']),
    '## Games on itch.io',
    ...games.map((g) => `- ${g.title} (${g.genre})${'award' in g ? `, ${g.award}` : ''}: ${g.url}`),
  ]
  return new Response(lines.join('\n'), { headers: { 'Content-Type': 'text/plain; charset=utf-8' } })
}
