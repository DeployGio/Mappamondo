---
name: video-mappamondo
description: Crea un video Mappamondo che funziona (giro del mondo "stile Cartografo", Italia ultima), dal tema al video provato e controllato. Usala per il copione della notte o quando Gio chiede un video.
---

> **Gio 28/12 02:21:** le regole di FORMA di questa skill (giro di paesi, Italia ultima, nessuna intro, domanda finale)
> NON valgono più: regia libera, vedi `formati-globo` e `docs/claude-qui.md`. Valgono solo i controlli di qualità (foto, voce, prova, fotogrammi).

> **Gio 28/12:** da questa notte i video del giorno sono format NUOVI: si parte da `.claude/skills/formati-globo/SKILL.md`.
> Di questa skill valgono qualità, foto, controlli, voce e pubblicazione; il format "X di ogni paese" non si usa più finché Gio non lo richiede.


# Fare un video Mappamondo

Il canale fa **un solo tipo di video: il giro del mondo come "La razza di cane di ogni paese" e "Gli animali più
pericolosi di ogni paese"** (Gio 21/12, i video con più views): foto vere ritagliate che compaiono con il pop SOPRA il
loro paese (o regione), più cose per paese, globo che gira veloce all'inizio, camera che zooma sul paese e vola
veloce e fluida al paese dopo. NIENTE immagine grande al centro, niente disegni AI "cartografo". Niente vero o falso, niente quiz, niente indovina.

Il video lo monta il motore (repo pubblico DeployGio/Motore-2D), che non ha regole di canale.
Le regole stanno qui. Questa skill vale sopra tutto il resto del repo (i lavori vecchi
nella cronologia git non valgono più: non seguirli).

Skill da usare insieme a questa: `idee-giro-del-mondo` (quale tema scegliere) e
`animazioni-giro-del-mondo` (se un video ha bisogno di un'animazione in più nel motore).

**Modello (Gio 22/12 "perfetto, da domani tutti così"): la prova "La meraviglia naturale di ogni paese" (`data/prove/20261221-prova-meraviglie-naturali.json`).**
Ogni video come quello: niente intro, camera fluida, 1-3 cose per paese, cornice scelta per il tema, tutte le foto giuste,
(oggi sempre ritagliate, senza cornice) e nei paesi grandi la camera che va da un elemento all'altro sul posto vero (campo `"dove"`). Cambia solo il tema.

## 1. Il tema
- **Prima di scrivere: 10 idee diverse** (temi mai fatti), scegli la più interessante, quella che fa dire "davvero?"
  (misteri, record, cose strane, luoghi incredibili battono gli elenchi banali). Scrivi le 10 e la scelta nel campo `"angolo"`.
- Un tema semplice che tutti riconoscono e che si disegna bene (fiabe, mezzi di trasporto,
  animali, piatti, sport, feste, mestieri, giochi, vestiti...). Emozione forte e "wow" a ogni tappa.
- **Mai ripetuto**: controlla `data/storico.json`, `data/in_uscita.json` e `data/in_attesa.json`.
  Il validatore blocca i temi già fatti: se dice "idea già fatta", cambia tema.
- **Categoria** (`"famiglia"`: animali, cibo, trasporti, fiabe, sport, feste, musica, vestiti...)
  mai uguale a uno degli ultimi 6 video (il validatore la blocca).
- I numeri: "Gli animali più pericolosi di ogni paese" 22.800 views, "La razza di cane di ogni
  paese" 6.700. Con l'Italia alla fine ~8.300 di media, senza ~1.500. Elenchi telegrafici 1.000-1.400.

## 2. Il testo
- **NIENTE intro né titolo** (Gio 21/12): la prima frase è già il primo paese ("Il Giappone ha Hashima, ...").
- Una frase a tappa, veloce: "<Paese> ha <cosa>" (Gio 21/12: nessun obbligo di spiegare, ritmo veloce come
  "La razza di cane di ogni paese"). Mezza frase in più solo quando c'è un fatto davvero sorprendente
  ("Il Giappone ha Momotaro, il bambino nato da una pesca."). Il nome della cosa arriva subito dopo il paese.
- **Più elementi per tappa (Gio 21/12):** da 1 a 3 elementi, VARIATI nello stesso video (alcuni paesi 1, altri 2 o 3).
- **Video delle 16:00 = "elenco lungo" (Gio 24/12, dal 25/12):** il video delle 12 resta come sopra (1-3); quello delle 16
  elenca PIÙ cose per paese, con numeri a caso da 1 a 5 che cambiano sempre (es. 2, 3, 1, 1, 5, 1, 2...), e l'**Italia sempre
  con 3-5 cose**. La voce le nomina tutte di fila, veloce; al massimo un fatto breve su una sola. Tieni ~55-60 s: con più cose
  per paese servono meno paesi (8-10). Con 4-5 cose metti `"dove"` solo se i punti sono lontani tra loro, se no niente `dove`. La voce li nomina tutti; se c'è un fatto,
  si dice su UNO solo, scelto tra quelli ("Gli Stati Uniti hanno il T-rex, il Triceratopo e lo Stegosauro: il T-rex
  aveva denti grandi come banane."). Ogni tappa ha almeno un elemento. In questo caso metti `"una_alla_volta": false`:
  il motore li mostra tutti insieme, più piccoli e interi, e la camera si allontana se serve.
- **Tappe di ogni scala:** paese per paese, regione per regione, continente per continente: la tappa è l'unità scelta
  per quel video (`"scala"`: mondo, continente, paese).
- 11-13 paesi in ordine sparso, almeno 3 continenti, ogni paese una volta sola (niente loop).
- **Italia sempre ultima** ("E l'Italia ha..." 1-2 cose).
- **Domanda finale a tema** dopo l'Italia ("Qual è la tua fiaba preferita?") + "Scrivilo nei commenti.".
  Scritta uguale anche nel campo `"domanda_finale"`: il motore la anima mentre il mappamondo si allontana.
- Circa 55 s, max 147 parole. Ogni fatto controllato su 2 fonti.
- Pronuncia: ogni nome straniero o difficile in `data/pronuncia.json` (scritto come si legge in italiano).

## 3. Il copione (file)
Salva in `data/copioni_pronti/AAAAMMGG-1200-slug.json` (data del giorno di uscita: la notte scrive per lo stesso giorno, esce alle 12).
Campi obbligatori al primo livello:

```
"formula": "B", "stile": "ritaglio", "controlli": true, "presentazione": "elenco", "scala": "mondo",
"famiglia": "...", "domanda_finale": "...", "camera_fluida": true, "una_alla_volta": false
```
`camera_fluida`: voli morbidi e camera ferma sul paese mentre escono le foto (Gio 21/12, sempre).
**Foto sempre senza sfondo (Gio 22/12): `"stile": "ritaglio"` in ogni video**, in HD (il motore lo fa da solo con
`foto_hd` e `foto_trasparenti` in `config.yaml`). Niente più cornici (cartolina, quadrato, cerchio).
Scegli cose che si ritagliano bene: un oggetto solo, intero, ben staccato dallo sfondo. Per luoghi e paesaggi cerca il
monumento o l'edificio, non il panorama. `"bordo": false` in un elemento accetta una foto col soggetto che tocca il bordo.
NON mettere `cartografo`, `una_alla_volta: true`, `foto: "ai"`, `stile_immagini` (sono lo stile vecchio con l'immagine al centro).
In `config.yaml` `atlante_centrato: false`.

Ogni elemento (1-5 per tappa, compaiono sopra il paese quando la voce li nomina):
- `"nome"` in italiano, come lo dice la voce;
- `"cerca"` in inglese preciso (foto vera da Wikimedia Commons) + 1-2 `"alternative"`;
- `"nota"` facoltativa: 1-3 parole in giallo accanto alla foto ("NON ABBAIA", "IL PIÙ PICCOLO");
- `"anim": "pop"`;
- `"dove": [lon, lat]` (Gio 22/12, regia): il punto vero dove si trova la cosa. Mettilo a TUTTI gli elementi delle tappe con
  2-3 elementi in paesi grandi (Cina, USA, Australia, Italia, Brasile, Russia...): la camera va da uno all'altro e la foto sta
  sopra il suo punto con uno spillo. Punti lontani almeno ~1° tra loro. Nelle tappe con 1 elemento non serve.
- `"verso"` facoltativo: solo suoni chiari e famosi ("cat meow", "horse neigh"). Nel dubbio niente verso.
- `"suono"`: effetto a tema dalla libreria del motore, **da 3 a 7 elementi per video**, dove la cosa ha un suo suono
  (soldi `money-coins-pour`, acqua `props-splash`, ingranaggi `mechanical-ratchet-heavy`, mistero `bass-sub-drop-medium`).
  Voli, arrivi e pop li mette già il motore. Si cercano con `python3 ../motore/suoni/suoni.py cerca <parola inglese>`;
  come sceglierli: skill `suoni-video` del motore (`../motore/.claude/skills/suoni-video/SKILL.md`), da leggere ogni volta.

**La canzone (`"musica"` in `copione`, mai vuota, mai uguale agli ultimi 2 video):** si sceglie per il tema.
- curiosità, cibo, animali, sport, feste: `Energica-02`, `Energica-04`, `Energica-08`, `Energica-10`
- luoghi, viaggi, record, trasporti: `Energica-06`, `Energica-07`, `Space Walk`
- mistero, leggende, posti strani: `Mountain-King` (cresce piano fino al finale), `Gnossienne`
- natura, paesaggi, cose dolci: `Gymnopedie`, `Morning-Mood`
Gio può cambiare questo elenco: si aggiorna qui.

Validazione (dalla cartella del repo Mappamondo, con il motore clonato accanto):
`CANALE_DIR=$PWD python3 ../motore/scripts/valida_atlante.py data/copioni_pronti/<file>.json`
Correggi tutti gli errori e quasi tutti gli avvisi.

## 4. La prova (obbligatoria)
Lancia la prova del motore:
`gh api -X POST repos/DeployGio/Motore-2D/actions/workflows/monta.yml/dispatches -f ref=main -f "inputs[canale]=mappamondo" -f "inputs[prova]=data/copioni_pronti/<file>.json" -f "inputs[regioni]=1"`
(il copione deve essere già su main del repo Mappamondo; 15-30 min).
- Se un'altra prova parte dopo la tua, la tua viene annullata: controlla che non sia `cancelled` e rilanciala.
- Scarica `motore-prova-*.mp4` dalla release in bozza `anteprime-nascoste` del repo Mappamondo (Gio 24/12: è nascosta,
  `releases/tags/...` NON la trova, si cerca nell'elenco:
  `gh api "repos/DeployGio/Mappamondo/releases?per_page=100" --jq '.[]|select(.tag_name=="anteprime-nascoste")|.assets[]|[.id,.name]|@tsv'`,
  poi `gh api -H "Accept: application/octet-stream" repos/DeployGio/Mappamondo/releases/assets/<id> > prova.mp4`), estrai un fotogramma
  ogni 2 s (ffmpeg) e GUARDALI tutti:
  1. ogni foto è la cosa giusta, intera, ben ritagliata (se una foto non si trova, cambia paese o togli la tappa);
  2. niente immagini tagliate, piccole o coperte, tutto centrato;
  3. il paese si colora e l'immagine esce SOLO quando la voce li nomina;
  4. nomi pronunciati bene;
  5. nessun paese ripetuto, Italia ultima, il video non sta mai fermo.
- La prova serve a renderlo **migliore**, non solo a togliere errori: foto più chiare,
  una cosa più sorprendente al posto di una banale, una spiegazione più curiosa, un suono vero dove manca,
  un paese più famoso al posto di uno che non si riconosce.
- **Una sola prova in più** per confermare. Se una tappa è ancora sbagliata, togli la tappa.
  Mai far uscire un video con un errore visto.
- **Foto mancanti (Gio 21/12, errore da non ripetere MAI):** cerca nel log della prova
  `gh api repos/DeployGio/Motore-2D/actions/runs/<id>/logs` (zip) le righe `CONTROLLO FOTO MANCANTE`. Per ognuna CAMBIA
  PAESE (o cosa) con uno che ha foto sicure su Commons e rifai la prova. Mai un riquadro colorato col nome al posto della foto.

## 5. Uscita
- Uscita fissa: **due video al giorno, alle 12:00 e alle 16:00** (Zurigo, Gio 23/12; temi e categorie diversi tra loro). Il copione su main + workflow `giornaliero.yml`:
  il motore lo monta e lo mette in `data/in_uscita.json`, e "Pubblica all'orario" lo carica alle 12
  (YouTube e TikTok via Buffer).
- Video extra chiesti da Gio "adesso": dopo il montaggio, metti la sua voce in `data/in_uscita.json` con
  l'ora di adesso e lancia `pubblica.yml`. Un extra non deve MAI togliere il posto al video delle 12.

## 6. Lezioni
I miglioramenti si fanno a mano, quando Gio ne parla nella discussione Mappamondo (sue idee, video che manda,
prove). Ogni miglioramento deciso lì si scrive qui in una riga, così ogni video dopo parte già migliore.
La notte non aggiunge lezioni da sola.
- Il controllo usa `cerca` in inglese: scrivilo preciso (le ricerche generiche danno foto sbagliate).
- Globo che gira all'inizio è già nel motore: non servono campi. Il titolo animato esce solo se la prima frase non è un paese: non metterlo.
- Note gialle corte (max ~14 lettere, "VUOTA DAL 1974"): quelle lunghe escono tagliate sul bordo.
- Luoghi: foto in cartolina; evita posti poco fotografati (Houtouwan in Cina non aveva foto): scegli posti famosi.
- Foto Commons: per vestiti e oggetti indossati cerca la PERSONA che li indossa ("man wearing kilt Scotland"), non l'oggetto da solo; cappelli e copricapi da soli (bombetta, non la) escono sbagliati: meglio evitarli.
- Suoni (Gio 22/12): il globo che scorre a ogni volo e un solo pop, sempre uguale, li mette il motore (`suono_globo`, `suono_popup` in `config.yaml`). Video a 60 fps.
- Ritagli: nella prova leggi nel log le righe `Ritaglio` e `CONTROLLO SENZA RITAGLIO` e guarda ogni foto da vicino: piatti bianchi, vetro e pesce crudo si ritagliano male (per il fugu meglio il pesce intero), e attenzione alle persone dietro l'oggetto.
- Due cose nella stessa frase: quella con la spiegazione va per ultima, se no la seconda foto resta meno di un secondo.
