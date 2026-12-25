import * as T from 'three'

const VS = `attribute vec2 tone;uniform float t;uniform float drift;varying vec2 vT;varying float vB;
void main(){vT=tone;vB=drift<0.?.5+.5*sin(t*(.5+fract(tone.y))+fract(tone.y)*60.):1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`
const FS = `uniform vec3 sky;varying vec2 vT;varying float vB;
void main(){float l=dot(sky,vec3(.299,.587,.114));vec3 to=vT.y>.5?vec3(1.):mix(vec3(1.),vec3(.12,.05,.2),smoothstep(.2,.42,l));
gl_FragColor=vec4(mix(sky,to,vT.x*vB),1.);}`

let seed = 11
const rnd = (a = 0, b = 1) => a + (b - a) * ((seed = (seed * 16807) % 2147483647) / 2147483647)

function shape() {
  const pos = [], tone = [], idx = []
  const quad = (x0, y0, x1, y1, lo, hi = lo, light = 0) => {
    const n = pos.length / 3
    pos.push(x0, y0, 0, x1, y0, 0, x1, y1, 0, x0, y1, 0)
    tone.push(lo, light, lo, light, hi, light, hi, light)
    idx.push(n, n + 1, n + 2, n, n + 2, n + 3)
  }
  const disc = (x, y, r, k, light = 1, n = 28, ry = r) => {
    const c = pos.length / 3
    pos.push(x, y, 0)
    tone.push(k, light)
    for (let i = 0; i < n; i++) {
      pos.push(x + Math.cos((i / n) * 6.2832) * r, y + Math.sin((i / n) * 6.2832) * ry, 0)
      tone.push(k, light)
      idx.push(c, c + 1 + i, c + 1 + ((i + 1) % n))
    }
  }
  const mesh = (sky, z, order, drift = 0) => {
    const g = new T.BufferGeometry()
    g.setAttribute('position', new T.Float32BufferAttribute(pos, 3))
    g.setAttribute('tone', new T.Float32BufferAttribute(tone, 2))
    g.setIndex(idx)
    const m = new T.Mesh(g, new T.ShaderMaterial({ vertexShader: VS, fragmentShader: FS, uniforms: { sky, t: { value: 0 }, drift: { value: drift } }, depthWrite: false }))
    m.position.z = z
    m.renderOrder = order
    m.frustumCulled = false
    return m
  }
  return { quad, disc, mesh }
}

export function makeSky(top) {
  const color = { value: new T.Vector3() }
  const group = new T.Group()
  const moving = []

  for (const [z, k, tall, order] of [[-62, 0.055, 24, -20], [-44, 0.1, 15, -19]]) {
    const s = shape()
    for (let x = -120; x < 120; ) {
      const w = rnd(3, 7.5), h = rnd(0.25, 1) ** 1.6 * tall + 1
      s.quad(x, -26, x + w, -2, 0, k)
      s.quad(x, -2, x + w, h, k)
      const kind = Math.floor(rnd(0, 5))
      if (kind === 0) s.quad(x + w * 0.2, h, x + w * 0.8, h + rnd(1, 2.6), k)
      else if (kind === 1) { s.quad(x + w * 0.46, h, x + w * 0.54, h + rnd(2, 4.5), k); s.quad(x + w * 0.3, h, x + w * 0.7, h + 0.8, k) }
      else if (kind === 2) { s.quad(x + w * 0.55, h, x + w * 0.85, h + 1.9, k); s.disc(x + w * 0.7, h + 1.9, w * 0.17, k, 0, 14) }
      if (order === -19) for (let y = 0.4; y < h - 1; y += 1.5) for (let q = x + 0.7; q < x + w - 0.8; q += 1.25) if (rnd() < 0.3) s.quad(q, y, q + 0.5, y + 0.7, 0.05, 0.05, 1)
      x += w + (rnd() < 0.25 ? rnd(0.4, 2.5) : 0)
    }
    group.add(s.mesh(color, z, order))
  }

  for (let i = 0; i < 17; i++) {
    const s = shape(), n = 4 + Math.floor(rnd(0, 3)), r = rnd(1.1, 2.5), k = rnd(0.11, 0.2)
    let x = -n * r * 0.55
    for (let j = 0; j < n; j++) {
      const q = r * (j === 0 || j === n - 1 ? 0.62 : rnd(0.85, 1.25))
      s.disc(x, q * 0.55, q, k)
      x += r * 1.1
    }
    s.quad(-n * r * 0.55, -r * 0.45, x - r * 1.1, r * 0.35, k, k, 1)
    const m = s.mesh(color, rnd(-58, -30), -18)
    m.position.y = top * (0.3 + 0.38 * ((i + rnd()) / 17))
    m.userData = { x: rnd(-70, 70), v: rnd(0.25, 0.8) }
    moving.push(m)
    group.add(m)
  }

  const b = shape()
  b.disc(0, 0, 2.3, 0.3); b.disc(0, 0, 1.25, 0.16, 1, 28, 2.3); b.disc(0, 0, 0.42, 0.3, 1, 28, 2.3)
  b.quad(-0.5, -3.7, 0.5, -2.95, 0.34, 0.34, 1); b.quad(-0.5, -3, -0.42, -2, 0.3, 0.3, 1); b.quad(0.42, -3, 0.5, -2, 0.3, 0.3, 1)
  const balloon = b.mesh(color, -28, -17)
  balloon.userData = { x: -16, v: -0.45, y: top * 0.47 }
  moving.push(balloon)
  group.add(balloon)

  const st = shape()
  for (let i = 0; i < 230; i++) {
    const x = rnd(-85, 85), y = top * 0.6 + rnd() ** 0.8 * top * 0.75, r = rnd(0.06, 0.2), k = rnd(0.35, 0.8), p = 1 + rnd(0, 0.99)
    if (i % 9) st.disc(x, y, r, k, p, 7)
    else { st.quad(x - r * 0.35, y - r * 4, x + r * 0.35, y + r * 4, k, k, p); st.quad(x - r * 4, y - r * 0.35, x + r * 4, y + r * 0.35, k, k, p) }
  }
  const stars = st.mesh(color, -70, -21, -1)
  group.add(stars)

  const mo = shape()
  mo.disc(0, 0, 6.2, 0.13, 1, 56); mo.disc(0, 0, 4.7, 0.42, 1, 56)
  mo.disc(-1.5, 1.2, 1, 0.3); mo.disc(1.3, -0.9, 1.35, 0.3); mo.disc(1.5, 2, 0.55, 0.3); mo.disc(-1.4, -2, 0.6, 0.3)
  const moon = mo.mesh(color, -60, -20)
  group.add(moon)

  return {
    group,
    update(sky, t, phone, az) {
      sky.getRGB(tmp, T.SRGBColorSpace)
      color.value.set(tmp.r, tmp.g, tmp.b)
      group.rotation.y = az
      stars.material.uniforms.t.value = t
      moon.position.set(phone ? 7 : -9, top + (phone ? 9 : 5), -60)
      for (const m of moving) {
        const u = m.userData
        m.position.x = ((((u.x + t * u.v + 75) % 150) + 150) % 150) - 75
        if (u.y) m.position.y = u.y + Math.sin(t * 0.5) * 0.7
      }
    },
  }
}
const tmp = {}
