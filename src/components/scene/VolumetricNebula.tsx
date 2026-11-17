import { useMemo, useRef } from 'react'
import { useFrame, useLoader } from '@react-three/fiber'
import * as THREE from 'three'
import { WORLD_SCALE, PATH_POINTS } from '../../stores/flybyLayout'
import { reducedMotionAtom } from '../../stores/device'
import { useStore } from '@nanostores/react'

// Nebula as large FIXED-in-world-space inside-out textured spheres (three
// layers). Cloud textures are pre-baked by scripts/bake-nebula.mjs into
// public/textures (multi-octave value-noise → wispy clouds → per-layer
// palette). Layers slowly counter-rotate on tilted axes and "breathe" (opacity
// oscillates), so the combined shape continuously morphs. Because the spheres are anchored to the world
// (NOT following the camera), flying past the gas gives true parallax.

// World center of the path so the fixed spheres surround the whole journey.
function worldCenter(): THREE.Vector3 {
  const pts = Object.values(PATH_POINTS)
  const c = new THREE.Vector3()
  for (const p of pts) c.add(new THREE.Vector3(...p))
  return c.divideScalar(pts.length)
}

interface LayerSpec {
  seed: number
  baseOpacity: number
  breatheAmp: number
  breatheSpeed: number
  rotAxis: THREE.Vector3
  rotSpeed: number
  tilt: [number, number, number]
  radiusMul: number
}

const NEBULA_URLS = ['/textures/nebula-0.webp', '/textures/nebula-1.webp', '/textures/nebula-2.webp']

const LAYERS: LayerSpec[] = [
  {
    seed: 12345,
    baseOpacity: 0.8,
    breatheAmp: 0.15,
    breatheSpeed: 0.05,
    rotAxis: new THREE.Vector3(0, 1, 0),
    rotSpeed: 0.0035,
    tilt: [0.1, 0, 0.05],
    radiusMul: 1.0,
  },
  {
    seed: 67890,
    baseOpacity: 0.7,
    breatheAmp: 0.18,
    breatheSpeed: 0.034,
    rotAxis: new THREE.Vector3(0.3, 1, 0).normalize(),
    rotSpeed: -0.0022,
    tilt: [0.5, 1.4, 0.2],
    radiusMul: 0.92,
  },
  {
    seed: 24680,
    baseOpacity: 0.65,
    breatheAmp: 0.2,
    breatheSpeed: 0.021,
    rotAxis: new THREE.Vector3(-0.2, 1, 0.25).normalize(),
    rotSpeed: 0.0016,
    tilt: [-0.4, 2.6, -0.15],
    radiusMul: 0.85,
  },
]

export default function VolumetricNebula() {
  const meshRefs = useRef<(THREE.Mesh | null)[]>([])
  const matRefs = useRef<(THREE.MeshBasicMaterial | null)[]>([])
  const reduced = useStore(reducedMotionAtom)

  const loaded = useLoader(THREE.TextureLoader, NEBULA_URLS)
  const textures = useMemo(() => {
    for (const tex of loaded) {
      tex.wrapS = THREE.RepeatWrapping
      tex.wrapT = THREE.ClampToEdgeWrapping
      tex.colorSpace = THREE.SRGBColorSpace
      tex.needsUpdate = true
    }
    return loaded
  }, [loaded])
  const center = useMemo(worldCenter, [])

  // Big enough that the camera stays inside the spheres for the whole journey
  // (world extents ~±8000 around center), comfortably inside far=60000.
  const radius = 30000 * (WORLD_SCALE / 10)

  useFrame(({ clock }, delta) => {
    const t = clock.getElapsedTime()
    LAYERS.forEach((spec, i) => {
      const mesh = meshRefs.current[i]
      const mat = matRefs.current[i]
      if (mesh && !reduced) {
        mesh.rotateOnAxis(spec.rotAxis, spec.rotSpeed * delta)
      }
      if (mat) {
        const breathe = reduced ? 0 : Math.sin(t * spec.breatheSpeed * Math.PI * 2 + i * 2.1) * spec.breatheAmp
        mat.opacity = spec.baseOpacity + breathe
      }
    })
  })

  return (
    <group position={center}>
      {LAYERS.map((spec, i) => (
        <mesh
          key={spec.seed}
          ref={(el) => (meshRefs.current[i] = el)}
          rotation={spec.tilt}
          renderOrder={-20 + i}
          frustumCulled={false}
        >
          <sphereGeometry args={[radius * spec.radiusMul, 48, 32]} />
          <meshBasicMaterial
            ref={(el) => (matRefs.current[i] = el)}
            map={textures[i]}
            side={THREE.BackSide}
            transparent
            opacity={spec.baseOpacity}
            depthWrite={false}
            blending={THREE.AdditiveBlending}
          />
        </mesh>
      ))}
    </group>
  )
}
