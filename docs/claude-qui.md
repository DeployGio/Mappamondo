# Il Mappamondo: lavoro della notte (e dei video chiesti da Gio)

**Gio 20/12 23:06:** questo repo serve per pubblicare e contiene le skill per fare il video del canale.
Ogni giorno esce **un solo video, alle 12:00** (Zurigo): un giro del mondo "stile Cartografo".
Le regole vecchie (vero o falso, quiz, 2-3 video al giorno, orari 9/10/13/18, scorte) sono in
`docs/archivio/` e NON valgono più. `data/regole.md` è storia vecchia: non seguirlo.

## Ogni notte (in quest'ordine)
1. `git pull`. Leggi solo la prima sezione di `data/prossima_notte.md`.
2. Scrivi **1 copione** per il giorno dopo (uscita 12:00) seguendo **alla lettera** la skill
   `.claude/skills/video-mappamondo/SKILL.md` (tema, testo, copione, validazione).
   Per scegliere il tema usa anche `.claude/skills/idee-giro-del-mondo/SKILL.md`.
   Niente copioni di riserva o in anticipo: solo quello del giorno dopo.
3. Commit e push su `main` (se rifiutato: `git pull --rebase` e riprova).
4. Lancia la prova del motore e controlla i fotogrammi (skill, punto 4). Correggi, al massimo una prova in più,
   push delle correzioni.
5. Avvia il workflow dei video: `gh api -X POST repos/DeployGio/mappamondo/actions/workflows/giornaliero.yml/dispatches -f ref=main`
   (riempie solo l'orario delle 12 se è libero, quindi è sicuro).
6. Una riga in cima a `data/prossima_notte.md`: titolo scritto, categoria, cosa evitare domani, lezioni nuove
   (le lezioni vanno anche nella skill, punto 6).

## Giro di miglioramento (ogni 3 giorni)
È notte di giro se in `giro.json` del motore `ultimo_giro` è null o sono passati almeno `ogni_giorni` giorni.
Prima del copione lancia una volta lo studio dei canali simili
(`gh api -X POST repos/DeployGio/motore/actions/workflows/studia.yml/dispatches -f ref=main`) e segui
`docs/giro-miglioramento.md` del motore.

## Regole fisse
- Mai chiavi API, mai `python -m clipping.main` in locale, mai spendere soldi.
- Qui non si cambia codice né workflow (`clipping/`, `video/`, `scripts/`, `.github/`): solo copioni, dati e skill.
  Le capacità nuove di montaggio vanno nel motore (DeployGio/motore) con le sue regole (`docs/regole-motore.md`):
  il motore resta senza regole di canale.
- Mai usare copioni o video vecchi (`data/copioni_vecchi/`). Mai toccare gli orari o la coda senza che Gio lo chieda.
- I cambi "per oggi" chiesti da Gio valgono un giorno solo: il giorno dopo tutto torna all'uscita delle 12.
