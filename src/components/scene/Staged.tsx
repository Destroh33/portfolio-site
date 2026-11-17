import { useEffect, useRef, useState, type ReactNode } from 'react'
import { useThree } from '@react-three/fiber'
import { useStore } from '@nanostores/react'
import * as THREE from 'three'
import { completeSceneStage, sceneStageAtom } from '../../stores/sceneReady'

export default function Staged({ stage, children }: { stage: number; children: ReactNode }) {
  const current = useStore(sceneStageAtom)
  const mounted = current >= stage
  const [shown, setShown] = useState(false)
  const inner = useRef<THREE.Group>(null)
  const gl = useThree((s) => s.gl)
  const camera = useThree((s) => s.camera)
  const scene = useThree((s) => s.scene)

  useEffect(() => {
    if (!mounted || shown) return
    let cancelled = false
    const reveal = () => {
      if (cancelled) return
      setShown(true)
      completeSceneStage(stage)
    }
    const group = inner.current
    if (!group) {
      reveal()
      return
    }
    gl.compileAsync(group, camera, scene).then(reveal, reveal)
    return () => {
      cancelled = true
    }
  }, [mounted, shown, gl, camera, scene, stage])

  if (!mounted) return null
  return (
    <group visible={shown}>
      <group ref={inner}>{children}</group>
    </group>
  )
}
