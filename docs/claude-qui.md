# Il Mappamondo: lavoro della notte (e dei video chiesti da Gio)

**Gio 20/12 23:06:** questo repo serve per pubblicare e contiene le skill per fare il video del canale.
Ogni giorno escono **due video, alle 12:00 e alle 16:00** (Zurigo, Gio 23/12, dal 24/12): giri del mondo come il modello della skill.
Le regole vecchie (vero o falso, quiz, 2-3 video al giorno, orari 9/10/13/18, scorte) sono in
`archivio/` e NON valgono più.

## Ogni notte (in quest'ordine)
1. `git pull`.
2. Scrivi **2 copioni** per OGGI, il giorno che inizia con questa notte (escono lo stesso giorno: file `AAAAMMGG-1200-slug.json`
   e `AAAAMMGG-1600-slug.json` con la data di oggi), su due temi diversi e di categoria (`famiglia`) diversa, seguendo **alla lettera** la skill
   (dal 25/12: quello delle 12 come il modello, quello delle 16 "elenco lungo" con 1-5 cose a caso per paese e l'Italia con 3-5, vedi skill)
   `.claude/skills/video-mappamondo/SKILL.md` (tema, testo, copione, validazione).
   Per scegliere il tema usa anche `.claude/skills/idee-giro-del-mondo/SKILL.md`.
   Niente copioni di riserva o in anticipo: solo i due di oggi.
3. Commit e push su `main` (se rifiutato: `git pull --rebase` e riprova).
4. Lancia la prova del motore per ognuno dei due (una alla volta: una prova nuova annulla quella in coda) e controlla i fotogrammi (skill, punto 4). Correggi, al massimo una prova in più,
   push delle correzioni.
5. Avvia il workflow dei video: `gh api -X POST repos/DeployGio/mappamondo/actions/workflows/giornaliero.yml/dispatches -f ref=main`
   (riempie solo gli orari delle 12 e delle 16 se sono liberi, quindi è sicuro). Appena montati, i video si caricano
   da soli già programmati per il loro orario su YouTube e TikTok (Gio 23/12).
Niente miglioramenti automatici, niente rapporti, niente studio dei concorrenti (Gio 20/12): la notte fa solo
i due video del giorno, fatti bene e su temi sempre diversi. I miglioramenti si fanno a mano, quando Gio ne parla
nella discussione Mappamondo.

## Regole fisse
- Mai chiavi API, mai `python -m clipping.main` in locale, mai spendere soldi.
- Qui non si cambia codice né workflow (`clipping/`, `video/`, `scripts/`, `.github/`): solo copioni, dati e skill.
  Le capacità nuove di montaggio vanno nel motore (DeployGio/Motore-2D) con le sue regole (`docs/regole-motore.md`):
  il motore resta senza regole di canale.
- Mai usare copioni o video vecchi (`archivio/`). Mai toccare gli orari o la coda senza che Gio lo chieda.
- I cambi "per oggi" chiesti da Gio valgono un giorno solo: il giorno dopo tutto torna alle uscite delle 12 e delle 16.
