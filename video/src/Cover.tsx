import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Img, continueRender, delayRender, staticFile} from 'remotion';
import type {Theme} from './Short';

// format (Gio 16/12): ogni format ha la sua copertina, si riconosce a colpo d'occhio
export type CoverProps = {image: string; lines: string[]; tag: string; theme: Theme; format?: 'classico' | 'vero_falso' | 'indovina' | string};

export const defaultCover: CoverProps = {
  image: '', lines: ['LE CAROTE', 'ERANO VIOLA'], tag: 'STORIA VERA',
  theme: {ink: '#F5E9D2', gold: '#E8B24A', red: '#D63A2E', sea: '#0E1B2A', land: '#C4A46C', landEdge: '#785C34', bg: '#181411'},
};

// Copertina 9:16: immagine d'epoca a tutto schermo, 2 righe enormi (l'ultima evidenziata), etichetta in alto.
export const Cover: React.FC<CoverProps> = ({image, lines, tag, theme, format = 'classico'}) => {
  const [handle] = useState(() => delayRender('font-cover'));
  useEffect(() => {
    new FontFace('Montserrat', `url(${staticFile('fonts/Montserrat-ExtraBold.ttf')})`, {weight: '800'}).load()
      .then((f) => {(document.fonts as any).add(f); continueRender(handle);}).catch(() => continueRender(handle));
  }, [handle]);
  const longest = Math.max(...lines.map((l) => l.length), 1);
  const size = Math.min(150, Math.floor(1350 / longest));
  return (
    <AbsoluteFill style={{background: theme.bg}}>
      {image ? <Img src={staticFile(image)} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', filter: 'contrast(1.1) saturate(1.15)'}} /> : null}
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.15) 0%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.55) 62%, rgba(0,0,0,0.92) 100%)'}} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)'}} />
      {format === 'vero_falso' ? (
        <>
          {/* due metà colorate: verde a sinistra, rosso a destra, e i due bottoni grandi */}
          <AbsoluteFill style={{background: 'linear-gradient(100deg, rgba(31,170,80,0.45) 0%, rgba(31,170,80,0.15) 48%, rgba(214,58,46,0.15) 52%, rgba(214,58,46,0.45) 100%)'}} />
          <div style={{position: 'absolute', top: 110, width: '100%', display: 'flex', justifyContent: 'center', gap: 40}}>
            {[['VERO', '#1FAA50', -6], ['FALSO', '#D63A2E', 6]].map(([w, c, r]) => (
              <span key={w as string} style={{background: c as string, color: '#FFFFFF', fontFamily: 'Montserrat', fontWeight: 800, fontSize: 92,
                padding: '18px 44px', borderRadius: 26, border: '8px solid white', transform: `rotate(${r}deg)`,
                boxShadow: '0 16px 40px rgba(0,0,0,0.55)'}}>{w}</span>
            ))}
          </div>
        </>
      ) : format === 'indovina' ? (
        <>
          {/* un grande punto di domanda giallo con l'orologio: si capisce che è un quiz */}
          <div style={{position: 'absolute', top: 120, width: '100%', textAlign: 'center'}}>
            <span style={{background: '#FFE54C', color: '#111111', fontFamily: 'Montserrat', fontWeight: 800, fontSize: 80,
              padding: '16px 46px', borderRadius: 60, border: '8px solid black', letterSpacing: 2,
              boxShadow: '0 14px 36px rgba(0,0,0,0.55)', display: 'inline-block', transform: 'rotate(-3deg)'}}>⏱ INDOVINA!</span>
          </div>
          <div style={{position: 'absolute', top: 470, width: '100%', textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 800,
            fontSize: 520, lineHeight: 1, color: '#FFE54C', WebkitTextStroke: '22px black', paintOrder: 'stroke fill',
            textShadow: '0 20px 60px rgba(0,0,0,0.8)', transform: 'rotate(8deg)'}}>?</div>
        </>
      ) : tag ? (
        <div style={{position: 'absolute', top: 120, width: '100%', textAlign: 'center'}}>
          <span style={{background: theme.red, color: '#FFFFFF', fontFamily: 'Montserrat', fontWeight: 800, fontSize: 54,
            padding: '14px 34px', borderRadius: 14, letterSpacing: 3, boxShadow: '0 10px 30px rgba(0,0,0,0.5)'}}>{tag}</span>
        </div>
      ) : null}
      <div style={{position: 'absolute', bottom: 330, left: 50, right: 50, textAlign: 'center'}}>
        {lines.map((l, i) => (
          <div key={i} style={{
            fontFamily: 'Montserrat', fontWeight: 800, fontSize: size, lineHeight: 1.05, textTransform: 'uppercase',
            color: i === lines.length - 1 ? '#FFE54C' : '#FFFFFF',
            WebkitTextStroke: '14px black', paintOrder: 'stroke fill', textShadow: '0 14px 40px rgba(0,0,0,0.8)',
            transform: `rotate(${i === lines.length - 1 ? -2 : 0}deg)`,
          }}>{l}</div>
        ))}
      </div>
    </AbsoluteFill>
  );
};
