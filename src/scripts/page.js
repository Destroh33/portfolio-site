const $ = (s) => document.querySelector(s)

$('.chips').addEventListener('click', (e) => {
  const b = e.target.closest('button')
  if (!b) return
  for (const x of $('.chips').children) x.setAttribute('aria-pressed', String(x === b))
  $('#games').classList.toggle('won', b.dataset.k === 'won')
  for (const tr of document.querySelectorAll('#games tbody tr')) tr.hidden = !!b.dataset.k && !tr.dataset.tags.split(' ').includes(b.dataset.k)
})
const html = document.documentElement
const show = () => document.querySelectorAll('.views button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.view === html.dataset.view)))
show()
document.addEventListener('click', (e) => {
  const b = e.target.closest?.('[data-view]')
  if (!b || b === html || b.dataset.view === html.dataset.view) return
  const here = document.querySelector('#panel [aria-current]')?.hash.slice(1)
  html.dataset.view = b.dataset.view
  try { localStorage.view = b.dataset.view } catch {}
  show()
  if (b.dataset.view === 'list') {
    e.preventDefault()
    const strip = scrollY > 300 && document.getElementById('list-' + here)
    if (strip) strip.scrollIntoView()
    else scrollTo(0, 0)
  } else if (e.isTrusted) scrollTo(0, 0)
  dispatchEvent(new Event('view'))
})

const player = $('#player')
const box = player.querySelector('div')
document.addEventListener('click', (e) => {
  const b = e.target.closest?.('[data-video]')
  if (!b) return
  const f = document.createElement('iframe')
  f.src = b.dataset.video.replace('youtube.com', 'youtube-nocookie.com') + (b.dataset.video.includes('?') ? '&' : '?') + 'autoplay=1'
  f.title = b.dataset.title + ' video'
  f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'
  f.allowFullscreen = true
  box.replaceChildren(f)
  player.showModal()
})
player.addEventListener('close', () => box.replaceChildren())
player.addEventListener('click', (e) => {
  if (e.target === player || e.target.closest('button')) player.close()
})
