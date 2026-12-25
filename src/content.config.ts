import { defineCollection } from 'astro:content'
import { glob } from 'astro/loaders'
import { z } from 'astro/zod'

const projects = defineCollection({
  loader: glob({ pattern: '*.md', base: './projects' }),
  schema: z.object({
    title: z.string(),
    order: z.number(),
    role: z.string().default(''),
    kind: z.enum(['game', 'app', 'research']).default('game'),
    show: z.boolean().default(true),
    background: z.string().default('#ffcf33'),
    text: z.string().default('#1c1657'),
    accent: z.string().default('#d8321f'),
    air: z.enum(['dust', 'embers', 'stars', 'leaves', 'bubbles', 'none']).default('dust'),
    diorama: z.string().optional(),
    video: z.string().optional(),
    links: z.array(z.object({ label: z.string(), url: z.string() })).default([]),
    highlights: z.array(z.string()).default([]),
  }),
})

export const collections = { projects }
