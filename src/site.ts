import { getCollection } from 'astro:content'
import { existsSync } from 'node:fs'
import games from '../projects/games.json'

export const ME = {
  name: 'Krishna Tholudur',
  email: 'krishna.tholudur@gmail.com',
  description: 'Krishna Tholudur is a CS student at UCLA who makes games, VR and other weird interactive software.',
  links: [
    { label: 'Resume', url: '/images/Krishna_Tholudur_Resume.pdf' },
    { label: 'GitHub', url: 'https://github.com/Destroh33' },
    { label: 'LinkedIn', url: 'https://www.linkedin.com/in/krishna-tholudur-5b90a5330/' },
    { label: 'itch.io', url: 'https://destroh3.itch.io/' },
  ],
}

export { games }
export const readable = (hex: string) => {
  const [r, g, b] = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)
  return 0.299 * r + 0.587 * g + 0.114 * b > 0.58 ? '#1c1022' : '#ffffff'
}

const baked = (name: string) => existsSync(`public/tower/${name}.json`)

export async function getFloors() {
  const all = (await getCollection('projects', (p) => p.data.show)).sort((a, b) => a.data.order - b.data.order)
  return all.map((entry, i) => {
    const want = entry.data.diorama ?? entry.id
    return { entry, id: entry.id, ...entry.data, model: baked(want) ? want : 'coming-soon', number: String(i + 1) }
  })
}
