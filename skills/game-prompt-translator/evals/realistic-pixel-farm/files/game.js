const ctx = document.getElementById('c').getContext('2d');
const PAL = { grass: '#6a9a4a', soil: '#8a5a3a', leaf: '#3f7a3a', turnip: '#e8d8e0', hat: '#c0503a', skin: '#e8b890', hen: '#f0e8d8' };
const TILE = 8;
const player = { x: 76, y: 90 };
const hen = { x: 120, y: 40 };
const plots = [];
for (let y = 0; y < 4; y++) for (let x = 0; x < 6; x++) plots.push({ x: 40 + x * 12, y: 30 + y * 12, growth: 0 });
const keys = {};
addEventListener('keydown', e => { keys[e.key] = true; if (e.key === ' ') plant(); });
addEventListener('keyup', e => { keys[e.key] = false; });

function plant() {
  const p = plots.find(p => Math.abs(p.x - player.x) < 8 && Math.abs(p.y - player.y) < 8);
  if (!p) return;
  if (p.growth >= 3) p.growth = 0;
  else if (p.growth === 0) p.growth = 0.01;
}

function update(dt) {
  if (keys.ArrowLeft) player.x -= 40 * dt;
  if (keys.ArrowRight) player.x += 40 * dt;
  if (keys.ArrowUp) player.y -= 40 * dt;
  if (keys.ArrowDown) player.y += 40 * dt;
  for (const p of plots) if (p.growth > 0 && p.growth < 3) p.growth += dt * 0.2;
}

function rect(x, y, w, h, c) { ctx.fillStyle = c; ctx.fillRect(Math.round(x), Math.round(y), w, h); }

function draw() {
  rect(0, 0, 160, 120, PAL.grass);
  for (const p of plots) {
    rect(p.x, p.y, TILE, TILE, PAL.soil);
    const s = Math.floor(p.growth);
    if (p.growth > 0) rect(p.x + 3, p.y + 4 - s, 2, 2 + s, PAL.leaf);
    if (s >= 3) rect(p.x + 2, p.y + 4, 4, 3, PAL.turnip);
  }
  rect(hen.x, hen.y, 5, 4, PAL.hen);
  rect(player.x, player.y, 6, 8, PAL.skin);
  rect(player.x - 1, player.y - 2, 8, 3, PAL.hat);
}

let last = performance.now();
function frame(now) {
  const dt = Math.min((now - last) / 1000, 0.05);
  last = now;
  update(dt); draw(); requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
