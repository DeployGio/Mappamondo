---
name: video-forte
description: Metodo per il video unico del giorno di Mappamondo, dall'idea al controllo dei numeri il giorno dopo, con lo script che mostra cosa va oggi dai concorrenti. Usala per prima, ogni volta che si sceglie un'idea, si scrive un inizio o si giudica una bozza.
---

# Il video forte: come si fa quello del giorno

Un solo video al giorno per canale, fatto lo stesso giorno poche ore prima dell'uscita (Mappamondo: due al giorno, sessioni alle 8 e alle 14, uscite alle 12 e alle 18). Esce da solo (Gio 31/12).
Obiettivo: farne pochi che arrivino a centinaia di migliaia. Nessun canale fa 1 milione ogni volta (12 video su 493 tra i rivali contati il 31/12).

## 1. Guarda cosa va oggi (2 minuti)
`python3 .claude/skills/video-forte/concorrenti.py mappe|roblox|storie --foto foglio.png` (senza PC, senza chiavi).
Scegli i 3 video con più views al giorno e più volte la mediana del loro canale. Per ognuno scrivi una riga: **quale leva usa**.
Si prende la leva, mai l'idea, i personaggi o le frasi. Se un canale piccolo esplode dopo aver cambiato genere, guarda cosa ha cambiato.

## 2. Idea: 20, poi una
La frase giusta è **"[chi conosco già] fa [una cosa assurda ma chiara]"**: "20 regioni a cena, una sola paga". Tieni quella che passa tutte e sei:
1. Si capisce in una frase E in una sola immagine senza audio.
2. Chi guarda ci si ritrova: la sua regione, la sua famiglia, la scuola, i soldi.
3. C'è qualcosa in gioco: qualcuno paga, sparisce, vince, viene scoperto.
4. La fine non si indovina.
5. Fa scrivere un commento da sola ("la mia regione non è così!").
6. Un dato noioso è diventato una scena che tutti conoscono (PIL = chi paga la cena).

## 3. I primi 3 secondi: tre versioni
Fai tre inizi diversi in bozza piccola e mettili uno accanto all'altro. Vince quello che si capisce senza audio.
- Fotogramma 0: il protagonista grande, con un'emozione, e qualcosa che si muove già. Mai titolo, mai globo che gira, mai "sapevate che".
- Entro 3 secondi: chi è, cosa vuole, cosa succede se va male.

## 4. La storia
- UNA storia sola che cresce. Ogni 5-7 secondi cambia qualcosa: un personaggio nuovo, un numero che scende, un guaio più grosso.
- Ogni personaggio ha UN tratto che si vede (nasconde la Ferrari, è fermo nel traffico) e una battuta di 2-5 parole con la sua voce.
- Eliminazione o conto alla rovescia: fa restare.
- Verso i tre quarti la svolta. L'ultima immagine è quasi uguale alla prima, così il video riparte da solo.
- Rileggi il testo e togli ogni frase che, tolta, non cambia la storia.
- I fatti veri si controllano su una fonte; se la scena è inventata, il video lo dice.

## 5. La regia
- Un'inquadratura nuova ogni 1,5-3 secondi; dentro ognuna la camera si muove piano.
- Facce grandi: occhi, palpebre e sopracciglia dicono tutto. Chi non parla reagisce.
- Alterna vicino e lontano, e cambia luce almeno una volta.
- Sottotitoli 1-3 parole, sempre alla stessa altezza, mai sopra una faccia. Voce sempre più alta della musica. 0,3 s di silenzio prima del colpo grosso.

## 6. Bozza, critica, versione dopo
Prima una bozza piccola intera, poi il render vero. Guardala tre volte: senza audio, solo audio, a fotogrammi (uno al secondo).
Per ogni secondo chiediti "qui scorrerei via?". Correggi i 3 punti peggiori, non tutto. Tieni ogni versione (v1, v2, v3).
Non si consegna con: volti tagliati, oggetti che si attraversano, scritte coperte, più di 2 secondi senza niente di nuovo.

## 7. Il giorno dopo
YouTube Studio > video > Coinvolgimento. Annota i due numeri:
| | Resta a guardare | Percentuale guardata | Cosa fare |
|---|---|---|---|
| Forte | 75% o più | 80% o più | rifare la stessa leva con un'altra storia entro 3 giorni |
| Così così | 60-75% | 65-80% | cambiare solo l'inizio (se scorrono) o il centro (se mollano) |
| Debole | sotto 60% | sotto 65% | abbandonare quel tipo di idea |

Riferimenti nostri: 8 miliardi 76% e 79% (76 mila), cinque minuti 76% e 89% (23 mila), paperella 72% e 80% (57 mila); video da 1.200 views: 50-59%. Eccezione: animali pericolosi 54% e 26 mila.
Le soglie sono un'ipotesi fatta su 8 video: aggiornarle quando ce ne sono di più.

## La qualità minima (Gio 31/12 14:46)
"Voglio come minimo la qualità dei video che abbiamo fatto bene e di quelli che fanno gli altri". Tecnica: quella dei video che vanno meglio (Gio 18:22),
e ogni video deve stare allo stesso livello dei nostri migliori. Prima di scrivere il codice si sceglie quale dei nostri
video è il "metro" per quella tecnica e si riusa il suo codice come base, poi lo si migliora.

**I nostri metri (codice da riusare):**
| Tecnica | Video metro (views) | Codice |
|---|---|---|
| Italia in rilievo che si riempie | 8 miliardi in Italia (68 mila YT, 216 mila TikTok) | motore `prove/20261229-umanita-in-italia.tsx` |
| Foto ritagliate che saltano sopra il paese | Animali più pericolosi (26 mila) | motore, atlante con stile "ritaglio" |
| Globo con paesi veri che cambiano | E se l'Italia conquistasse il mondo | project-files `mappamondo-prove/codice-italia-conquista/` (g2.py) |
| Linea o viaggio sul globo | Dritto da Roma verso est | project-files `mappamondo-prove/codice-dritto-da-roma/` |
| Plastico 3D dell'Italia con oggetti 3D che si muovono | Tutte le auto in autostrada (1/1/2027, views da guardare) | motore `prove/20270101-auto-in-autostrada.tsx` + `attrezzi/plastico3d` |
| Regioni 3D con la faccia | Primo sole del 2027, Sicilia | motore `attrezzi/regioni3d` (film/primo-sole) |
| Mappa 2D con folla che migra | Tutti stretti come a Milano (prova) | project-files `mappamondo-prove/prova-automatico/codice/` |

**Cosa hanno in comune i migliori, nostri e dei rivali (regole):**
1. **Il dato diventa una cosa fisica che si vede.** 8 miliardi = omini che piovono e palazzi che spuntano; "chi paga" = una cena; i confini = una cerniera
   (TerraTumble, 730 mila). Mai un numero solo scritto: ogni numero ha un oggetto che cresce, si riempie o sparisce.
2. **La mappa cambia davanti agli occhi**, regione per regione o paese per paese, con un contatore che sale. Chi guarda aspetta la fine del riempimento.
3. **Ogni frase ha la sua azione, sulla parola.** Se la voce dice "Lombardia", la Lombardia si muove in quel momento. Niente frasi con l'immagine ferma.
4. **Oggetti con corpo:** spessore 3D, ombra morbida, luce che li colpisce, pop con rimbalzo quando entrano. Mai forme piatte a tinta unita.
5. **Fondo vivo:** rilievo o satellite vero, mare con riflessi, cielo, vignetta. Il fondo nero o piatto è ammesso solo di notte, con luci accese.
6. **Tanti piccoli movimenti insieme:** folla, bandiere che sventolano, coriandoli, scintille, polvere. Almeno 3 cose si muovono in ogni momento.
7. **Camera che vola sempre**, con zoom fluidi e un po' di sfocatura di movimento; un colpo di camera forte (zoom veloce, scossa) sul momento più grosso.
8. **Colori da gruppo:** ogni gruppo ha un colore e un'etichetta (INDIA 1,48 MILIARDI), così si capisce senza audio.
9. **Suono per ogni movimento** (pop, whoosh, scintillio, folla) e musica mai tra le ultime 5.
10. **60 fps**, render pulito: niente sfarfallio, niente bordi seghettati, niente scritte tagliate.
11. **Copertina:** l'immagine più piena del video + scritta enorme in alto + etichetta rossa con la domanda ("IN ITALIA?").

**Per fare ancora meglio dei rivali (ogni volta almeno 2):**
- un momento "non me l'aspettavo" visivo, non solo detto (la camera si allontana e l'Italia è minuscola, la mappa si capovolge);
- un personaggio o un dettaglio che reagisce (una regione che si lamenta, un omino che cade dal bordo);
- una seconda cosa da guardare per chi rivede (numeri piccoli, scritte nascoste, un omino buffo);
- la fine che si collega all'inizio, così il video riparte da solo.

**Controllo prima di pubblicare:** metti 6 fotogrammi del video accanto a 6 del video metro della stessa tecnica.
Se i nostri sono più vuoti, più piatti o più fermi, non è finito: aggiungi corpo, fondo o movimento e rifai solo quel pezzo.
Dopo ogni video riuscito, aggiorna la tabella dei metri qui sopra.

## Per Mappamondo
- Gio 31/12 18:22 (SUPERA le 14:14): NON variare tecnica a caso e non cambiare troppe cose. Si usa la tecnica dei nostri video che vanno meglio
  (data/views.json; oggi Italia piena di omini, metro "8 miliardi"); cambiano idea e storia. Altra tecnica solo se i numeri la premiano.
  Gio: "i video che hanno fatto molte views li hai fatti da solo": regia libera dentro quella tecnica, come il 29-30/12.
  Gio 31/12 18:25: "quando metti il 3D nei video vanno meglio, pure quando fai animate le cose" (regioni 3D, 8 miliardi): sempre oggetti in 3D e animati, mai mappe piatte.
  Gio 31/12 18:34-18:37: libero su come farli, ma curati e fatti apposta, almeno al livello della concorrenza; con 2 video al giorno escono solo banger, idee semplici che fanno views.
  Gio 31/12 21:39 (SUPERA "tecnica dei video migliori"): non solo regioni 3D; come i video degli ultimi 3 giorni: idea tua, aspetto e animazioni fatti apposta per ogni idea, skill nuove quando mancano. Non stravolgere, migliora le skill.
- Riferimento scelto da Gio il 31/12: ZynnClipps, "20 regioni a cena" (765 mila): le regioni sono personaggi 3D e il PIL diventa una cena. Prendere il MODO di raccontare, mai i personaggi o le scene.
- Le nostre regioni 3D: repo del motore, `attrezzi/regioni3d` (LEGGIMI). Primo film: `film/sicilia-ponte`. Si fa tutto nel cloud. Le regioni vivono di faccia:
  occhi aperti e azione già nel fotogramma 0, una bocca che ride quando sono felici, un personaggio che reagisce (la Calabria che spia con un occhio solo) in ogni inquadratura.
  Il render parte da GitHub ed è lento (circa un'ora): prima guardare sempre una fila di fotogrammi piccoli, e alla fine rifare solo il pezzo debole, non tutto.
- Non usarle tutti i giorni nello stesso modo: cambiano il posto, il problema e chi è il protagonista. Se i numeri scendono sotto il 60% due volte di fila, cambiare.
- Altre leve viste il 31/12: classifica che offende con affetto (Geomappe "5 città, mi dispiace per te", 500 mila in un giorno), sfida che fa provare (Stivalia "3 colori", 350 mila), domanda di tutti i giorni (CronoMappe "perché a Milano non c'è più la nebbia", 238 mila in un giorno).
