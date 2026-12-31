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

## Per Mappamondo
- Gio 31/12 14:14: "non per forza con le regioni 3D: devi variare, ma restare nel tema e con la qualità". Idea a caso da cosa va su YouTube oggi,
  tecnica scelta per l'idea (globo, 2D, regioni 3D, altro). Mai due giorni di fila con la stessa tecnica o lo stesso tipo di storia.
- Riferimento scelto da Gio il 31/12: ZynnClipps, "20 regioni a cena" (765 mila): le regioni sono personaggi 3D e il PIL diventa una cena. Prendere il MODO di raccontare, mai i personaggi o le scene.
- Le nostre regioni 3D: repo del motore, `attrezzi/regioni3d` (LEGGIMI). Primo film: `film/sicilia-ponte`. Si fa tutto nel cloud. Le regioni vivono di faccia:
  occhi aperti e azione già nel fotogramma 0, una bocca che ride quando sono felici, un personaggio che reagisce (la Calabria che spia con un occhio solo) in ogni inquadratura.
  Il render parte da GitHub ed è lento (circa un'ora): prima guardare sempre una fila di fotogrammi piccoli, e alla fine rifare solo il pezzo debole, non tutto.
- Non usarle tutti i giorni nello stesso modo: cambiano il posto, il problema e chi è il protagonista. Se i numeri scendono sotto il 60% due volte di fila, cambiare.
- Altre leve viste il 31/12: classifica che offende con affetto (Geomappe "5 città, mi dispiace per te", 500 mila in un giorno), sfida che fa provare (Stivalia "3 colori", 350 mila), domanda di tutti i giorni (CronoMappe "perché a Milano non c'è più la nebbia", 238 mila in un giorno).
