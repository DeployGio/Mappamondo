# Il Mappamondo: lavoro della notte (e dei video chiesti da Gio)

**Gio 20/12 23:06:** questo repo serve per pubblicare e contiene le skill per fare il video del canale.
Ogni giorno escono **tre video, alle 12:00, 16:00 e 19:00** (Zurigo, Gio 28/12 00:50, da oggi 28/12).
**Gio 28/12 00:07 (vale da questa notte, SUPERA i giri "X di ogni paese"):** solo video DIVERSI, format nuovi che possono
andare, seguendo `.claude/skills/formati-globo/SKILL.md`. Copertina adattata al format. Ogni video fatto apposta per la sua idea:
stile, regia, animazioni 2D, transizioni, attrezzi nuovi se servono. Esce solo un video fatto bene, senza errori.
Le regole vecchie (vero o falso, quiz, 2-3 video al giorno, orari 9/10/13/18, scorte) sono in
`archivio/` e NON valgono più.

## Ogni notte (in quest'ordine)
1. `git pull`.
2. Scrivi **3 copioni** per OGGI, il giorno che inizia con questa notte (escono lo stesso giorno: file `AAAAMMGG-1200-slug.json`,
   `AAAAMMGG-1600-slug.json` e `AAAAMMGG-1900-slug.json` con la data di oggi), con TRE FORMAT (e look) DIVERSI tra loro e diversi dai giorni prima, seguendo
   **alla lettera** `.claude/skills/formati-globo/SKILL.md` (molte idee, scegli la migliore, attrezzi, copertina, controlli).
   Qualità e controlli di `.claude/skills/video-mappamondo/SKILL.md` restano validi (foto, voce, 60 fps, niente errori).
   Niente copioni di riserva o in anticipo: solo i tre di oggi.
3. Commit e push su `main` (se rifiutato: `git pull --rebase` e riprova).
4. Se il format ha bisogno di un attrezzo che il motore non ha, costruiscilo nel motore (vedi formati-globo, "Attrezzi nuovi").
   Lancia la prova del motore per ognuno dei tre (una alla volta: una prova nuova annulla quella in coda) e controlla i fotogrammi (skill, punto 4). Correggi, al massimo una prova in più,
   push delle correzioni.
   Se dopo le prove un video ha ancora errori, NON esce: usa per quell'orario un format che ha già un attrezzo provato.
5. Se i copioni usano solo attrezzi già su `main` del motore, avvia il workflow dei video: `gh api -X POST repos/DeployGio/mappamondo/actions/workflows/giornaliero.yml/dispatches -f ref=main`
   (riempie solo gli orari delle 12, 16 e 19 se sono liberi, quindi è sicuro). Appena montati, i video si caricano
   da soli già programmati per il loro orario su YouTube e TikTok (Gio 23/12).
   Se un copione usa un attrezzo che sta solo nel ramo del motore costruito stanotte, monta quel copione dal ramo:
   `gh api -X POST repos/DeployGio/motore/actions/workflows/monta.yml/dispatches -f ref=<ramo> -f "inputs[canale]=mappamondo" -f "inputs[copione]=<slug>"`
   (stesso caricamento programmato). Poi scrivi nella discussione Mappamondo che c'è un ramo del motore da unire (unisce Gio).
Niente miglioramenti automatici, niente rapporti, niente studio dei concorrenti (Gio 20/12): la notte fa solo
i tre video del giorno, fatti bene e su temi sempre diversi. I miglioramenti si fanno a mano, quando Gio ne parla
nella discussione Mappamondo.

## Regole fisse
- Mai chiavi API, mai `python -m clipping.main` in locale, mai spendere soldi.
- In questo repo non si cambia codice né workflow (`clipping/`, `video/`, `scripts/`, `.github/`): solo copioni, dati e skill.
  Le capacità nuove di montaggio vanno nel motore (DeployGio/Motore-2D) con le sue regole (`docs/regole-motore.md`):
  il motore resta senza regole di canale.
- Mai usare copioni o video vecchi (`archivio/`). Mai toccare gli orari o la coda senza che Gio lo chieda.
- I cambi "per oggi" chiesti da Gio valgono un giorno solo: il giorno dopo tutto torna alle uscite delle 12, 16 e 19.
