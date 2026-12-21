# Il Mappamondo: lavoro della notte (e dei video chiesti da Gio)

**Gio 20/12 23:06:** questo repo serve per pubblicare e contiene le skill per fare il video del canale.
Ogni giorno esce **un solo video, alle 12:00** (Zurigo): un giro del mondo "stile Cartografo".
Le regole vecchie (vero o falso, quiz, 2-3 video al giorno, orari 9/10/13/18, scorte) sono in
`archivio/` e NON valgono più.

## Ogni notte (in quest'ordine)
1. `git pull`.
2. Scrivi **1 copione** per OGGI, il giorno che inizia con questa notte (Gio 21/12: il video fatto di notte esce la mattina stessa alle 12:00; file `AAAAMMGG-1200-slug.json` con la data di oggi) seguendo **alla lettera** la skill
   `.claude/skills/video-mappamondo/SKILL.md` (tema, testo, copione, validazione).
   Per scegliere il tema usa anche `.claude/skills/idee-giro-del-mondo/SKILL.md`.
   Niente copioni di riserva o in anticipo: solo quello di oggi.
3. Commit e push su `main` (se rifiutato: `git pull --rebase` e riprova).
4. Lancia la prova del motore e controlla i fotogrammi (skill, punto 4). Correggi, al massimo una prova in più,
   push delle correzioni.
5. Avvia il workflow dei video: `gh api -X POST repos/DeployGio/mappamondo/actions/workflows/giornaliero.yml/dispatches -f ref=main`
   (riempie solo l'orario delle 12 se è libero, quindi è sicuro).
Niente miglioramenti automatici, niente rapporti, niente studio dei concorrenti (Gio 20/12): la notte fa solo
il video del giorno, fatto bene e su un tema sempre diverso. I miglioramenti si fanno a mano, quando Gio ne parla
nella discussione Mappamondo.

## Regole fisse
- Mai chiavi API, mai `python -m clipping.main` in locale, mai spendere soldi.
- Qui non si cambia codice né workflow (`clipping/`, `video/`, `scripts/`, `.github/`): solo copioni, dati e skill.
  Le capacità nuove di montaggio vanno nel motore (DeployGio/Motore-2D) con le sue regole (`docs/regole-motore.md`):
  il motore resta senza regole di canale.
- Mai usare copioni o video vecchi (`archivio/`). Mai toccare gli orari o la coda senza che Gio lo chieda.
- I cambi "per oggi" chiesti da Gio valgono un giorno solo: il giorno dopo tutto torna all'uscita delle 12.
