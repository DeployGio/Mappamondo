---
name: video-mappamondo
description: Crea un video Mappamondo che funziona (giro del mondo "stile Cartografo", Italia ultima), dal tema al video provato e controllato. Usala per il copione della notte o quando Gio chiede un video.
---

# Fare un video Mappamondo

Il canale fa **un solo tipo di video: il giro del mondo "stile Cartografo"** (Gio 20/12).
I video delle fiabe, del gatto e dei trasporti sono il **minimo di qualità**: ogni video nuovo
è fatto così, o meglio. Niente vero o falso, niente quiz, niente indovina.

Il video lo monta il motore (repo pubblico DeployGio/motore), che non ha regole di canale.
Le regole stanno qui. Questa skill vale sopra tutto il resto del repo (i lavori vecchi in `archivio/`
non valgono più: non seguirli).

Skill da usare insieme a questa: `idee-giro-del-mondo` (quale tema scegliere) e
`animazioni-giro-del-mondo` (se un video ha bisogno di un'animazione in più nel motore).

## 1. Il tema
- Un tema semplice che tutti riconoscono e che si disegna bene (fiabe, mezzi di trasporto,
  animali, piatti, sport, feste, mestieri, giochi, vestiti...). Emozione forte e "wow" a ogni tappa.
- **Mai ripetuto**: controlla `data/storico.json`, `data/in_uscita.json` e `data/in_attesa.json`.
  Il validatore blocca i temi già fatti: se dice "idea già fatta", cambia tema.
- **Categoria** (`"famiglia"`: animali, cibo, trasporti, fiabe, sport, feste, musica, vestiti...)
  mai uguale a uno degli ultimi 6 video (il validatore la blocca).
- I numeri: "Gli animali più pericolosi di ogni paese" 22.800 views, "La razza di cane di ogni
  paese" 6.700. Con l'Italia alla fine ~8.300 di media, senza ~1.500. Elenchi telegrafici 1.000-1.400.

## 2. Il testo
- Titolo breve come intro (max 6 parole: "Le fiabe di ogni paese.") e subito il primo paese.
- Una frase a tappa, veloce: "<Paese> ha <cosa>" (Gio 21/12: nessun obbligo di spiegare, ritmo veloce come
  "La razza di cane di ogni paese"). Mezza frase in più solo quando c'è un fatto davvero sorprendente
  ("Il Giappone ha Momotaro, il bambino nato da una pesca."). Il nome della cosa arriva subito dopo il paese.
- **Più elementi per tappa (Gio 21/12):** una tappa può avere da 1 a 5 elementi. La voce li nomina tutti; se c'è un fatto,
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
Salva in `data/copioni_pronti/AAAAMMGG-1200-slug.json` (data del giorno di uscita).
Copia la forma da `esempi/` qui accanto (`gatto.json`, `trasporti.json`, `fiabe.json` = pubblicato,
youtube.com/shorts/FAw6jvvRkR4). Campi obbligatori al primo livello:

```
"formula": "B", "stile": "ritaglio", "cartografo": true, "una_alla_volta": true, "foto": "ai",
"controlli": true, "presentazione": "elenco", "scala": "mondo", "famiglia": "...", "domanda_finale": "...",
"stile_immagini": "colorful 3D cartoon illustration, full body, centered, soft studio lighting, plain white background, no text"
```

Ogni elemento (1-5 per tappa):
- `"nome"` in italiano, come lo dice la voce;
- `"disegno"` in inglese, preciso e simpatico (colore, posa, dettaglio tipico): "a white Turkish Van cat swimming happily in water";
- `"cerca"` in inglese preciso + 1 alternativa (foto di riserva se il disegno non viene);
- `"anim"` UNA SOLA per tutto il video: `corre` per animali e mezzi, `costruisci` per edifici, `pop` per il resto;
- `"verso"` facoltativo: solo suoni chiari e famosi con nomi semplici ("bicycle bell", "sleigh bells",
  "horse neigh", "cat meow", "klaxon horn"). Niente "car horn", "bus horn", "train horn": nel dubbio niente verso.

Validazione (dalla cartella del repo Mappamondo, con il motore clonato accanto):
`CANALE_DIR=$PWD python3 ../motore/scripts/valida_atlante.py data/copioni_pronti/<file>.json`
Correggi tutti gli errori e quasi tutti gli avvisi.

## 4. La prova (obbligatoria)
Lancia la prova del motore:
`gh api -X POST repos/DeployGio/motore/actions/workflows/monta.yml/dispatches -f ref=main -f "inputs[canale]=mappamondo" -f "inputs[prova]=data/copioni_pronti/<file>.json" -f "inputs[centrato]=1" -f "inputs[regioni]=1"`
(il copione deve essere già su main del repo Mappamondo; 15-30 min).
- Se un'altra prova parte dopo la tua, la tua viene annullata: controlla che non sia `cancelled` e rilanciala.
- Scarica `motore-prova-*.mp4` dalla release `anteprime` del repo Mappamondo, estrai un fotogramma
  ogni 2 s (ffmpeg) e GUARDALI tutti:
  1. ogni disegno è la cosa giusta e nello stesso stile 3D (nel log ogni riga "AI '...'" finisce con "ok");
  2. niente immagini tagliate, piccole o coperte, tutto centrato;
  3. il paese si colora e l'immagine esce SOLO quando la voce li nomina;
  4. nomi pronunciati bene;
  5. nessun paese ripetuto, Italia ultima, il video non sta mai fermo.
- La prova serve a renderlo **migliore**, non solo a togliere errori: disegni più precisi e simpatici,
  una cosa più sorprendente al posto di una banale, una spiegazione più curiosa, un suono vero dove manca,
  un paese più famoso al posto di uno che non si riconosce.
- **Una sola prova in più** per confermare. Se una tappa è ancora sbagliata, togli la tappa.
  Mai far uscire un video con un errore visto.

## 5. Uscita
- Uscita fissa: **un video al giorno alle 12:00** (Zurigo). Il copione su main + workflow `giornaliero.yml`:
  il motore lo monta e lo mette in `data/in_uscita.json`, e "Pubblica all'orario" lo carica alle 12
  (YouTube e TikTok via Buffer).
- Video extra chiesti da Gio "adesso": dopo il montaggio, metti la sua voce in `data/in_uscita.json` con
  l'ora di adesso e lancia `pubblica.yml`. Un extra non deve MAI togliere il posto al video delle 12.

## 6. Lezioni
I miglioramenti si fanno a mano, quando Gio ne parla nella discussione Mappamondo (sue idee, video che manda,
prove). Ogni miglioramento deciso lì si scrive qui in una riga, così ogni video dopo parte già migliore.
La notte non aggiunge lezioni da sola.
- Cose che in un disegno 3D si riconoscono al volo; se un disegno esce sbagliato, rendi il `disegno` più concreto o cambia cosa/paese.
- Il controllo usa `cerca` in inglese: scrivilo preciso (le ricerche generiche danno foto sbagliate).
- Paesi meno zoomati e intro con titolo animato + globo che gira sono già nel motore: non servono campi.
- Il disegno AI a volte risponde "402": il montaggio si allunga (30-60 min). Lanciare la prova subito.
- Nel `disegno` mai nomi che contengono parole comuni: "Giraffatitan" ha dato una giraffa. Descrivi la forma (collo, zampe, colore) invece del nome. Per animali-uccello (Archaeopteryx) scrivi i dettagli che lo distinguono (denti, artigli, coda ossea), altrimenti esce un uccello qualsiasi.
