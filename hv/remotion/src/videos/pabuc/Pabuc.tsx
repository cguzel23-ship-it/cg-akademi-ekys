import React, {useLayoutEffect, useRef} from 'react';
import {AbsoluteFill, useCurrentFrame, Audio, staticFile, getInputProps} from 'remotion';
import {Pen, bodyFront, Outfit, INK, Expr} from '../bridge/toon';

// ---------- timing (seconds); retimed to the voice later via props ----------
export const FPS = 30;
const DEF_T = [0, 6, 14, 22, 28, 36, 42, 48, 53, 60];
const props = getInputProps() as {T?: number[]; audio?: string};
export const T: number[] = props.T ?? DEF_T;
export const DURATION = Math.round(T[T.length - 1] * FPS);

const W = 1080, H = 1920;
const sm = (x: number) => { const t = Math.max(0, Math.min(1, x)); return t * t * (3 - 2 * t); };
const lerp = (a: number, b: number, t: number) => a + (b - a) * t;

// ---------- cast (no fez: bare heads / simple caps) ----------
const HASAN: Outfit = {jacket: '#8a5a3a', pants: '#3d4440', boots: '#3a2a20', hat: 'hair', hair: '#2e2018', moustache: '#2e2018', skin: '#f2c9a0'};
const HASAN_OLD: Outfit = {...HASAN, hair: '#cfcac2', moustache: '#d8d3cb', build: 'stout'};
const MUSTERI: Outfit = {jacket: '#2f7a78', pants: '#45403a', boots: '#2b2220', hat: 'cap', cap: '#3a3550', skin: '#ecd0b6'};
const KETHUDA: Outfit = {jacket: '#7a2a3a', pants: '#2f2a35', boots: INK, hat: 'hair', hair: '#6b6560', moustache: '#6b6560', build: 'stout', buttons: '#e8c45a', sash: '#c9a24a'};
const CIRAK: Outfit = {jacket: '#c98a3a', pants: '#3b4a6a', boots: '#3a2a20', hat: 'hair', hair: '#4a3020', build: 'kid', skin: '#f5c9a0'};
const ESNAF = (i: number): Outfit => ({jacket: ['#5a6a3a', '#6a4a7a', '#8a6a3a', '#3a5a7a', '#7a5a4a'][i % 5], pants: '#3d3a40', boots: '#2b2220', hat: i % 2 ? 'cap' : 'hair', cap: ['#4a3a2a', '#2a3a4a'][i % 2], hair: ['#2e2018', '#4a3020', '#1e1a18'][i % 3], skin: ['#f2c9a0', '#ecd0b6', '#c99067', '#ffe2c2'][i % 4]});

const charCache = new Map<string, HTMLCanvasElement>();
const drawChar = (o: Outfit, expr: Expr, mode: 'stand' | 'stroll' | 'march', phase: number, seed: number, look = 0, blink = 0) => {
  const key = JSON.stringify([o, expr, mode, Math.round(phase * 24), seed, Math.round(look * 10), blink > 0.5]);
  let c = charCache.get(key);
  if (c) return c;
  c = document.createElement('canvas'); c.width = 600; c.height = 1000;
  const p = new Pen(c.getContext('2d')!);
  bodyFront(p, o, {mode, expr, phase, seed, look, blink: blink > 0.5, light: -2.2});
  if (charCache.size > 400) charCache.clear();
  charCache.set(key, c);
  return c;
};
const put = (g: CanvasRenderingContext2D, img: HTMLCanvasElement, x: number, footY: number, h: number, flip = false) => {
  const w = h * 0.6;
  g.save(); g.translate(x, footY - h * 0.975);
  if (flip) { g.translate(w, 0); g.scale(-1, 1); }
  // contact shadow
  g.globalAlpha = 0.25; g.fillStyle = '#2a1a10'; g.beginPath(); g.ellipse(w / 2, h * 0.975, w * 0.28, h * 0.02, 0, 0, Math.PI * 2); g.fill(); g.globalAlpha = 1;
  g.drawImage(img, 0, 0, w, h); g.restore();
};

// ---------- pabuç prop ----------
const pabuc = (g: CanvasRenderingContext2D, x: number, y: number, s: number, rot: number, open = 0) => {
  g.save(); g.translate(x, y); g.rotate(rot); g.scale(s, s);
  g.lineJoin = 'round'; g.lineWidth = 7; g.strokeStyle = INK;
  // sole
  g.fillStyle = '#5a3a24'; g.beginPath(); g.moveTo(-70, 20); g.quadraticCurveTo(0, 34 + open * 30, 80, 18); g.lineTo(80, 30 + open * 34); g.quadraticCurveTo(0, 48 + open * 36, -70, 34); g.closePath(); g.fill(); g.stroke();
  // upper (yellow yemeni-style slipper)
  g.fillStyle = '#e0b040'; g.beginPath(); g.moveTo(-70, 20); g.quadraticCurveTo(-60, -20, -10, -24); g.quadraticCurveTo(50, -26, 86, 14); g.quadraticCurveTo(0, 26, -70, 20); g.closePath(); g.fill(); g.stroke();
  g.strokeStyle = '#9a6a18'; g.lineWidth = 4; g.beginPath(); g.moveTo(-30, -14); g.quadraticCurveTo(20, -10, 60, 6); g.stroke();
  g.restore();
};

// ---------- bazaar backdrop ----------
const SHOP_ROOF = 980; // y of flat roofs (dam) in world space
const ink = (g: CanvasRenderingContext2D, w = 6) => { g.lineWidth = w; g.strokeStyle = '#0b0a0c'; g.lineJoin = 'round'; g.stroke(); };
const bazaar = (g: CanvasRenderingContext2D, dusk: number, empty: number) => {
  // sky
  const sky = g.createLinearGradient(0, 0, 0, 1100);
  sky.addColorStop(0, lerpCol('#3e7fd2', '#5a4a8a', dusk)); sky.addColorStop(1, lerpCol('#b8d0ec', '#ffc47c', dusk));
  g.fillStyle = sky; g.fillRect(-600, -400, W + 1200, 1600);
  // far domes / city
  g.fillStyle = lerpCol('#9fb6d0', '#a88a9a', dusk);
  for (let i = -2; i < 8; i++) { const x = i * 260 + 40; g.beginPath(); g.rect(x, 640, 220, 300); g.moveTo(x + 10, 640); g.arc(x + 110, 640, 100, Math.PI, 0); g.fill(); }
  // clouds
  g.fillStyle = '#ffffffcc';
  [[180, 260, 1], [720, 180, 1.3], [1000, 360, 0.8]].forEach(([x, y, s]) => { g.beginPath(); g.ellipse(x, y, 120 * s, 40 * s, 0, 0, 7); g.ellipse(x + 70 * s, y - 25 * s, 80 * s, 45 * s, 0, 0, 7); g.fill(); });
  // shops row
  const cols = ['#d9b48a', '#c98f6a', '#e3c79a', '#b9856a', '#d6a77a', '#c9a06a'];
  for (let i = -2; i < 8; i++) {
    const x = i * 300 - 60, w = 290, top = SHOP_ROOF, bot = 1520;
    g.fillStyle = cols[(i + 20) % 6]; g.beginPath(); g.rect(x, top, w, bot - top); g.fill(); ink(g);
    // roof slab (dam)
    g.fillStyle = '#8a6a4a'; g.beginPath(); g.rect(x - 14, top - 26, w + 28, 30); g.fill(); ink(g);
    // arched opening
    g.fillStyle = '#3a2a22'; g.beginPath(); g.moveTo(x + 40, bot); g.lineTo(x + 40, top + 200); g.arc(x + w / 2, top + 200, w / 2 - 40, Math.PI, 0); g.lineTo(x + w - 40, bot); g.closePath(); g.fill(); ink(g, 5);
    // awning
    const aw = top + 120; g.save(); g.beginPath(); g.moveTo(x - 10, aw); g.lineTo(x + w + 10, aw); g.lineTo(x + w + 40, aw + 90); g.lineTo(x - 40, aw + 90); g.closePath(); g.clip();
    for (let s = 0; s < 12; s++) { g.fillStyle = s % 2 ? '#f1e3c6' : ['#b84a3a', '#3a6a8a', '#5a8a4a'][(i + 20) % 3]; g.fillRect(x - 40 + s * 32, aw, 32, 90); }
    g.restore(); g.beginPath(); g.moveTo(x - 10, aw); g.lineTo(x + w + 10, aw); g.lineTo(x + w + 40, aw + 90); g.lineTo(x - 40, aw + 90); g.closePath(); ink(g, 5);
    // goods: shoes on a shelf (if not emptied)
    if (empty < 0.5 || i !== 2) for (let k = 0; k < 4; k++) pabuc(g, x + 70 + k * 50, bot - 120, 0.32, 0);
  }
  // ground
  g.fillStyle = '#b89a72'; g.fillRect(-600, 1520, W + 1200, 900);
  g.strokeStyle = '#8a7050'; g.lineWidth = 3;
  for (let r = 0; r < 10; r++) for (let c = -4; c < 14; c++) { g.beginPath(); g.ellipse(c * 100 + (r % 2) * 50, 1560 + r * 50, 44, 18, 0, 0, 7); g.stroke(); }
  g.beginPath(); g.moveTo(-600, 1520); g.lineTo(W + 600, 1520); ink(g);
};
const lerpCol = (a: string, b: string, t: number) => {
  const A = parseInt(a.slice(1), 16), B = parseInt(b.slice(1), 16);
  const ch = (s: number) => Math.round(((A >> s) & 255) * (1 - t) + ((B >> s) & 255) * t).toString(16).padStart(2, '0');
  return `#${ch(16)}${ch(8)}${ch(0)}`;
};

// ---------- workshop interior (scene 3) ----------
const workshop = (g: CanvasRenderingContext2D) => {
  g.fillStyle = '#6a4a34'; g.fillRect(-600, -600, W + 1200, H + 1200);
  g.fillStyle = '#7a5a40'; for (let i = 0; i < 9; i++) g.fillRect(i * 130, 0, 6, 1400);
  // shelf with lasts
  g.fillStyle = '#4a3020'; g.fillRect(80, 520, 920, 24); for (let k = 0; k < 7; k++) pabuc(g, 150 + k * 125, 500, 0.45, 0);
  // window light
  g.fillStyle = '#ffe9b0'; g.beginPath(); g.rect(760, 180, 220, 260); g.fill(); ink(g);
  g.fillStyle = '#ffe9b022'; g.beginPath(); g.moveTo(760, 440); g.lineTo(980, 440); g.lineTo(700, 1700); g.lineTo(300, 1700); g.closePath(); g.fill();
  // bench
  g.fillStyle = '#5a3a24'; g.beginPath(); g.rect(160, 1330, 760, 70); g.fill(); ink(g);
  g.fillStyle = '#3a2418'; g.fillRect(-600, 1500, W + 1200, 1200);
};

const Scene: React.FC = () => {
  const frame = useCurrentFrame();
  const ref = useRef<HTMLCanvasElement>(null);
  const t = frame / FPS;
  useLayoutEffect(() => {
    const g = ref.current!.getContext('2d')!;
    g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, W, H);
    const sc = T.findIndex((x, i) => t >= x && t < T[i + 1]);
    const u = (t - T[sc]) / (T[sc + 1] - T[sc]); // 0..1 within scene
    const blink = (s: number) => ((t * 1.7 + s * 0.37) % 2.3 < 0.12 ? 1 : 0);
    const cam = (zoom: number, cx: number, cy: number) => { g.translate(W / 2, H / 2); g.scale(zoom, zoom); g.translate(-cx, -cy); };
    g.save();
    if (sc === 0) { // HOOK: shoe flies onto roof, crowd watches
      cam(lerp(1.15, 1.3, u), 540, 1150);
      bazaar(g, 0, 0);
      for (let i = 0; i < 5; i++) put(g, drawChar(ESNAF(i), u > 0.5 ? 'shock' : 'neutral', 'stand', 0, i + 3, -0.3, blink(i)), 120 + i * 190, 1700, 520, i % 2 === 1);
      const k = sm(u * 1.4); pabuc(g, lerp(200, 640, k), lerp(1500, SHOP_ROOF - 40, k) - Math.sin(k * Math.PI) * 420, 0.9, k * 7.5);
    } else if (sc === 1) { // SETTING: wide bazaar, guild
      cam(lerp(0.85, 1.0, u), lerp(420, 640, u), 1150);
      bazaar(g, 0, 0);
      for (let i = 0; i < 7; i++) put(g, drawChar(ESNAF(i + 2), 'neutral', 'stroll', (t * 0.9 + i * 0.3) % 1, i + 10, 0, blink(i)), ((i * 170 + t * 60 * (i % 2 ? 1 : -1)) % 1500) - 100, 1640 + (i % 3) * 40, 470, i % 2 === 0);
      put(g, drawChar(KETHUDA, 'stern', 'stand', 0, 7, 0, blink(9)), 560, 1760, 620);
    } else if (sc === 2) { // Hasan hurries
      cam(lerp(1.0, 1.12, u), 540, 1150);
      workshop(g);
      put(g, drawChar(HASAN, u < 0.5 ? 'nervous' : 'whistle', 'stand', 0, 2, 0.2, blink(2)), 420, 1560, 760);
      const ny = 1250 + Math.sin(t * 22) * 40; g.strokeStyle = '#d0d4d8'; g.lineWidth = 8; g.beginPath(); g.moveTo(720, ny - 80); g.lineTo(760, ny + 10); g.stroke();
      pabuc(g, 700, 1300, 0.9, 0.1);
    } else if (sc === 3) { // shoe breaks on customer
      cam(lerp(1.05, 1.25, u), 540, 1200);
      bazaar(g, 0, 0);
      const walk = u < 0.6;
      put(g, drawChar(MUSTERI, walk ? 'whistle' : 'shock', walk ? 'stroll' : 'stand', (t * 1.2) % 1, 4, 0, blink(4)), lerp(160, 420, Math.min(u / 0.6, 1)), 1760, 760);
      pabuc(g, lerp(160, 420, Math.min(u / 0.6, 1)) + 300, 1730, 0.7, 0, u > 0.6 ? sm((u - 0.6) * 5) : 0);
    } else if (sc === 4) { // kethüda judges & throws
      cam(lerp(1.0, 0.9, u), 540, 1150);
      bazaar(g, 0, 0);
      put(g, drawChar(MUSTERI, 'stern', 'stand', 0, 4, 0.3, blink(4)), 120, 1760, 620, true);
      put(g, drawChar(KETHUDA, u < 0.55 ? 'stern' : 'grin', 'stand', 0, 7, -0.2, blink(7)), 460, 1780, 700);
      put(g, drawChar(HASAN, u < 0.55 ? 'nervous' : 'shock', 'stand', 0, 2, -0.4, blink(2)), 800, 1760, 640, true);
      if (u < 0.55) pabuc(g, 690, 1400 - Math.sin(u * 20) * 10, 0.75, Math.sin(u * 12) * 0.6, 1);
      else { const k = sm((u - 0.55) / 0.35); pabuc(g, lerp(690, 760, k), lerp(1400, SHOP_ROOF - 40, k) - Math.sin(k * Math.PI) * 380, 0.75, k * 9, 1); }
    } else if (sc === 5) { // deadpan: shop stands, nobody enters
      cam(1.0, lerp(500, 600, u), 1200);
      bazaar(g, 0.25, 1);
      pabuc(g, 760, SHOP_ROOF - 40, 0.75, 9, 1);
      put(g, drawChar(HASAN, 'dazed', 'stand', 0, 2, 0, blink(2)), 620, 1660, 560);
      for (let i = 0; i < 4; i++) put(g, drawChar(ESNAF(i), 'neutral', 'stroll', (t + i * 0.25) % 1, i + 3, 0.6, blink(i)), ((i * 300 + t * 120) % 1600) - 300, 1800, 620, false);
    } else if (sc === 6) { // explanation: roof = notice board, crowd points
      cam(lerp(1.4, 1.1, u), 760, lerp(1000, 1200, u));
      bazaar(g, 0.35, 1);
      pabuc(g, 760, SHOP_ROOF - 40, 0.75, 9, 1);
      for (let i = 0; i < 5; i++) put(g, drawChar(ESNAF(i + 1), i % 2 ? 'laugh' : 'grin', 'stand', 0, i + 20, -0.6, blink(i)), 150 + i * 190, 1760, 560, i % 2 === 0);
    } else if (sc === 7) { // today: idiom card
      bazaar(g, 0.55, 1);
      g.restore(); g.save();
      g.fillStyle = '#0c0806cc'; g.fillRect(0, 0, W, H);
      pabuc(g, 540, 860, 1.6 + 0.1 * u, -0.15 + u * 0.1, 1);
      g.fillStyle = '#e8c26a'; g.font = 'bold 92px Georgia, serif'; g.textAlign = 'center';
      g.globalAlpha = sm(u * 3); g.fillText('“Pabucu dama atıldı”', 540, 1180); g.globalAlpha = 1;
    } else { // callback: old Hasan teaches apprentice
      cam(lerp(1.0, 1.15, u), 540, 1150);
      workshop(g);
      put(g, drawChar(HASAN_OLD, u < 0.6 ? 'stern' : 'grin', 'stand', 0, 2, 0.3, blink(2)), 260, 1560, 760);
      put(g, drawChar(CIRAK, u < 0.6 ? 'neutral' : 'shock', 'stand', 0, 5, -0.3, blink(5)), 700, 1560, 560, true);
      const ny = 1250 + Math.sin(t * 3) * 40; g.strokeStyle = '#d0d4d8'; g.lineWidth = 8; g.beginPath(); g.moveTo(560, ny - 80); g.lineTo(600, ny + 10); g.stroke();
      pabuc(g, 560, 1310, 0.9, 0.1);
    }
    g.restore();
    // flash after hook
    const fa = Math.abs(t - T[1]); if (fa < 0.25) { g.fillStyle = `rgba(255,255,255,${1 - fa / 0.25})`; g.fillRect(0, 0, W, H); }
    // end title
    if (t > T[T.length - 1] - 2.2) { const a = sm((t - (T[T.length - 1] - 2.2)) / 0.8); g.fillStyle = `rgba(12,8,6,${a * 0.85})`; g.fillRect(0, 0, W, H); g.globalAlpha = a; g.fillStyle = '#f1e3c6'; g.font = 'italic 64px Georgia, serif'; g.textAlign = 'center'; g.fillText('Çünkü her şeyin', 540, 900); g.fillText('bir hikâyesi var.', 540, 990); g.globalAlpha = 1; }
  }, [frame]);
  return <canvas ref={ref} width={W} height={H} style={{width: '100%', height: '100%'}} />;
};

export const Pabuc: React.FC = () => (
  <AbsoluteFill style={{background: '#000'}}>
    <Scene />
    {props.audio ? <Audio src={staticFile(props.audio)} /> : null}
  </AbsoluteFill>
);
