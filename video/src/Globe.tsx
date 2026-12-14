import React, {useEffect, useLayoutEffect, useMemo, useRef, useState} from 'react';
import {geoOrthographic, geoPath, geoInterpolate, geoDistance, geoCentroid, geoGraticule10, geoContains} from 'd3-geo';
import {AbsoluteFill, Easing, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import type {Segment, Theme} from './Short';
import {useCountries, shortName, mainPart, frameOf, Sticker, OFFS, BRIGHT, Feature} from './MapScene';

// Mappamondo (Gio 14/12): l'atlante si svolge su un GLOBO 3D. Il rilievo (globe.jpg, equirettangolare,
// scripts/texture_globo.py) è proiettato pixel per pixel in proiezione ortografica su un canvas a metà
// risoluzione; sopra, in SVG con la stessa proiezione d3: reticolo, confini, paesi accesi, nomi e adesivi.
const W = 1080;
const H = 1920;
const CW = 540, CH = 960; // canvas a metà risoluzione (il rilievo è comunque morbido)
const DEG = Math.PI / 180;

type Tex = {w: number; h: number; d: Uint8ClampedArray};
let texCache: Promise<Tex> | null = null;
const loadTex = () => {
  if (!texCache) {
    texCache = new Promise((res, rej) => {
      const img = new Image();
      img.crossOrigin = 'anonymous';
      img.onload = () => {
        const c = document.createElement('canvas');
        c.width = img.width; c.height = img.height;
        const g = c.getContext('2d')!;
        g.drawImage(img, 0, 0);
        res({w: img.width, h: img.height, d: g.getImageData(0, 0, img.width, img.height).data});
      };
      img.onerror = rej;
      img.src = staticFile('globe.jpg');
    });
  }
  return texCache;
};

const useTex = () => {
  const [tex, setTex] = useState<Tex | null>(null);
  const [handle] = useState(() => delayRender('globe texture'));
  useEffect(() => {
    loadTex().then((t) => { setTex(t); continueRender(handle); }).catch(() => continueRender(handle));
  }, [handle]);
  return tex;
};

const GlobeRaster: React.FC<{tex: Tex; lon: number; lat: number; R: number; cy: number}> = ({tex, lon, lat, R, cy}) => {
  const ref = useRef<HTMLCanvasElement>(null);
  useLayoutEffect(() => {
    const c = ref.current;
    if (!c) return;
    const g = c.getContext('2d')!;
    const img = g.createImageData(CW, CH);
    const o = img.data;
    const r = R / 2, cx = CW / 2, cyy = cy / 2;
    const s0 = Math.sin(lat * DEG), c0 = Math.cos(lat * DEG);
    const {w, h, d} = tex;
    const y0 = Math.max(0, Math.floor(cyy - r)), y1 = Math.min(CH, Math.ceil(cyy + r));
    for (let Y = y0; Y < y1; Y++) {
      const py = (cyy - (Y + 0.5)) / r;
      const span = Math.sqrt(Math.max(0, 1 - py * py));
      const x0 = Math.max(0, Math.floor(cx - span * r)), x1 = Math.min(CW, Math.ceil(cx + span * r));
      for (let X = x0; X < x1; X++) {
        const px = ((X + 0.5) - cx) / r;
        const q = 1 - px * px - py * py;
        if (q <= 0) continue;
        const z = Math.sqrt(q);
        const phi = Math.asin(Math.max(-1, Math.min(1, z * s0 + py * c0)));
        let lam = lon * DEG + Math.atan2(px, z * c0 - py * s0);
        // coordinate nella texture (bilineare)
        let u = ((lam / (2 * Math.PI)) + 0.5) * w;
        u = ((u % w) + w) % w;
        const v = (0.5 - phi / Math.PI) * h - 0.5;
        const ui = Math.floor(u), vi = Math.max(0, Math.min(h - 2, Math.floor(v)));
        const fu = u - ui, fv = Math.max(0, Math.min(1, v - vi));
        const u2 = (ui + 1) % w;
        const i00 = (vi * w + ui) * 4, i10 = (vi * w + u2) * 4, i01 = ((vi + 1) * w + ui) * 4, i11 = ((vi + 1) * w + u2) * 4;
        // luce: bordo più scuro + un po' di luce da sinistra in alto
        const light = Math.min(1.08, 0.55 + 0.45 * z + 0.12 * (-px * 0.6 + py * 0.4));
        const k = (Y * CW + X) * 4;
        for (let ch = 0; ch < 3; ch++) {
          const a = d[i00 + ch] * (1 - fu) + d[i10 + ch] * fu;
          const b = d[i01 + ch] * (1 - fu) + d[i11 + ch] * fu;
          o[k + ch] = (a * (1 - fv) + b * fv) * light;
        }
        // bordo antialias
        const edge = Math.min(1, (1 - Math.sqrt(px * px + py * py)) * r * 1.5);
        o[k + 3] = 255 * Math.max(0, edge);
      }
    }
    g.putImageData(img, 0, 0);
  }, [tex, lon, lat, R, cy]);
  return <canvas ref={ref} width={CW} height={CH} style={{position: 'absolute', left: 0, top: 0, width: W, height: H}} />;
};

// cielo stellato fisso (deterministico)
const STARS = Array.from({length: 160}, (_, i) => {
  const a = Math.sin(i * 12.9898) * 43758.5453;
  const b = Math.sin(i * 78.233) * 12345.678;
  return {x: (a - Math.floor(a)) * W, y: (b - Math.floor(b)) * H, r: 1 + ((i * 7) % 3), o: 0.3 + ((i * 13) % 7) / 10};
});

type GStop = {name: string; t0: number; t1: number; items: {label: string; src?: string; t: number}[]; lon?: number; lat?: number; span?: number};

export const GlobeScene: React.FC<{seg: Segment; theme: Theme; countries: string}> = ({seg, theme, countries}) => {
  const features = useCountries(countries);
  const tex = useTex();
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const stops = useMemo(() => {
    if (!features) return [];
    const norm = (x: string) => x.trim().toLowerCase();
    return (seg.stops as GStop[]).map((st) => {
      const f = features.find((x) => norm(x.properties.n) === norm(st.name) || norm(shortName(x.properties.n)) === norm(st.name))
        || (st.lon != null ? features.find((x) => geoContains(x as any, [st.lon!, st.lat!])) : undefined);
      const cam = f ? frameOf(f) : {lon: st.lon || 0, lat: st.lat || 0, span: 20};
      if (st.span) cam.span = st.span;
      const anchor = (f ? geoCentroid(mainPart(f) as any) : [cam.lon, cam.lat]) as [number, number];
      cam.lon = anchor[0]; cam.lat = anchor[1];
      return {...st, f, cam, anchor};
    });
  }, [features, seg.stops]);
  if (!features || !stops.length) return null;
  const t = frame / fps;
  let i = 0;
  while (i + 1 < stops.length && t >= stops[i + 1].t0) i++;
  const st = stops[i];
  const spanOf = (s: number) => Math.max(14, s * 1.35);
  const cur = {lon: st.cam.lon, lat: st.cam.lat, span: spanOf(st.cam.span)};
  // si parte dal globo intero, che gira piano verso la prima tappa
  const prev = i > 0 ? {lon: stops[i - 1].cam.lon, lat: stops[i - 1].cam.lat, span: spanOf(stops[i - 1].cam.span)}
    : {lon: cur.lon + 70, lat: 15, span: 135};
  const fly = i === 0 ? Math.min(1.4, (st.t1 - st.t0) * 0.45) : Math.min(0.9, (st.t1 - st.t0) * 0.45);
  const u = Math.max(0, Math.min(1, (t - st.t0) / fly));
  const e = Easing.inOut(Easing.cubic)(u);
  const ip = geoInterpolate([prev.lon, prev.lat], [cur.lon, cur.lat]);
  const [lon, lat] = ip(e);
  const dist = geoDistance([prev.lon, prev.lat], [cur.lon, cur.lat]) / DEG; // gradi di arco
  // durante il volo la camera si allontana tanto più quanto è lungo il viaggio: si vede il globo girare
  const out = Math.min(130, Math.max(prev.span, cur.span, dist * 1.5));
  const base = prev.span * Math.pow(cur.span / prev.span, e);
  const bump = Math.sin(Math.PI * e);
  const hold = Math.max(0, t - st.t0 - fly);
  const span = (base + (out - Math.max(base, 0)) * bump * (i === 0 ? 0 : 1)) * (1 - Math.min(0.07, hold * 0.025));
  const R = Math.min(2600000, W / (Math.max(span, 1) * DEG) * 0.95);
  const cy = 760;
  const proj = geoOrthographic().rotate([-lon, -lat]).scale(R).translate([W / 2, cy]).clipAngle(90).precision(0.3);
  const path = geoPath(proj);
  const center: [number, number] = [lon, lat];
  const visible = (p: [number, number]) => geoDistance(p, center) < Math.PI / 2 - 0.05;
  const zoomedOut = Math.max(0, Math.min(1, (span - 60) / 60));
  const hl = new Map<string, {color: string; amount: number; nameP: number}>();
  stops.forEach((s, j) => {
    if (!s.f || t < s.t0) return;
    const color = BRIGHT[((seg.seed || 0) + j) % BRIGHT.length];
    const lt = (t - s.t0 - fly * 0.7) * fps;
    const firstItem = s.items.length ? Math.max(s.t0 + fly, s.items[0].t) : s.t1;
    const fade = interpolate(t, [firstItem - 0.05, firstItem + 0.25], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
    const seen = stops.slice(0, j).some((p) => p.name === s.name);
    hl.set(s.f.properties.n, {
      color, amount: interpolate(lt, [0, 6], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) * (s === st ? 1 : 0.6),
      nameP: s === st && !seen ? spring({frame: lt, fps, config: {damping: 11, stiffness: 160}}) * fade : 0,
    });
  });
  const grat = path(geoGraticule10()) || '';
  return (
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 40%, #13233F 0%, #070B16 70%)'}}>
      <svg width={W} height={H} style={{position: 'absolute', opacity: 0.4 + 0.6 * zoomedOut}}>
        {STARS.map((s, k) => <circle key={k} cx={s.x} cy={s.y} r={s.r} fill="white" opacity={s.o} />)}
      </svg>
      {/* alone dell'atmosfera */}
      <div style={{position: 'absolute', left: W / 2 - R * 1.08, top: cy - R * 1.08, width: R * 2.16, height: R * 2.16, borderRadius: '50%',
        background: 'radial-gradient(circle, rgba(120,190,255,0) 88%, rgba(120,190,255,0.45) 92.5%, rgba(120,190,255,0) 100%)'}} />
      {tex ? <GlobeRaster tex={tex} lon={lon} lat={lat} R={R} cy={cy} /> : null}
      <svg width={W} height={H} style={{position: 'absolute'}}>
        <defs>
          <filter id="gShadow" x="-20%" y="-20%" width="140%" height="140%">
            <feDropShadow dx="0" dy="10" stdDeviation="10" floodColor="#000" floodOpacity="0.55" />
          </filter>
        </defs>
        <path d={grat} fill="none" stroke="white" strokeOpacity={0.12 + 0.1 * zoomedOut} strokeWidth={1.2} />
        {features.map((f, k) => (hl.has(f.properties.n) ? null :
          <path key={`b${k}`} d={path(f) || ''} fill="none" stroke="white" strokeOpacity={0.35} strokeWidth={1.4} strokeLinejoin="round" />))}
        {features.filter((f) => hl.has(f.properties.n)).map((f, k) => {
          const h = hl.get(f.properties.n)!;
          if (h.amount <= 0) return null;
          return <path key={`h${k}`} d={path(f) || ''} fill={h.color} fillOpacity={0.88 * h.amount} stroke="white" strokeOpacity={h.amount}
            strokeWidth={4.5} strokeLinejoin="round" filter="url(#gShadow)" />;
        })}
        {features.filter((f) => hl.has(f.properties.n)).map((f, k) => {
          const h = hl.get(f.properties.n)!;
          if (h.nameP <= 0.01) return null;
          const main = mainPart(f);
          const c = geoCentroid(main as any) as [number, number];
          if (!visible(c)) return null;
          const p = proj(c) as [number, number];
          const b = path.bounds(main as any);
          const name = shortName(f.properties.n).toUpperCase();
          const size = Math.max(60, Math.min(170, (Math.min(b[1][0] - b[0][0], W * 0.9) * 0.85) / (name.length * 0.47)));
          const x = Math.max(size * name.length * 0.24 + 20, Math.min(W - size * name.length * 0.24 - 20, p[0]));
          const y = Math.max(180, Math.min(H * 0.6, p[1]));
          return (
            <g key={`n${k}`} transform={`translate(${x},${y}) scale(${0.5 + 0.5 * h.nameP})`} opacity={Math.min(1, h.nameP * 1.5)}>
              <text textAnchor="middle" dominantBaseline="central" fontFamily="Anton, Montserrat" fontSize={size} fill="white"
                stroke="rgba(0,0,0,0.75)" strokeWidth={size * 0.09} paintOrder="stroke" strokeLinejoin="round" letterSpacing={size * 0.03}>{name}</text>
            </g>
          );
        })}
      </svg>
      {stops.flatMap((s, j) => {
        if (t < s.t0 || !visible(s.anchor)) return [];
        const [ax, ay] = proj(s.anchor) as [number, number];
        // gli adesivi seguono lo zoom (più piccoli quando la camera si allontana) e si inclinano verso il bordo del globo
        const k = Math.max(0.35, Math.min(1.2, spanOf(s.cam.span) / span));
        const depth = Math.cos(geoDistance(s.anchor, center));
        const offs = OFFS[Math.min(OFFS.length - 1, s.items.length - 1)] || [];
        const color = BRIGHT[((seg.seed || 0) + j) % BRIGHT.length];
        return s.items.slice(0, 4).map((it, q) => {
          const p = spring({frame: (t - it.t) * fps, fps, config: {damping: 9, stiffness: 170}});
          const bob = Math.sin(t * 2.2 + q * 1.7 + j) * 6;
          const size = (s === st ? 340 : 190) * k * (0.6 + 0.4 * depth);
          const yy = ay + offs[q][1] * k;
          return <Sticker key={`${j}-${q}`} x={ax + offs[q][0] * k} y={(s === st ? Math.max(220, Math.min(1180, yy)) : yy) + bob}
            src={it.src} label={it.label} p={t >= it.t ? p : 0} size={size} tilt={q % 2 ? 4 : -4} color={color} />;
        });
      })}
    </AbsoluteFill>
  );
};
