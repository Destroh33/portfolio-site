import { useStore } from '@nanostores/react'
import { planetFramesAtom } from '../../stores/flybyLayout'
import { FLAGSHIPS } from '../../data/projects'
import ProjectPlanet from './ProjectPlanet'
import Staged from './Staged'
import type { PlanetStyle } from './planetSurface'

// A distinct THEMED look per project (modes in planetSurface.ts):
const STYLES: Record<string, PlanetStyle> = {
  'broken-peaces': { base: '#35322d', accent: '#ff7a1a', mode: 5, glow: '#ff8c42' }, // volcanic: dark rock + lava fractures
  'prime-weaver': { base: '#1a1032', accent: '#ff4ad0', mode: 6, glow: '#c86aff' }, // arcane ley-lines, flowing energy
  motomania: { base: '#2a1408', accent: '#ff9a3c', mode: 7, glow: '#ff8a2a' }, // hot racing world, orange speed streaks
  mkultra: { base: '#0b0f0c', accent: '#5dff8a', mode: 10, glow: '#3dff7a' }, // night-ops globe: topo contours, radar sweep, red target markers
  'ai-guide': { base: '#243a44', accent: '#8fe6d0', mode: 9, glow: '#7fd8f0' }, // mellow map/atlas, teal grid
}

const FALLBACK: PlanetStyle = { base: '#334', accent: '#88a', mode: 1, glow: '#99c' }

export const PLANET_STAGE_COUNT = FLAGSHIPS.length

export default function ProjectPlanets({ firstStage }: { firstStage: number }) {
  const frames = useStore(planetFramesAtom)
  const framesById = Object.fromEntries(frames.map((f) => [f.id, f]))

  return (
    <>
      {FLAGSHIPS.map((project, i) => {
        const frame = framesById[project.id]
        return (
          <Staged key={project.id} stage={firstStage + i}>
            {frame && <ProjectPlanet id={project.id} position={frame.position} style={STYLES[project.id] ?? FALLBACK} />}
          </Staged>
        )
      })}
    </>
  )
}
