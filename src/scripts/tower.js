import * as T from 'three'
import { makeSky } from './sky.js'

const $ = (s) => document.querySelector(s)
const { floors: FLOORS, covers: COVERS } = JSON.parse($('#scene').textContent)
const LAST = FLOORS.length - 1
const PITCH = 4.2
const calmQuery = matchMedia('(prefers-reduced-motion:reduce)')
let calm = calmQuery.matches
calmQuery.addEventListener('change', (e) => (calm = e.matches))

const readable = (hex) => {
  const [r, g, b] = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)
  return 0.299 * r + 0.587 * g + 0.114 * b > 0.58 ? '#1c1022' : '#ffffff'
}
FLOORS.forEach((f, i) => {
  f.i = i
  f.z = i * PITCH
  f.el = document.getElementById(f.id)
  f.color = new T.Color(f.background)
  f.on = readable(f.accent)
  f.lit = i ? 0.3 : 1
})

const canvas = $('#view')
const listing = () => document.documentElement.dataset.view === 'list'
let gl
try {
  gl = new T.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' })
} catch {
  document.documentElement.dataset.view = 'list'
  document.documentElement.classList.add('flat')
}

const scene = new T.Scene()
const cam = new T.PerspectiveCamera(22, 1, 1, 600)
const backdrop = makeSky(LAST * PITCH)
scene.add(backdrop.group)
const VS = `attribute vec2 luv;attribute vec3 col;varying vec2 vU;varying vec3 vC;
void main(){vU=luv;vC=pow(col,vec3(2.2));gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`
const TONE = `vec3 tone(vec3 c){float x=min(c.r,min(c.g,c.b));float o=x<.08?x-6.25*x*x:.04;c-=o;float p=max(c.r,max(c.g,c.b));
if(p>.72){float d=.28;float n=1.-d*d/(p+d-.72);c*=n/p;float g=1.-1./(.12*(p-n)+1.);c=mix(c,vec3(n),g);}return pow(max(c,0.),vec3(1./2.2));}`
const FS_LIT = `uniform sampler2D map;uniform float on;varying vec2 vU;varying vec3 vC;${TONE}
void main(){vec3 l=texture2D(map,vU).rgb;l=l*l*8.;gl_FragColor=vec4(tone(vC*l*on*1.28),1.);}`
const FS_GLOW = `uniform float on,k,g,a;varying vec3 vC;${TONE}
void main(){gl_FragColor=vec4(tone(vC*(.55+min(g,6.)*.2)*on*k),a);}`
const FS_SCREEN = `uniform sampler2D map;uniform float on,t;varying vec2 vU;
void main(){vec3 x=texture2D(map,vU).rgb;x*=.92+.08*sin(vU.y*170.+t*3.);gl_FragColor=vec4(x*(.35+.75*on),1.);}`

const images = new T.TextureLoader()
const parts = new Map()

async function unpack(url) {
  const r = await fetch(url)
  if (!r.ok) throw new Error(url)
  return new Response(r.body.pipeThrough(new DecompressionStream('deflate'))).arrayBuffer()
}
async function light(name, small) {
  const t = await images.loadAsync(`/tower/${name}${small ? '-small' : ''}.webp`)
  t.colorSpace = T.NoColorSpace
  t.anisotropy = 4
  return t
}

const turn = (p) => new T.Vector3(p[0], p[2], -p[1])
function route(move) {
  const pts = move.pts.map(turn)
  const closed = pts.length > 8
  if (closed) pts.push(pts[0].clone())
  const at = [0]
  for (let i = 1; i < pts.length; i++) at.push(at[i - 1] + pts[i].distanceTo(pts[i - 1]))
  const total = at[at.length - 1]
  const span = total + (move.hold || 0) * move.s
  const out = new T.Vector3(), ahead = new T.Vector3(), back = new T.Vector3()
  const point = (d, v) => {
    d = closed ? ((d % total) + total) % total : T.MathUtils.clamp(d, 0, total)
    let i = 1
    while (i < at.length - 1 && at[i] < d) i++
    return v.lerpVectors(pts[i - 1], pts[i], (d - at[i - 1]) / (at[i] - at[i - 1] || 1))
  }
  return { closed, total, span, point, out, ahead, back }
}

const AXIS = { x: [1, 0, 0], y: [0, 0, -1], z: [0, 1, 0] }
const spinner = new T.Quaternion()
const axis = new T.Vector3()
function rotate(node, ax, angle) {
  if (Array.isArray(ax)) axis.set(ax[0], ax[2], -ax[1]).normalize()
  else axis.fromArray(AXIS[ax] || AXIS.z)
  node.quaternion.multiply(spinner.setFromAxisAngle(axis, angle))
}
const smooth = (x) => { x = T.MathUtils.clamp(x, 0, 1); return x * x * (3 - 2 * x) }
const stretch = (node, k) => node.scale.set(node.scale.x * (1 - k * 0.5), node.scale.y * (1 + k), node.scale.z * (1 - k * 0.5))
function animate(node, t, dt) {
  const u = node.userData
  const boss = u.boss
  const poke = boss.hit, wake = boss.wake
  const kick = Math.sin(poke * Math.PI)
  const loud = 1 + (u === boss ? 0 : kick * 4 + Math.sin(wake * Math.PI) * 2.5)
  let glow = 1
  node.position.copy(u.home)
  node.quaternion.identity()
  node.scale.setScalar(1)
  for (const m of u.move) {
    const w = t * (m.s || 1) + (m.ph || 0)
    if (m.t === 'bob') node.position.y += Math.sin(w) * m.a
    else if (m.t === 'swing') rotate(node, m.ax, Math.sin(w) * m.a * loud + (u !== boss ? kick * Math.sin(poke * 22) * 0.12 : 0))
    else if (m.t === 'breathe') stretch(node, Math.sin(w) * m.a)
    else if (m.t === 'wave') rotate(node, m.ax, Math.sin(w) * m.a * Math.max(kick, smooth(2.4 - Math.abs((t % m.every) - 1) * 2.4)))
    else if (m.t === 'spin') rotate(node, m.ax, w % (Math.PI * 2))
    else if (m.t === 'pulse') node.scale.multiplyScalar(1 + Math.sin(w) * m.a)
    else if (m.t === 'glow') glow *= 1 - m.a / 2 + (m.a / 2) * Math.sin(w)
    else if (m.t === 'boot') glow *= t > 0 && t < 1.1 && Math.sin(t * 47) > 0.2 ? 0.25 : 1
    else if (m.t === 'chase') glow *= 0.28 + 0.9 * Math.max(0, 1 - Math.abs(((w - m.i + m.n * 9) % m.n) - 0.5) / 2.4)
    else if (m.t === 'hop') {
      const h = Math.abs(Math.sin(w))
      node.position.y += h * m.a
      if (m.squash) node.scale.set(1.03 - h * 0.05, 0.95 + h * 0.07, 1.03 - h * 0.05)
    } else if (m.t === 'path') {
      const r = (m.route ||= route(m))
      m.v = (m.v ?? 1) + ((u.poke === 'boost' && poke > 0 ? 2.8 : 1) - (m.v ?? 1)) * Math.min(1, dt * 3)
      m.d = (m.d ?? m.off ?? 0) + (calm ? 0 : dt * m.s * m.v)
      const d = r.closed ? m.d : m.d % r.span
      r.point(d, node.position)
      r.point(d + 0.3, r.ahead)
      r.point(d - 0.3, r.back)
      if (m.face) {
        const yaw = Math.atan2(-(r.ahead.z - r.back.z), r.ahead.x - r.back.x)
        if (m.lane) node.position.add(axis.set(-Math.sin(yaw), 0, -Math.cos(yaw)).multiplyScalar(m.lane))
        rotate(node, 'z', yaw)
        const flat = Math.hypot(r.ahead.x - r.back.x, r.ahead.z - r.back.z)
        rotate(node, 'y', -Math.atan2(r.ahead.y - r.back.y, flat))
        if (m.bank) {
          r.point(d + 0.9, r.out)
          const next = Math.atan2(-(r.out.z - r.ahead.z), r.out.x - r.ahead.x)
          const bend = Math.atan2(Math.sin(next - yaw), Math.cos(next - yaw))
          rotate(node, 'x', T.MathUtils.clamp(-bend * m.bank, -0.65, 0.65))
        }
      }
      if (!r.closed) {
        node.visible = d < r.total
        node.scale.setScalar(Math.max(0.01, smooth(Math.min(m.gun ? 1 : d / 0.35, (r.total - d) / 0.35))))
        const lap = Math.floor(m.d / r.span)
        if (m.gun && lap !== m.lap && !calm) {
          if (m.lap !== undefined) {
            m.gun.userData.kick = { ax: m.ax, k: 1 }
            const muzzle = r.point(0, new T.Vector3()), base = node.parent.position.y + 0.1
            burst(node.parent.localToWorld(muzzle), base, ['#ffffff', '#ffe08a', '#ffb73a'], 7, 0.45)
          }
          m.lap = lap
        }
      }
    }
  }
  if (u.warm > 0.01) node.scale.multiplyScalar(1 + u.warm * 0.045)
  if (u.push) stretch(node, u.push)
  if (u.kick) {
    rotate(node, u.kick.ax, 0.16 * u.kick.k ** 2)
    u.kick.k = Math.max(0, u.kick.k - dt * 3.5)
  }
  if (u.name.endsWith('.h')) { rotate(node, 'z', px * 0.38); rotate(node, 'x', py * 0.14) }
  if (u === boss && wake > 0) {
    const h = 1 - wake
    if (h < 0.75) { node.position.y += Math.sin((h / 0.75) * Math.PI) * Math.min(0.16, u.leap ?? 0.16); stretch(node, 0.08) }
    else stretch(node, -0.13 * Math.sin(((h - 0.75) / 0.25) * Math.PI))
  }
  if (u === boss && poke > 0) {
    const h = 1 - poke
    if (u.poke === 'jump') {
      if (h < 0.14) stretch(node, -0.2 * smooth(h / 0.14))
      else if (h < 0.72) {
        const k = (h - 0.14) / 0.58
        node.position.y += 4 * k * (1 - k) * u.leap
        stretch(node, T.MathUtils.lerp(-0.2, 0.13, Math.min(1, k * 5)) * (1 - k * 0.6))
        rotate(node, 'z', smooth(k) * Math.PI * 2)
      } else stretch(node, -0.24 * Math.cos(((h - 0.72) / 0.28) * Math.PI * 2.5) * (1 - (h - 0.72) / 0.28) ** 1.5)
    } else if (u.poke === 'cheer') {
      node.position.y += Math.abs(Math.sin(h * Math.PI * 3)) * 0.11 * poke
      stretch(node, Math.sin(h * Math.PI * 6) * 0.05 * poke)
    } else if (u.poke === 'spin') {
      rotate(node, u.move.find((m) => m.t === 'spin')?.ax || 'z', (1 - (1 - h) ** 3) * Math.PI * 4)
      node.scale.multiplyScalar(1 + kick * 0.12)
    } else if (u.poke === 'burst') node.scale.multiplyScalar(1 + Math.sin(h * Math.PI * 5) * 0.32 * (1 - h) ** 1.4)
    else if (u.poke === 'flash') glow *= Math.sin(poke * 60) > 0 ? 1.7 : 0.3
    else if (u.poke === 'shake') { rotate(node, 'y', Math.sin(poke * 26) * poke * 0.35); stretch(node, kick * 0.06) }
  }
  return glow
}

function tick(u, dt) {
  if (u.wait > 0) { u.wait -= dt; if (u.wait <= 0) u.hit = 1 }
  else u.hit = Math.max(0, u.hit - dt / 1.15)
  if (u.nap > 0) { u.nap -= dt; if (u.nap <= 0) u.wake = 1 }
  else u.wake = Math.max(0, u.wake - dt / 0.6)
  u.warm += ((u === hot ? 1 : 0) - u.warm) * Math.min(1, dt * 14)
}
function run(p, t, dt) {
  for (const n of p.things) tick(n.userData, dt)
  for (const n of p.moving) n.userData.glow.value = animate(n, t, dt)
}

function screenUV(geo) {
  const p = geo.attributes.position
  const b = new T.Box3().setFromBufferAttribute(p)
  const wide = b.max.x - b.min.x > b.max.z - b.min.z
  const uv = new Float32Array(p.count * 2)
  for (let i = 0; i < p.count; i++) {
    uv[i * 2] = wide ? (p.getX(i) - b.min.x) / (b.max.x - b.min.x) : 1 - (p.getZ(i) - b.min.z) / (b.max.z - b.min.z)
    uv[i * 2 + 1] = (p.getY(i) - b.min.y) / (b.max.y - b.min.y)
  }
  geo.setAttribute('luv', new T.BufferAttribute(uv, 2))
}

const files = {}
const read = (name) => (files[name] ||= fetchAll(name))
async function fetchAll(name) {
  const [man, buf, small] = await Promise.all([fetch(`/tower/${name}.json`).then((r) => r.json()), unpack(`/tower/${name}.bin`), light(name, true)])
  for (const e of man) {
    const n = e.vc
    if (!n) continue
    const view = new DataView(buf, e.v, n * 16)
    const pos = new Float32Array(n * 3), uv = new Uint16Array(n * 2), col = new Uint8Array(n * 3)
    for (let i = 0; i < n; i++) {
      const o = i * 16
      pos[i * 3] = view.getInt16(o, true) / 3000
      pos[i * 3 + 1] = view.getInt16(o + 4, true) / 3000
      pos[i * 3 + 2] = -view.getInt16(o + 2, true) / 3000
      uv[i * 2] = view.getUint16(o + 8, true)
      uv[i * 2 + 1] = view.getUint16(o + 10, true)
      col[i * 3] = view.getUint8(o + 12)
      col[i * 3 + 1] = view.getUint8(o + 13)
      col[i * 3 + 2] = view.getUint8(o + 14)
    }
    const geo = (e.geo = new T.BufferGeometry())
    geo.setAttribute('position', new T.BufferAttribute(pos, 3))
    geo.setAttribute('luv', new T.BufferAttribute(uv, 2, true))
    geo.setAttribute('col', new T.BufferAttribute(col, 3, true))
    geo.setIndex(new T.BufferAttribute(e.w === 4 ? new Uint32Array(buf, e.i, e.ic) : new Uint16Array(buf, e.i, e.ic), 1))
    if (e.n.startsWith('cover_')) screenUV(geo)
  }
  return { man, small }
}

async function load(name) {
  const { man, small } = await read(name)
  const group = new T.Group()
  const map = { value: small }
  const on = { value: 1 }
  const nodes = {}
  const screens = []
  for (const e of man) {
    if (nodes[e.n]) continue
    nodes[e.n] = new T.Group()
    nodes[e.n].userData = { name: e.n, at: turn(e.o), parent: e.p, move: (e.move || []).map((m) => ({ ...m })), poke: e.poke, glow: { value: 1 }, hit: 0, wait: 0, wake: 0, nap: 0, warm: 0, push: 0 }
  }
  for (const node of Object.values(nodes)) {
    const u = node.userData, up = nodes[u.parent]
    u.home = up ? u.at.clone().sub(up.userData.at) : u.at
    node.position.copy(u.home)
    ;(up || group).add(node)
    let top = node
    while (nodes[top.userData.parent]) top = nodes[top.userData.parent]
    u.boss = top.userData
    for (const m of u.move) if (m.fires) m.gun = nodes[m.fires]
  }
  for (const e of man) {
    if (!e.geo) continue
    const { glow } = nodes[e.n].userData
    let mat
    if (e.n.startsWith('cover_')) {
      mat = new T.ShaderMaterial({ vertexShader: VS, fragmentShader: FS_SCREEN, uniforms: { map: { value: small }, on, t: { value: 0 } } })
      screens.push({ mat, k: +e.n.slice(6), u: nodes[e.n].userData.boss })
    } else if (e.g) {
      mat = new T.ShaderMaterial({ vertexShader: VS, fragmentShader: FS_GLOW, transparent: !!e.see, depthWrite: !e.see, uniforms: { on, k: glow, g: { value: e.g }, a: { value: e.see || 1 } } })
    } else {
      mat = new T.ShaderMaterial({ vertexShader: VS, fragmentShader: FS_LIT, uniforms: { map, on } })
    }
    nodes[e.n].add(new T.Mesh(e.geo, mat))
  }
  const all = Object.values(nodes)
  const things = all.filter((x) => x.userData.poke && x.userData.boss === x.userData)
  for (const x of things) {
    const box = new T.Box3().setFromObject(x)
    x.userData.mid = box.getCenter(new T.Vector3())
    x.userData.leap = name === 'roof' ? 0.75 : T.MathUtils.clamp(3.45 - box.max.y, 0.1, 0.75)
  }
  const part = { group, nodes, map, on, small, sharp: null, screens, things, moving: all.filter((x) => x.userData.move.length || x.userData.poke) }
  if (screens.length && COVERS.length) {
    part.covers = await Promise.all(COVERS.map((c) => images.loadAsync('/covers/' + c)))
    part.covers.forEach((c) => (c.colorSpace = T.NoColorSpace))
  }
  scene.add(group)
  return part
}
const BITS = 90
const bits = Array.from({ length: BITS }, () => ({ life: 0, p: new T.Vector3(), v: new T.Vector3(), r: new T.Vector3(), floor: 0 }))
const confetti = new T.InstancedMesh(new T.BoxGeometry(0.1, 0.1, 0.035), new T.MeshBasicMaterial(), BITS)
confetti.frustumCulled = false
confetti.visible = false
scene.add(confetti)
const dummy = new T.Object3D()
const tint = new T.Color()
let nextBit = 0
function burst(at, floor, colors, n = 14, power = 1) {
  for (let i = 0; i < n; i++) {
    const k = nextBit++ % BITS, b = bits[k], a = Math.random() * 6.283, q = 0.6 + Math.random() * 1.5
    b.life = 0.8 + Math.random() * 0.5
    b.p.copy(at)
    b.v.set(Math.cos(a) * q, 2.2 + Math.random() * 2.2, Math.sin(a) * q).multiplyScalar(power)
    b.r.set(Math.random() * 9, Math.random() * 9, Math.random() * 9)
    b.floor = floor
    confetti.setColorAt(k, tint.set(colors[i % colors.length]))
  }
  confetti.instanceColor.needsUpdate = true
}
function flyBits(dt) {
  let any = false
  bits.forEach((b, k) => {
    if (b.life > 0) {
      any = true
      b.life -= dt
      b.v.y -= 9 * dt
      b.p.addScaledVector(b.v, dt)
      if (b.p.y < b.floor && b.v.y < 0) { b.p.y = b.floor; b.v.y *= -0.35; b.v.x *= 0.6; b.v.z *= 0.6 }
    }
    dummy.position.copy(b.p)
    dummy.rotation.set(b.r.x * b.life, b.r.y * b.life, b.r.z * b.life)
    dummy.scale.setScalar(Math.max(0, Math.min(1, b.life * 3)))
    dummy.updateMatrix()
    confetti.setMatrixAt(k, dummy.matrix)
  })
  confetti.visible = any
  confetti.instanceMatrix.needsUpdate = true
}
const AIR = {
  dust: { rise: 0.05, sway: 0.18, size: 0.035, blink: 0.5, a: 0.5, color: '#ffffff' },
  embers: { rise: 0.45, sway: 0.25, size: 0.05, blink: 0.8, a: 0.95, color: '#ffb347' },
  stars: { rise: 0, sway: 0.03, size: 0.05, blink: 1, a: 0.95, color: '#ffffff' },
  leaves: { rise: -0.28, sway: 0.5, size: 0.075, blink: 0, a: 0.9, color: '#9ccf5a' },
  bubbles: { rise: 0.3, sway: 0.2, size: 0.075, blink: 0.2, a: 0.55, color: '#eafcff' },
}
const airGeo = new T.BufferGeometry()
airGeo.setAttribute('position', new T.BufferAttribute(Float32Array.from({ length: 46 * 3 }, () => Math.random()), 3))
const airMat = new T.ShaderMaterial({
  transparent: true,
  depthWrite: false,
  uniforms: { t: { value: 0 }, px: { value: 1 }, on: { value: 0 }, rise: { value: 0 }, sway: { value: 0 }, size: { value: 0 }, blink: { value: 0 }, color: { value: new T.Vector3() } },
  vertexShader: `uniform float t,px,rise,sway,size,blink;varying float vA;
void main(){float s=fract(position.x*7.3+position.z*3.1);float h=fract(position.y+t*rise*(.6+.8*s)/3.3);
vec3 p=vec3(position.x*7.4-3.7+sin(t*(.5+s)+s*40.)*sway,.2+h*3.3,position.z*5.4-2.7+cos(t*(.4+s)+s*20.)*sway);
vA=smoothstep(0.,.12,h)*smoothstep(1.,.85,h)*(1.-blink*(.5+.5*sin(t*(1.+2.*s)+s*50.)));
vec4 m=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*m;gl_PointSize=size*(.6+.8*s)*px/-m.z;}`,
  fragmentShader: `uniform float on;uniform vec3 color;varying float vA;
void main(){float d=length(gl_PointCoord-.5);gl_FragColor=vec4(color,smoothstep(.5,.3,d)*vA*on);}`,
})
const air = new T.Points(airGeo, airMat)
air.frustumCulled = false
air.visible = false
scene.add(air)
let airFloor = -1
function breeze(dt) {
  const u = airMat.uniforms
  const want = calm || map > 0.05 ? -1 : active
  if (want !== airFloor) {
    u.on.value -= dt * 3
    if (u.on.value <= 0) {
      u.on.value = 0
      airFloor = want
      const k = AIR[FLOORS[want]?.air]
      air.visible = !!k
      if (k) {
        for (const n of ['rise', 'sway', 'size', 'blink']) u[n].value = k[n]
        tint.set(k.color).convertLinearToSRGB()
        u.color.value.set(tint.r, tint.g, tint.b)
        air.position.y = FLOORS[want].z
      }
    }
  } else if (air.visible) u.on.value += (AIR[FLOORS[want].air].a - u.on.value) * Math.min(1, dt * 2)
  u.t.value = clock
  u.px.value = (H * ratio) / (2 * Math.tan((cam.fov * Math.PI) / 360))
}

let W = 1, H = 1, phone = false, stops = [], ratio = Math.min(devicePixelRatio || 1, 2), last = null, sized = ''
function measure() {
  W = document.documentElement.clientWidth
  H = canvas.clientHeight || innerHeight
  phone = W <= 820 && H > W
  const size = [W, H, ratio].join()
  if (gl && size !== sized) { sized = size; gl.setPixelRatio(ratio); gl.setSize(W, H, false) }
  cam.aspect = W / H
  stops = FLOORS.map((f) => {
    const r = f.el.getBoundingClientRect(), y = r.top + scrollY
    const top = f.el.querySelector('.words').getBoundingClientRect().top + scrollY
    return Math.min(phone ? y + r.height - innerHeight : y + r.height / 2 - innerHeight / 2, top - (phone ? innerHeight * 0.36 : W <= 820 ? 4 : 76))
  })
  stops[0] = 0
  for (const f of FLOORS) {
    const room = innerHeight - f.el.querySelector('.words').offsetHeight - 60
    f.shift = phone ? T.MathUtils.clamp(0.5 - (58 + Math.max(room, innerHeight * 0.36 - 58)) / 2 / H, 0.05, 0.36) : 0
  }
}
const ease = (x) => { x = T.MathUtils.clamp((x - 0.2) / 0.6, 0, 1); return x * x * x * (x * (6 * x - 15) + 10) }
function where() {
  const y = scrollY
  for (let i = 0; i < LAST; i++) if (y < stops[i + 1]) return i + ease(Math.max(0, (y - stops[i]) / (stops[i + 1] - stops[i])))
  return LAST
}

let sway = 0, swayV = 0, riding = false, shake = 0, hot = null
let pos = 0, lift = 0, map = 0, mapTo = 0, intro = calm ? 0 : 1, active = -1, clock = 0
let px = 0, py = 0, tx = 0, ty = 0, slow = 0, seen = 0
const sky = new T.Color(FLOORS[0].background)
const spot = new T.Vector3()
const root = document.documentElement.style

function paint(f) {
  root.setProperty('--bg', f.background)
  root.setProperty('--ink', f.text)
  root.setProperty('--pop', f.accent)
  root.setProperty('--on', f.on)
  document.querySelector('meta[name=theme-color]').content = f.background
}
function enter(i) {
  if (i === active) return
  active = i
  const f = FLOORS[i]
  if (!mapTo) paint(f)
  document.querySelectorAll('#panel a').forEach((a, k) => (k === i ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current')))
  $('#here').textContent = `${f.number}  ${f.title}`
  $('#up').href = i === LAST ? '#games' : '#' + FLOORS[i + 1].id
  $('#down').href = '#' + FLOORS[Math.max(0, i - 1)].id
  if (!calm && !mapTo) for (const n of parts.get(i)?.things || []) if (n.userData.poke === 'jump') n.userData.nap = 0.3 + (n.userData.mid.x + 4) * 0.07
  sharpen()
}
async function sharpen() {
  if (phone || (navigator.deviceMemory || 8) <= 4) return
  for (const f of FLOORS) {
    const p = parts.get(f.i)
    if (!p) continue
    const near = Math.abs(f.i - active) <= 1
    if (near && !p.sharp && !p.asked) {
      p.asked = true
      light(f.model, false).then((t) => { p.sharp = t; p.map.value = t }).catch(() => {})
    } else if (Math.abs(f.i - active) > 3 && p.sharp) {
      p.map.value = p.small
      p.sharp.dispose()
      p.sharp = null
      p.asked = false
    }
  }
}

function frame(ms) {
  requestAnimationFrame(frame)
  if (document.hidden || listing()) { last = null; return }
  const now = ms / 1000
  const raw = last === null ? 0.016 : now - last
  const dt = Math.min(0.05, raw)
  last = now
  const away = scrollY > stops[LAST] + innerHeight * 0.95
  document.body.classList.toggle('away', away)
  if (away && !mapTo) return
  clock += calm ? 0 : dt
  const settle = (rate) => (calm ? 1 : 1 - Math.exp(-dt * rate))
  pos += (where() - pos) * settle(14)
  lift += (pos - lift) * settle(7)
  map += (mapTo - map) * settle(6)
  if (intro > 0 && parts.size > 1 && cab) intro = Math.max(0, intro - dt / 1.9)
  const m = Math.max(map, intro * intro * (3 - 2 * intro))
  px += (tx - px) * settle(5)
  py += (ty - py) * settle(5)
  const a = Math.min(LAST, Math.floor(pos)), b = Math.min(LAST, a + 1), q = pos - a
  enter(Math.round(pos))
  sky.copy(FLOORS[a].color).lerp(FLOORS[b].color, q)
  if (map > 0.01) sky.lerp(FLOORS[0].color, map)
  gl.setClearColor(sky)
  backdrop.update(sky, clock, phone, T.MathUtils.degToRad(phone ? 24 : 30))
  root.setProperty('--sky', '#' + sky.getHexString())

  const roofness = Math.max(0, 1 - (LAST - pos))
  const y = pos * PITCH + 1.72 + roofness * 0.15
  const tan = Math.tan((cam.fov * Math.PI) / 360)
  const height = (LAST + 2.6) * PITCH
  const close = Math.max((phone ? 11 : 18.3) / (2 * tan * cam.aspect), (phone ? 9 : 6.7) / (2 * tan)) * (1 + roofness * 0.12)
  const far = Math.max((height * 1.12) / (2 * tan), (phone ? 17 : 24) / (2 * tan * cam.aspect))
  const d = close + (far - close) * m
  const az = T.MathUtils.degToRad((phone ? 24 : 30) + px * 5 - m * 4), el = T.MathUtils.degToRad(8 + py * 3 + m * 2)
  const cx = (phone ? -1.38 : -0.62) + m * (phone ? 1 : 0.2) + (phone ? 4.6 * map : 0), cy = y + (phone ? 2.2 * map : 0) + (((LAST + 0.1) * PITCH) / 2 - y) * m
  cam.position.set(cx + Math.sin(az) * Math.cos(el) * d, cy + Math.sin(el) * d, Math.cos(az) * Math.cos(el) * d)
  cam.lookAt(cx, cy, 0)
  if (shake > 0.001) { cam.position.x += Math.sin(now * 71) * shake; cam.position.y += Math.sin(now * 83 + 1) * shake; shake *= Math.exp(-dt * 7) }
  cam.setViewOffset(W, H, phone ? 0 : -0.17 * (1 - map) * W, (FLOORS[a].shift + (FLOORS[b].shift - FLOORS[a].shift) * q) * (1 - m) * H, W, H)

  for (const f of FLOORS) {
    const p = parts.get(f.i)
    const near = Math.abs(pos - f.i)
    if (!p) { f.shell.visible = m > 0.02 || near < 3.2; continue }
    f.lit += ((m > 0.3 || near < 0.55 ? 1 : 0.3) - f.lit) * settle(5)
    p.on.value = f.lit
    p.group.visible = m > 0.02 || near < (phone ? 3.2 : 2.2)
    if (near < 1.4 || m > 0.05) {
      run(p, clock, dt)
      if (p.covers) for (const s of p.screens) {
        s.mat.uniforms.t.value = clock
        s.mat.uniforms.map.value = p.covers[(s.k + (s.u.hit > 0 ? Math.floor(s.u.hit * 40) : Math.floor(clock / 5))) % p.covers.length]
      }
    }
  }
  if (cab) {
    const pull = T.MathUtils.clamp(pos - lift, -1, 1)
    swayV += ((-sway * 60 - swayV * 5) + (calm ? 0 : pull * 3.2)) * dt
    sway += swayV * dt
    cab.group.position.set(-5, lift * PITCH + 0.02, 2.35)
    cab.group.rotation.set(sway * 0.35, 0, sway * 0.6)
    const me = cab.nodes.krishna?.userData
    if (me && !calm) {
      me.push = pull * 0.09
      if (Math.abs(pull) > 0.25) riding = true
      else if (riding && Math.abs(pull) < 0.03) { riding = false; me.wake = 1 }
    }
    dress(dt)
    run(cab, clock, dt)
  }
  fetchNear()
  flyBits(dt)
  breeze(dt)
  if (ground) ground.group.visible = m > 0.02 || pos < 2.2
  gl.render(scene, cam)

  if (mapTo) placeTags()
  if (!busy && parts.size > 1 && raw < 0.25 && !calm) {
    seen++
    if (raw > 0.024) slow++
    if (seen >= 90) {
      if (slow > 45 && ratio > 0.75) { ratio = Math.max(0.75, ratio * 0.8); measure(); gl.render(scene, cam) }
      seen = slow = 0
    }
  }
}

const tags = [...document.querySelectorAll('#tags a')]
function placeTags() {
  tags.forEach((el, i) => {
    spot.set(phone ? 3.4 : 4.5, FLOORS[i].z + 1.8, 0).project(cam)
    const x = Math.min(W - el.offsetWidth - 8, Math.max(8, ((spot.x + 1) / 2) * W))
    el.style.transform = `translate(${x}px,${((1 - spot.y) / 2) * H - el.offsetHeight / 2}px)`
  })
}
function showMap(on) {
  mapTo = on ? 1 : 0
  document.body.classList.toggle('mapping', on)
  if (on) everything = true
  $('#tags').inert = !on
  $('#map').setAttribute('aria-pressed', String(on))
  $('#map').textContent = on ? 'Close map' : 'Map'
  if (on) document.body.classList.remove('away')
  paint(FLOORS[on ? 0 : Math.max(0, active)])
}
$('#map').onclick = () => {
  if (!mapTo && document.body.classList.contains('away')) scrollTo(0, stops[LAST])
  showMap(!mapTo)
}
$('#here').onclick = () => showMap(!mapTo)

function go(id) {
  const f = FLOORS.find((x) => x.id === id)
  if (!f || listing()) return false
  const far = Math.abs(f.i - pos) > 3
  scrollTo({ top: stops[f.i], behavior: calm || far ? 'instant' : 'smooth' })
  if (far && !calm) pos = lift = f.i + Math.sign(pos - f.i) * 1.2
  history.replaceState(null, '', '#' + id)
  f.el.querySelector('h1,h2').tabIndex = -1
  f.el.querySelector('h1,h2').focus({ preventScroll: true })
  return true
}
addEventListener('click', (e) => {
  const a = e.target.closest?.('a[href^="#"]')
  if (a) {
    if (mapTo) showMap(false)
    if (go(a.hash.slice(1))) e.preventDefault()
    return
  }
  if (mapTo) { if (!e.target.closest('button')) showMap(false); return }
  if (listing() || e.target.closest?.('a,button,.words,.band,dialog,header')) return
  if (!calm) click(e.clientX, e.clientY)
})

const ray = new T.Raycaster()
const mouse = new T.Vector2()
function find(x, y, everything) {
  const p = parts.get(active)
  if (!p || !gl) return null
  ray.setFromCamera(mouse.set((x / W) * 2 - 1, 1 - (y / H) * 2), cam)
  const from = everything ? [p.group] : p.things.slice()
  if (cab) from.push(everything ? cab.group : cab.nodes.krishna)
  return ray.intersectObjects(from.filter(Boolean), true)[0] || null
}
const owner = (hit) => { const u = hit?.object.parent.userData.boss; return u?.poke ? u : null }
function prod(u, floor, where) {
  if (u.hit > 0.25) return
  u.hit = 1
  u.wake = u.nap = 0
  const f = FLOORS[active]
  burst(where, floor, [f.accent, '#ffffff', f.text, '#ffd23f'], 14)
  if (['burst', 'flash', 'shake'].includes(u.poke)) shake = 0.05
}
function click(x, y) {
  const hit = find(x, y, true)
  if (!hit) return
  const p = parts.get(active), base = FLOORS[active].z + 0.12
  let u = owner(hit)
  if (!u) {
    let best = coarse ? 44 : 14
    for (const n of p.things) {
      spot.copy(n.userData.mid).setY(n.userData.mid.y + FLOORS[active].z).project(cam)
      const d = Math.hypot(((spot.x + 1) / 2) * W - x, ((1 - spot.y) / 2) * H - y)
      if (d < best) { best = d; u = n.userData }
    }
  }
  if (u) return prod(u, base, hit.point)
  burst(hit.point, base, [FLOORS[active].accent, '#ffffff'], 7, 0.6)
  for (const n of p.things) if (n.userData.hit <= 0 && n.userData.wait <= 0) n.userData.wait = 0.02 + n.userData.mid.distanceTo(spot.copy(hit.point).setY(hit.point.y - FLOORS[active].z)) * 0.13
}
const coarse = matchMedia('(pointer:coarse)').matches
let looked = 0
function hover(e) {
  if (e.timeStamp - looked < 90) return
  looked = e.timeStamp
  hot = calm || mapTo || !e.target.closest || e.target.closest('a,button,.words,.band,dialog,header,nav') ? null : owner(find(e.clientX, e.clientY, false))
  document.body.classList.toggle('hot', !!hot)
}
addEventListener('keydown', (e) => { if (e.key === 'Escape' && mapTo) showMap(false) })
if (matchMedia('(hover:hover)').matches) addEventListener('pointermove', (e) => { if (calm) return; hover(e); tx = (e.clientX / innerWidth) * 2 - 1; ty = (e.clientY / innerHeight) * 2 - 1 }, { passive: true })
let width = innerWidth
addEventListener('resize', () => { if (innerWidth !== width || !phone) { width = innerWidth; measure() } })
document.fonts?.ready.then(measure)
new ResizeObserver(() => measure()).observe(document.querySelector('main'))

let cab = null, ground = null
const slab = new T.BoxGeometry(8.4, 0.25, 6.4), lid = new T.BoxGeometry(8.4, 0.25, 6.4), back = new T.BoxGeometry(8.2, 3.7, 0.2), side = new T.BoxGeometry(0.2, 3.7, 6.2)
if (gl) for (const f of FLOORS) {
  f.shell = new T.Group()
  const wall = new T.Color(f.background).multiplyScalar(0.62), edge = new T.Color(f.background).lerp(new T.Color('#e9e2d6'), 0.6).multiplyScalar(0.72)
  const add = (g, c, x, y, z) => { const m = new T.Mesh(g, new T.MeshBasicMaterial({ color: c })); m.position.set(x, y, z); f.shell.add(m) }
  add(slab, edge, -0.05, -0.125, -0.05)
  if (f.i < LAST) { add(lid, edge, -0.05, 3.825, -0.05); add(back, wall, -0.1, 1.85, -3.1); add(side, wall.clone().multiplyScalar(0.8), -4.1, 1.85, 0) }
  f.shell.position.y = f.z
  scene.add(f.shell)
}
let busy = 0, everything = false
const saver = navigator.connection?.saveData || coarse
const quiet = (p) => p.catch((e) => console.error(e))
async function place(f) {
  if (f.asked) return
  f.asked = true
  busy++
  try {
    const mine = await load(f.model)
    mine.group.position.y = f.z
    parts.set(f.i, mine)
    scene.remove(f.shell)
    if (f.i === active) { active = -1; enter(f.i) }
  } catch (e) {
    console.error(e)
  }
  busy--
}
let groundAsked = false
function fetchNear() {
  if (busy > 1 || !cab) return
  if (!groundAsked && (pos < 2.6 || everything)) { groundAsked = true; quiet(load('base').then((p) => (ground = p))) }
  let best = null, gap = everything || !saver ? 99 : 2.6
  for (const f of FLOORS) {
    const d = Math.abs(f.i - pos) - (f.i > pos ? 0.4 : 0)
    if (!f.asked && d < gap) { gap = d; best = f }
  }
  if (best) place(best)
}

let closet = null, worn = '', fresh = 1
async function outfits() {
  const w = await load('wear')
  for (const n of Object.values(w.nodes)) {
    const u = n.userData
    u.boss = cab.nodes.krishna.userData
    if (u.parent) continue
    u.home.set(0, 0, 0)
    n.position.set(0, 0, 0)
    n.visible = false
    cab.nodes[u.name.endsWith('.r') ? 'krishna.r' : 'krishna.h'].add(n)
  }
  scene.remove(w.group)
  closet = w
}
function dress(dt) {
  if (!closet) return
  const id = FLOORS[Math.round(pos)].id
  if (id !== worn && Math.abs(pos - lift) < 0.35) {
    worn = id
    fresh = 0
    let any = false
    for (const n of Object.values(closet.nodes)) if (!n.userData.parent) any = (n.visible = n.userData.name.split('.')[0] === id) || any
    if (any && !calm) burst(cab.nodes['krishna.h'].getWorldPosition(new T.Vector3()).add(new T.Vector3(0, 0.6, 0.2)), cab.group.position.y + 0.1, ['#ffffff', FLOORS[Math.round(pos)].accent], 9, 0.5)
  }
  fresh = calm ? 1 : Math.min(1, fresh + dt / 0.45)
  const k = fresh - 1, s = Math.max(0.01, 1 + 2.7 * k * k * k + 1.7 * k * k)
  for (const n of Object.values(closet.nodes)) if (!n.userData.parent && n.visible) n.scale.setScalar(s)
  run(closet, clock, 0)
}

async function start() {
  measure()
  if (location.hash) { const f = FLOORS.find((x) => '#' + x.id === location.hash); if (f) scrollTo({ top: stops[f.i], behavior: 'instant' }) }
  pos = lift = where()
  if (pos > 0.3) intro = 0
  requestAnimationFrame(frame)
  const order = [...FLOORS].sort((a, b) => Math.abs(a.i - pos) - Math.abs(b.i - pos))
  await Promise.all([quiet(load('lift').then((p) => (cab = p))), place(order[0]), place(order[1])])
  sharpen()
  $('#load').classList.add('done')
  document.body.dataset.ready = 'yes'
  if (cab) quiet(outfits())
}
let started = false
addEventListener('view', () => {
  if (!gl) return
  if (listing()) { if (mapTo) showMap(false); return }
  measure()
  const f = FLOORS.find((x) => '#' + x.id === location.hash)
  if (f) scrollTo({ top: stops[f.i], behavior: 'instant' })
  if (!started) { started = true; start() }
  else { pos = lift = where(); active = -1 }
})
if (gl && !listing()) { started = true; start() }
else document.body.dataset.ready = 'yes'
