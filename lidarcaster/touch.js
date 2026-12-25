const key = (type, init) => {
  const e = new KeyboardEvent(type, { bubbles: true, ...init });
  if (init.keyCode && e.keyCode !== init.keyCode) Object.defineProperty(e, 'keyCode', { get: () => init.keyCode });
  document.body.dispatchEvent(e);
};
const start = document.getElementById('start');
const touch = (on) => document.body.classList.toggle('touch', on);
touch(matchMedia('(pointer: coarse)').matches);
addEventListener('pointerdown', (e) => { if (e.pointerType === 'touch') touch(true); });
for (const b of document.querySelectorAll('[data-hold]')) {
  const keyCode = +b.dataset.hold;
  const set = (on) => (e) => {
    e.preventDefault();
    if (on) b.setPointerCapture?.(e.pointerId);
    if (b.classList.contains('on') === on) return;
    b.classList.toggle('on', on);
    key(on ? 'keydown' : 'keyup', { keyCode });
  };
  b.addEventListener('pointerdown', set(true));
  for (const t of ['pointerup', 'pointercancel', 'lostpointercapture']) b.addEventListener(t, set(false));
  b.addEventListener('contextmenu', (e) => e.preventDefault());
}
for (const b of document.querySelectorAll('[data-tap]')) b.addEventListener('click', () => { key('keydown', { code: b.dataset.tap }); b.blur(); });
document.getElementById('go').addEventListener('click', () => start.remove());
document.getElementById('go').focus();
addEventListener('keydown', (e) => { if (e.isTrusted && start.isConnected && ['KeyW', 'ArrowUp'].includes(e.code)) start.remove(); });
