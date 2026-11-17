import { mkdirSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import sharp from 'sharp'

const OUT_DIR = fileURLToPath(new URL('../public/textures/', import.meta.url))
const W = 1024
const H = 512

function rampPalette(stops) {
  return (d) => {
    let lo = stops[0]
    let hi = stops[stops.length - 1]
    for (let i = 0; i < stops.length - 1; i++) {
      if (d >= stops[i][0] && d <= stops[i + 1][0]) {
        lo = stops[i]
        hi = stops[i + 1]
        break
      }
    }
    const span = hi[0] - lo[0] || 1
    const t = (d - lo[0]) / span
    return [
      lo[1][0] + (hi[1][0] - lo[1][0]) * t,
      lo[1][1] + (hi[1][1] - lo[1][1]) * t,
      lo[1][2] + (hi[1][2] - lo[1][2]) * t,
    ]
  }
}

const LAYERS = [
  {
    seed: 12345,
    alphaMul: 1.5,
    palette: rampPalette([
      [0.0, [30, 12, 8]],
      [0.4, [140, 60, 30]],
      [0.7, [220, 140, 70]],
      [1.0, [255, 220, 160]],
    ]),
  },
  {
    seed: 67890,
    alphaMul: 1.35,
    palette: rampPalette([
      [0.0, [20, 8, 30]],
      [0.45, [110, 40, 120]],
      [0.75, [200, 80, 170]],
      [1.0, [255, 170, 220]],
    ]),
  },
  {
    seed: 24680,
    alphaMul: 1.3,
    palette: rampPalette([
      [0.0, [6, 10, 30]],
      [0.5, [30, 70, 170]],
      [0.8, [80, 160, 230]],
      [1.0, [180, 240, 255]],
    ]),
  },
]

function mulberry32(seed) {
  let a = seed
  return () => {
    a |= 0
    a = (a + 0x6d2b79f5) | 0
    let t = Math.imul(a ^ (a >>> 15), 1 | a)
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296
  }
}

function valueNoise2D(w, h, seed) {
  const rng = mulberry32(seed)
  const grid = 8
  const gw = grid + 1
  const rand = new Float32Array(gw * gw)
  for (let i = 0; i < rand.length; i++) rand[i] = rng()
  const out = new Float32Array(w * h)
  const smooth = (t) => t * t * (3 - 2 * t)
  for (let y = 0; y < h; y++) {
    for (let x = 0; x < w; x++) {
      const gx = (x / w) * grid
      const gy = (y / h) * grid
      const x0 = Math.floor(gx)
      const y0 = Math.floor(gy)
      const tx = smooth(gx - x0)
      const ty = smooth(gy - y0)
      const x1 = (x0 + 1) % grid
      const y1 = (y0 + 1) % grid
      const a = rand[y0 * gw + x0]
      const b = rand[y0 * gw + x1]
      const c = rand[y1 * gw + x0]
      const d = rand[y1 * gw + x1]
      out[y * w + x] = a * (1 - tx) * (1 - ty) + b * tx * (1 - ty) + c * (1 - tx) * ty + d * tx * ty
    }
  }
  return out
}

function fbm2D(w, h, seed, octaves) {
  const out = new Float32Array(w * h)
  let amp = 0.5
  let total = 0
  for (let o = 0; o < octaves; o++) {
    const layer = valueNoise2D(w, h, seed + o * 131)
    const freq = Math.pow(2, o)
    for (let y = 0; y < h; y++) {
      for (let x = 0; x < w; x++) {
        const sx = Math.floor((((x * freq) % w) + w) % w)
        const sy = Math.floor((((y * freq) % h) + h) % h)
        out[y * w + x] += amp * layer[sy * w + sx]
      }
    }
    total += amp
    amp *= 0.5
  }
  for (let i = 0; i < out.length; i++) out[i] /= total
  return out
}

function bakeLayer({ seed, palette, alphaMul }) {
  const density = fbm2D(W, H, seed, 6)
  const patch = fbm2D(W, H, seed + 999, 3)
  const data = new Uint8ClampedArray(W * H * 4)
  for (let i = 0; i < W * H; i++) {
    let d = density[i]
    d = Math.max(0, (d - 0.4) / 0.6)
    d = Math.pow(d, 1.35)
    const gate = 0.15 + 0.85 * Math.max(0, (patch[i] - 0.25) / 0.75)
    d *= gate
    const [r, g, b] = palette(Math.min(1, d * 2.2))
    const a = Math.min(1, d * alphaMul)
    data[i * 4] = r
    data[i * 4 + 1] = g
    data[i * 4 + 2] = b
    data[i * 4 + 3] = a * 255
  }
  return data
}

mkdirSync(OUT_DIR, { recursive: true })
for (let i = 0; i < LAYERS.length; i++) {
  const file = `${OUT_DIR}nebula-${i}.webp`
  const info = await sharp(Buffer.from(bakeLayer(LAYERS[i]).buffer), { raw: { width: W, height: H, channels: 4 } })
    .webp({ quality: 90, alphaQuality: 100, effort: 6 })
    .toFile(file)
  console.log(`nebula-${i}.webp ${(info.size / 1024).toFixed(0)} KB`)
}
