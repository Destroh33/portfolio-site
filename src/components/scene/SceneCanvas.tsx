import { Suspense, useRef } from 'react'
import { Canvas, useFrame } from '@react-three/fiber'
import { useStore } from '@nanostores/react'
import { EffectComposer, Bloom, Vignette, Noise, HueSaturation, BrightnessContrast } from '@react-three/postprocessing'
import * as THREE from 'three'
import SpaceDust from './SpaceDust'
import ArrivalShockwave from './ArrivalShockwave'
import CameraRig from './CameraRig'
import Ship from './Ship'
import IntroPlanet from './IntroPlanet'
import HeroSurfaceCard from './HeroSurfaceCard'
import ProjectPlanets from './ProjectPlanets'
import AsteroidBelt from './AsteroidBelt'
import SpaceStation from './SpaceStation'
import FlybyBlurbs from './FlybyBlurbs'
import VolumetricNebula from './VolumetricNebula'
import BackgroundStars from './BackgroundStars'
import { perfTierAtom } from '../../stores/device'
import { sceneReadyAtom, sceneStageAtom } from '../../stores/sceneReady'
import Staged from './Staged'
import { PLANET_STAGE_COUNT } from './ProjectPlanets'
// Note: the old camera-following <Starfield> was removed — at 10x world scale
// its tiny-radius points formed a "ghost" clump that dragged with the camera.
// BackgroundStars (fixed deep field) is the only star layer now.

// Flips sceneReadyAtom once the canvas has actually rendered a few frames, so
// LoadingVeil can lift on "the scene is drawing" rather than on window.load.
// Counting past the first frame matters: frame 1 is where three compiles its
// shaders and uploads geometry, which on a weak GPU is the longest frame of the
// session — revealing on it would show a stalled image. A handful of frames in,
// the loop is genuinely running.
function SceneReadySignal() {
  const frames = useRef(0)
  useFrame(() => {
    if (frames.current > 3 || sceneStageAtom.get() < 1) return
    frames.current += 1
    if (frames.current > 3) sceneReadyAtom.set(true)
  })
  return null
}

// Ship in its chase rig. (The engine trail was removed — the thruster flame
// alone carries the exhaust look; Ship's thrusterAnchor prop remains unused
// but wired in case a trail returns.)
function ShipRig() {
  return (
    <CameraRig>
      <Ship />
    </CameraRig>
  )
}

// Fixed full-viewport background layer. client:load (not client:visible/idle)
// because this canvas is the persistent backdrop for the whole scroll
// experience and must be ready before the user's first scroll.
export default function SceneCanvas() {
  // Bloom (blur + composite) is gated on the device's perf tier, decided once
  // at load from cheap device signals (cores / memory / coarse-pointer) in
  // stores/device.ts. Low-tier devices skip Bloom; everyone keeps Vignette,
  // which is a single near-free gradient pass. This is a one-time decision on
  // purpose — a live FPS monitor was tried and removed because its constant
  // quality-probing flip-flopped Bloom on and off, which visibly flickered.
  const tier = useStore(perfTierAtom)
  const bloomEnabled = tier === 'high'
  const dpr: number | [number, number] = tier === 'high' ? [1, 2] : tier === 'low' ? [1, 1.5] : 0.75

  // Canvas accepts pointer events (for the interactive asteroid field); the DOM
  // content layer (main) is pointer-events:none except its own interactive
  // children, so it doesn't block raycasts. See global.css.
  return (
    <div style={{ position: 'fixed', inset: 0, zIndex: 0, pointerEvents: 'auto' }}>
      <Canvas
        camera={{ fov: 60, near: 1, far: 60000 }}
        dpr={dpr}
        gl={{ antialias: true, toneMapping: THREE.ACESFilmicToneMapping, preserveDrawingBuffer: false }}
        onCreated={({ gl }) => {
          gl.debug.checkShaderErrors = import.meta.env.DEV
        }}
      >
        <SceneReadySignal />
        <color attach="background" args={['#04050b']} />

        {/* Lighting rig: dim ambient fill + a warm "sun" key light from one
            side + a cool rim from the other, so planets read as lit spheres
            with a bright edge rather than flat discs. */}
        <ambientLight intensity={0.25} />
        <directionalLight position={[4000, 3000, 2000]} intensity={2.4} color="#fff2d6" />
        <directionalLight position={[-5000, -1000, -3000]} intensity={0.6} color="#4a6bd6" />

        <Staged stage={0}>
          <BackgroundStars />
          <Suspense fallback={null}>
            <VolumetricNebula />
          </Suspense>
          <IntroPlanet />
          <SpaceStation />
          <Suspense fallback={null}>
            <ShipRig />
          </Suspense>
        </Staged>
        <HeroSurfaceCard />
        <ProjectPlanets firstStage={1} />
        <Staged stage={1 + PLANET_STAGE_COUNT}>
          <Suspense fallback={null}>
            <AsteroidBelt />
          </Suspense>
          <SpaceDust />
          <ArrivalShockwave />
        </Staged>
        <FlybyBlurbs />

        {/* bloomEnabled is fixed for the session, so these branches never swap
            at runtime — no composer remount, no flicker. */}
        {/* Grade + grain ride in both branches: a touch more contrast and
            saturation for a filmic finish, then fine animated grain last so it
            sits on top of the vignette. These merge into the same effect pass
            as Vignette, so they add almost nothing. Composer AA settings are
            untouched (multisampling stays 0; see the flicker note). */}
        {tier === 'minimal' ? null : bloomEnabled ? (
          <EffectComposer multisampling={0}>
            <Bloom intensity={0.8} luminanceThreshold={0.65} luminanceSmoothing={0.25} />
            <HueSaturation saturation={0.1} />
            <BrightnessContrast contrast={0.08} />
            <Vignette eskil={false} offset={0.3} darkness={0.7} />
            <Noise opacity={0.045} />
          </EffectComposer>
        ) : (
          <EffectComposer multisampling={0}>
            <HueSaturation saturation={0.1} />
            <BrightnessContrast contrast={0.08} />
            <Vignette eskil={false} offset={0.3} darkness={0.7} />
            <Noise opacity={0.045} />
          </EffectComposer>
        )}
      </Canvas>
    </div>
  )
}
