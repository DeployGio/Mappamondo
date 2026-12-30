# Il Mappamondo

Canale YouTube Shorts automatico su mappe e geografia: **3 video al giorno, alle 12:00, 15:00 e 18:00** (Zurigo).
Qui stanno regole, copioni, dati, musiche e pubblicazione. I video li monta DeployGio/Motore-2D.

## Come funziona

1. Circa 2 ore prima di ogni orario parte una sessione Claude che fa solo quel video, seguendo `docs/claude-qui.md`
   e la skill `.claude/skills/formati-globo`: guarda cosa va, sceglie un'idea nuova, scrive copione e animazione, prova e controlla.
2. Il motore monta il video e lo mette nella release in bozza `in-uscita-nascosti` di questo repo.
3. "Pubblica all'orario" lo carica subito su YouTube, programmato per il suo orario; "Bozze TikTok" lo manda su TikTok con Buffer.
4. Se YouTube rifiuta, i workflow "Riprova" riprovano da soli. I video montati si guardano nella release in bozza `anteprime-nascoste`.

## Comandi principali

| Cosa | Dove |
|---|---|
| **Fermare tutto** | `config.yaml` → `attivo: false` |
| Orari, video al giorno, voci, budget | `config.yaml` |
| Provare un copione senza caricare | Motore-2D → Actions → "Monta i video" → campo "prova" |
| Stato, spesa, ultimi video | `DASHBOARD.md` |
| Regole e stile dei video | `docs/claude-qui.md` e `.claude/skills/` |
| Musiche | `music/` (workflow "Aggiungi musiche") |
| Ricollegare YouTube | workflow "Collega YouTube" |

## Cartelle

- `.claude/skills/` come si fanno i video · `docs/claude-qui.md` procedura di ogni sessione
- `clipping/` pubblicazione, statistiche e dashboard · `scripts/` strumenti · `music/` canzoni
- `data/` storico, copioni pronti, views, code di uscita, anteprime

## Secrets (Settings → Secrets and variables → Actions)

`ANTHROPIC_API_KEY` (solo riserva), `PIXABAY_API_KEY`, `YT_CLIENT_ID`, `YT_CLIENT_SECRET`.
