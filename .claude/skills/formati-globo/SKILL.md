---
name: formati-globo
description: Format nuovi di Mappamondo oltre al "X di ogni paese" (Quante Italie ci stanno?, Grande davvero, ecc.), sempre col globo e la regia del motore. Usala quando Gio chiede un format diverso o quando un video usa gli attrezzi riempi/porta.
---

# Format nuovi col globo (Gio 27/12)

**Gio 28/12 00:07 - DA QUESTA NOTTE i video del giorno sono SOLO format nuovi (Gio 28/12 00:50: TRE al giorno, 12, 16 e 19).** Non più "X di ogni paese".
Ogni video fatto apposta per la sua idea: se servono animazioni 2D invece del globo, transizioni tra una cosa e l'altra,
immagini con animazioni sopra, stile o regia diversi, si adatta tutto. Copertina adattata al format.
Escono solo video fatti bene, senza errori. Cercare tantissime idee, sceglierne una che convince, poi automatizzare.

**Gio 28/12 00:41: "devi cambiare ogni volta, non lo stesso video".** Ogni video deve SEMBRARE diverso, non solo cambiare tema:
idea, look e animazione nuovi. I video dello stesso giorno mai con lo stesso attrezzo o lo stesso look, e mai un format
dei 3 giorni prima. Le sagome sul globo (riempi/porta) al massimo in un video ogni 3 giorni: "Quante Italie" è uscito il 28/12
(extra delle 00:50), quindi niente riempi/porta fino al 31/12 compreso. Se serve un attrezzo nuovo, si costruisce (vedi sotto).

Perché: dal 20/12 tutti i video "X di ogni paese" si fermano a 1.000-1.800 views, qualunque tema.
Gio: "inizia a farmi video così", idee variate che stanno col globo, a volte rivisitate.
Restano valide `video-mappamondo` (qualità, controlli, niente intro, Italia alla fine, 60 fps) e le skill del motore
(regia-video, suoni-video, retention-playbook). Questa skill dice solo cosa cambia nel format.

## Attrezzi del motore (campi del visual "atlante", Motore-2D Globe.tsx)
- `"riempi": {"paese": "Italia", "n": 57, "dur": 2.6, "scritta": "ITALIE", "colore": "#22C55E", "parola_fine": "Italie"}`
  Sagome vere del `paese` (con le sue isole vicine) che riempiono il paese della tappa, dal centro verso fuori, sempre più veloci.
  In alto il contatore sale fino a `n` e diventa giallo. `parola_fine` = parola della voce su cui il contatore arriva
  (in alternativa `parola` = parola su cui parte). `n` = numero VERO (Wikipedia, area/area), lo stesso detto dalla voce.
  Gli `elementi` diventano facoltativi. Suoni: un pop per sagoma + "success" a fine conteggio (automatici).
- `"porta": [{"paese": "Italia", "a": [lon, lat], "parola": "Texas", "rot": 0, "nome": "ITALIA"}]`
  La sagoma vera vola da casa sua al punto `a` restando delle misure vere (rotazione sulla sfera: la Groenlandia
  portata all'equatore si vede rimpicciolire). Senza `parola` vola insieme alla camera verso la tappa.
- Con riempi/porta la camera si allontana da sola (paese intero tra contatore e sottotitoli).
- `"colora": [{"paese": "Cina", "colore": "#EF4444", "gruppo": "VIETATO"}, ...]` paesi che si accendono a raffica
  col loro colore, legenda in alto con i conteggi.
- `"impatto": {"a": [12.5, 41.9], "parola": "Roma"}` asteroide visibile in cielo dal primo secondo che scende sul
  punto, poi flash bianco, scossa dello schermo e cratere che brilla. Suoni automatici (riser, boom, tuono).
- `"cerchi": [{"km": 1200, "testo": "onda d'urto", "colore": "#FACC15"}]` anelli veri in km attorno all'impatto che
  si allargano, scritta "1200 KM ONDA D'URTO" in alto, rombo a ogni anello. Una tappa per anello, `span` della
  tappa adatto all'anello (5 per 90 km, 30 per 1200 km, 130 per il pianeta intero). Esempio completo:
  motore prove/20261228-prova-asteroide-roma.json (format "E se succedesse?", look spettacolo).
- Con impatto/cerchi niente regioni colorate né nomi: si vede solo l'evento. Nome della prima tappa ≠ città
  dell'impatto (se no la camera si tuffa subito e l'asteroide non si vede).
- Nomi dei paesi = quelli di `video/public/countries.json` del motore (es. "Stati Uniti d'America", "Svizzera").

## Video "su misura" (notte 28/12): l'animazione scritta apposta per l'idea
Quando il globo non basta, si scrive un file `motore/prove/AAAAMMGG-<slug>.tsx` (ramo `claude/notte-AAAAMMGG`) e nel copione, accanto a `scene`:
`"su_misura": {"file": "prove/AAAAMMGG-<slug>.tsx", "suoni": [{"frase": 0, "parola": "colpo", "suono": "whoosh-slow-hard", "volume": 0.38}]}`
- `frase` parte da 0; senza `parola` il suono cade a inizio frase; nomi = `suoni/catalogo.json`. Volumi 0,3-0,45. Mai due uguali di fila.
- Il file esporta `Attuale` (riceve `parole`, `frasi`, `durata`) e importa solo da `./kit`, `./scena`, `./omino`, remotion, d3-geo.
  Tutto si aggancia alla voce: `quando(frasi, parole, f, "parola")`. `copertina_secondo` = secondo del fotogramma di copertina.
- `omino.tsx`: personaggio intero (`posa` fermo/cammina/vola/cade/nuota/galleggia/guida, `umore`, `aspetto` con cappello, zaino, cappotto, sciarpa, bastone).
- `rilievo-mondo.png`, `rilievo-italia.png` (in `video/public`): quote e fondali veri, metri = R*256+G-12000, B = ombre. Per mari che salgono o si spostano.
- Esempi: `20261228-terra-ferma.tsx` (B: globo con acqua vera che va ai poli), `20261228-buco-sotto-casa.tsx` (G: spaccato 2D con trivella e
  contatori km/gradi), `20261228-camminata-lunga.tsx` (C: diorama di carta che scorre, mappa con rotta, giorni e km).
**Copertina disegnata (Gio 28/12: "le copertine sono importanti, le deve fare bene")**: il file esporta anche `Copertina` (props `lines`, `tag`), con
`Titolone` da `./copertina`. Mai un fotogramma coi contatori sotto il titolo. Ricetta: UN soggetto gigante (personaggio con emozione o oggetto) davanti
al globo/mappa, titolo enorme in alto + seconda riga su nastro colorato (max 11 caratteri a riga), colori pieni, tutto tra y 230 e 1560, e guardarla in piccolo.
Le tre del 28/12 hanno sfondi diversi (spazio, spaccato, mappa).
Trappole: niente scritte sopra la faccia (cartelli e bollini sul fondo della mappa o di lato); mappa piccola sempre con partenza e arrivo dentro;
i contatori devono dare il numero detto dalla voce in QUEL momento (tarare sui punti noti); sottotitoli tra y 1200 e 1500, lì niente di importante;
guardare 24 fotogrammi in locale prima della prova del motore (si corregge in minuti invece che in un'ora).

## I format
1. **Quante Italie ci stanno?** (attrezzo riempi) - prima prova 27/12 (`motore/prove/20261227-prova-quante-italie.json`).
   10 paesi in crescendo, aggancio sulla sorpresa (Groenlandia "sembra gigante ma solo 7"), finale Italia
   riempita da un paese piccolo (7 Svizzere). Varianti: "Quante Svizzere/Lombardie...", "Quanti Texas", stati USA, regioni.
   Il controllo di varietà vuole al massimo 3 paesi "soliti": usare anche Algeria, Kazakistan, RD Congo, Libia, Mongolia.
2. **Grande davvero** (attrezzo porta) - "L'Italia sopra il Texas", "La Groenlandia sopra l'Africa".
3. **Vai sempre dritto** - "Se parti da Roma e vai dritto verso est, dove arrivi?" (tappe lungo una linea, elementi con dove).
4. **Il posto più strano** - un solo posto per video, zoom sempre più vicino (Bir Tawil, Baarle).
5. **Dall'altra parte della Terra** - antipodi ("se scavi sotto casa dove esci?").
6. **Confini assurdi** - enclavi, confini che passano in un bar.
7. **Classifica 5->1** - numero 1 nascosto fino alla fine.
8. **Il viaggio impossibile** - rotta sul globo con giorni e paesi che scorrono.
9. **Prima e dopo** - confini del 1914 e di oggi.
10. **Un giorno sulla Terra** - la notte che avanza sul globo.
I format 3-10 non hanno ancora un attrezzo dedicato nel motore: costruirlo (Motore-2D, interruttore nel copione,
nessuna regola di canale nel motore) e aggiungerlo qui con la prima prova.

## Il cervello del canale (Gio 28/12 00:42)
Mappamondo = un canale che fa TANTI video diversi con la base del mappamondo (globo, mappe, regia, animazioni).
Ogni notte si ragiona come un autore: "questa idea sarebbe figa, facciamola", poi si usano le skill e gli attrezzi
(o se ne costruisce uno). Nel copione metti `"format": "<nome del format>"` e `"look": "<famiglia di look>"`,
così le notti dopo vedono cosa è già uscito (`data/copioni_pronti/` e storia git) e variano.

### Famiglie di look (mai la stessa in 2 video dello stesso giorno, mai 2 giorni di fila)
- **A. Mappa a colori**: tanti paesi colorati insieme con legenda (vietato/permesso, ama/odia, sì/no).
- **B. Simulazione**: i paesi si muovono, conquistano, si scontrano (battle royale, "e se...").
- **C. Viaggio**: una rotta disegnata, un omino o un mezzo che la percorre, contatori di giorni/km.
- **D. Un posto solo**: dal globo fino alla strada, mistero raccontato con foto e animazioni 2D sopra.
- **E. Il tempo che scorre**: anno che cambia e la mappa che cambia con lui (confini, vincitori, imperi).
- **F. Sagome e misure**: riempi/porta (sagome vere sul globo): al massimo una volta ogni 3 giorni.
- **G. Personaggi 2D**: omini/personaggi disegnati (skill storia-vettoriale, personaggi-toon) dentro la mappa.
- **I. Scala verticale**: una torre che cresce da terra allo spazio, zoom per potenze di dieci con le misure vere.
- **H. Giro con foto**: il vecchio giro "X di ogni paese": solo ogni tanto, rivisitato, mai due volte a settimana.

### Banca di format (ispirati agli Shorts di mappe che vanno, giro del 28/12; da arricchire ogni notte)
| Format | Look | Esempio di aggancio | Attrezzo |
|---|---|---|---|
| Dove è vietato X | A | "In quali paesi è vietato Roblox?" (canale Geo Map Animations: 1,1 milioni) | da costruire: mappa a colori con legenda |
| Chi ama e chi odia l'Italia | A | "Quali paesi amano l'Italia... e quali no?" (format da 450-550 mila) | mappa a colori |
| Battle royale dei paesi | B | "E se l'Europa facesse una battle royale?" (600-750 mila, il #1 va meglio dei seguiti) | da costruire: conquista dei confini |
| Vincitori nel tempo | E | "Chi ha vinto i Mondiali dal 1930 a oggi" (336 mila) | da costruire: anno + paesi che si accendono |
| Il viaggio impossibile | C | "Da Milano a Tokyo a piedi: quanto ci metti?" | FATTO 28/12 ore 18 (Città del Capo-Magadan): su misura, camminata-lunga |
| Vai sempre dritto | C | "Da Roma sempre dritto verso est: dove arrivi?" | rotta (elementi con dove) |
| Dall'altra parte della Terra | C | "Se scavi sotto casa, dove esci?" | da costruire: buco attraverso il globo |
| Il posto più strano | D | "La terra che nessun paese vuole" (Bir Tawil) | foto + animazioni 2D |
| Confini assurdi | D | "Il confine che passa in mezzo a un bar" (Baarle) | zoom + disegni 2D |
| Punto di strozzatura | D | "Se chiudono questo stretto, il mondo si ferma" (Hormuz, Suez) | rotte di navi |
| Prima e dopo | E | "L'Europa nel 1914 e oggi" | confini nel tempo |
| Imperi | E | "L'impero romano al massimo: quanto era grande?" | confini nel tempo |
| Quante Italie ci stanno | F | 28/12 extra | riempi (pronto) |
| Grande davvero | F | "La Groenlandia all'equatore" | porta (pronto) |
| Classifica 5->1 | H/E | "I 5 paesi più freddi d'Europa" | globo + contatore |
| Un giorno sulla Terra | E | "Mentre tu dormi..." | da costruire: notte che avanza |
| E se l'Italia... | B/G | "E se l'Italia fosse un'isola?" | simulazione + personaggi |
| Tutta l'umanità in Italia | B | "Otto miliardi di persone, tutte in Italia. Ci stanno?" | FATTO 29/12 ore 12: su misura, umanita-in-italia |
| Il viaggio di un messaggio | C | "Mandi un messaggio a New York. Da dove passa?" (cavi in fondo al mare) | FATTO 29/12 ore 15: su misura, messaggio-sotto-il-mare |
| Se fosse un paese di 100 | G | "E se l'Italia avesse solo 100 abitanti?" (47 al Nord, 70 auto, 22 posti vuoti nel 2080) | FATTO 29/12 ore 18: su misura, italia-100-abitanti |
| Una cosa enorme impilata | I | "Il debito dell'Italia in monete da un euro: arriva alla Luna?" (Colosseo, Everest, ISS, Luna 10 volte andata e ritorno) | FATTO 30/12 ore 12: su misura, debito-luna |
| Tutti gli italiani in fila | C/G | "Tutti gli italiani per mano: fanno il giro del mondo?" (la Lombardia arriva in Australia, chiude la Basilicata) | FATTO 30/12 ore 15: su misura, italiani-per-mano |
| Tutti in un posto | D/G | "Tutti gli italiani al mare lo stesso giorno: ci stanno?" (2 m² a testa, lombardi in piedi in Liguria, 13 m² in Calabria) | FATTO 30/12 ore 18: su misura, tutti-al-mare |
| Tutte le X su Y | D | "Tutte le auto d'Italia in autostrada: ci stanno?" (41 milioni, ne entra una su sei; ci staremmo tutti seduti davanti) | FATTO 1/1/2027 ore 18: su misura, auto-in-autostrada |
| Tornano tutti a casa | B/G | "Tornano tutti gli italiani del mondo: ci stanno?" (80 milioni, 460 per km², un po' più della Lombardia) | FATTO 1/1/2027 ore 12: su misura, tornano-tutti |
| Se la Terra smettesse di girare | B | oceani ai poli, continente all'equatore | FATTO 28/12 ore 12: su misura, terra-ferma |
| Se si sciogliesse tutto il ghiaccio | B/E | mare che sale col contatore, città che spariscono | rilievo-mondo.png + shader di terra-ferma |
| Un asteroide cade su Roma | B | onda d'urto a cerchi, cosa succede a 10/100/1000 km | da costruire: impatto + cerchi |
| Pangea al contrario | E | continenti che tornano uniti, puntino sull'Italia | da costruire: deriva dei continenti |
| Il giro del mondo con... | C | piedi, bici, aereo, luce col cronometro | rotta + cronometro |
| Cadi in un buco da casa tua | G | spaccato 2D della Terra, omino che cade | FATTO 28/12 ore 15: su misura, buco-sotto-casa |

**Gio 28/12 01:14-01:15**: "Dove è vietato Roblox" (mappa a colori con legenda) bocciato: "fa schifo", "non dovevi trovare idee
diverse?". Le idee devono essere SPETTACOLO (cosa succede, simulazioni, viaggi, sorprese visive), non elenchi di paesi colorati.
Look A (mappa a colori) e H (giro con foto) solo se l'idea è fortissima.

Nuove idee: guarda ogni volta cosa va su YouTube nella nicchia mappe/geografia (skill yt-viral del motore) e aggiungi qui
quelle che si possono fare bene col nostro globo, con l'aggancio e l'attrezzo che serve.

## Effetti visivi curati (Gio 28/12 20:13: "il video così sembra un po' fatto male")
Ogni idea, ogni volta: non basta la forma giusta, gli effetti devono essere curati. Lista minima prima di consegnare:
- MAI FERMO NEI PRIMI SECONDI (Gio 28/12 20:31: "su YouTube le cose statiche nei primi secondi non vanno bene"): dal
  fotogramma 0 qualcosa si muove forte (zoom veloce, volo, titolo che sbatte dentro, oggetti che esplodono o si accendono
  a raffica, anteprima del momento più bello). Controlla i fotogrammi a 0 / 0,5 / 1 / 2 / 3 s: se due si somigliano, rifai;
- fondo ricco (satellite/rilievo vero, cielo, texture), mai mappe piatte a tinta unita;
- oggetti che si ALZANO: spessore 3D, ombra morbida, pop con rimbalzo quando compaiono;
- movimento continuo: bandiere che sventolano, luce che passa (lampo/shine), particelle (coriandoli, scintille, polvere);
- voli della camera con effetto movimento (media di 3 sottofotogrammi) e zoom fluidi;
- vignetta e profondità; adesivi/scritte con ombra e rimbalzo;
- un suono per ogni cosa che si muove (whoosh, pop, shimmer).
Esempio prima/dopo: "La mappa del mondo secondo gli italiani" v1 (piatta, bocciata) e v2 (satellite, paesi in 3D,
bandiere che sventolano, coriandoli): project-files mappamondo-prove/, codice in mappamondo-prove/codice-mappa-italiani/ (anim2.py).

## Esploratore: guardare cosa va su YouTube (Gio 28/12 18:54)
Gio vuole che le idee vengano anche dal guardare i video che vanno, per trovare idee "simili a quello che facciamo"
senza copiarle. Da qui i video non si possono guardare, ma i RISULTATI DI RICERCA sì (titolo, views, quanto è vecchio):
```
curl -s -m 20 -A "Mozilla/5.0" -H "Accept-Language: it-IT" "https://www.youtube.com/results?search_query=<parole>&sp=EgIYAQ%253D%253D" -o /tmp/yt.html
python3 -c "
import re,json;s=open('/tmp/yt.html',encoding='utf8',errors='ignore').read()
d=json.loads(re.search(r'var ytInitialData = (\{.*?\});</script>',s).group(1));o=[]
def w(x):
  if isinstance(x,dict):
    if 'shortsLockupViewModel' in x: o.append(x['shortsLockupViewModel'].get('accessibilityText'))
    [w(v) for v in x.values()]
  elif isinstance(x,list): [w(v) for v in x]
w(d);print('\n'.join(map(str,o)))"
```
(`sp=EgIYAQ%253D%253D` = solo Shorts.) Ogni sessione, prima delle idee: 4-6 ricerche variate (es. "mappa italia", "e se la terra",
"geografia curiosità", "italiani all'estero", "la tua regione", "mappa mondo", anche in inglese "map shorts", "what if earth").
Guarda i video con TANTE views rispetto all'età (es. 300 mila in 4 giorni). Per ognuno chiediti QUALE LEVA usa:
- identità: "la tua provincia si salva?", "gli stranieri rovinano i piatti italiani", "alla mamma italiana basta uno sguardo";
- gioco/eliminazione: "ogni giorno la regione più piccola viene mangiata, chi resta?";
- sorpresa sulla mappa: "l'Italia è più a sud di Tunisi", "Torino più vicina a Monaco";
- spettacolo/simulazione: "e se...".
Poi inventa un'idea NOSTRA con la stessa leva, in un altro modo (mai stesso tema e stessa forma di quel video).
Esempio Gio 28/12: Geomappe "5 piatti italiani rovinati all'estero" (classifica 5->1, ketchup sulla pasta) = leva
identità + indignazione che fa commentare: andrebbe bene per il canale, da trovare noi.
Varia le leve tra i 3 video del giorno: non solo spettacolo. Scrivi nell'`angolo` del copione da quale ricerca/leva viene l'idea.

## Ogni video (Gio 28/12 02:23: niente notte, 12/15/18, fatto nelle 2 ore prima, massimo 5 prove)
Procedura in `docs/claude-qui.md`. REGIA LIBERA (Gio 02:21): niente forma obbligata (inizio, numero di paesi, Italia
ultima, domanda finale, globo sempre). Parti dall'idea e scegli il modo più bello di mostrarla, scena per scena:
spazio, disegni 2D, spaccati, città disegnate, transizioni, globo solo quando serve. Solo regole di qualità.
1. Prima l'Esploratore (sopra), poi almeno 10 idee; scegli la più forte, di format e look diversi dai video di oggi e dei 2 giorni prima.
2. Copione: frasi corte, crescendo, numeri VERI con fonte. Aggancio forte nei primi secondi (non per forza una regola fissa).
3. Copertina FATTA BENE (Gio 28/12 02:38, "le copertine sono importanti"): fotogramma più forte, 2-4 parole enormi,
   un soggetto chiaro, colori forti; controlla il .jpg a ogni prova, una copertina debole è un errore. Campi: `"copertina": ["RIGA 1", "RIGA 2"]`, `"copertina_etichetta"`, `"copertina_secondo"` (momento più forte).
4. Prove del motore e controllo dei fotogrammi (foglio di 12-14 fotogrammi + copertina). Massimo 5 prove: correggi solo
   ciò che è sbagliato, non riscrivere tutto. Se resta un errore, il video non esce.

## Attrezzi nuovi
- Se l'idea ha bisogno di un'animazione che il motore non ha (2D, transizione, effetto), costruiscila nel motore
  (repo `DeployGio/motore` = Motore-2D) in un ramo `claude/video-AAAAMMGG-HHMM`, come interruttore del copione, senza regole di canale.
  Usa le skill del motore: regia-video, suoni-video, retention-playbook, remotion-*, storia-vettoriale/personaggi-toon (disegni 2D).
- Prova dal ramo (`monta.yml` con `ref=<ramo>` e `prova`), poi il montaggio vero dallo stesso ramo (`copione=<slug>`).
- Scrivi qui l'attrezzo nuovo (campi, esempio, trappole). Il ramo lo unisci tu dopo il montaggio riuscito, senza chiedere (Gio 29/12 14:17, dettagli in
  `docs/claude-qui.md` punto 7). Gli attrezzi sono una scorta di pezzi: ogni video resta adattato alla sua idea, mai lo stesso video rifatto.

## Regole
- Ogni miglioramento va scritto qui subito.

## Globo 3D coi dati veri delle altezze (prova "oceani svuotati", 28/12)
- Dati: tessere AWS terrarium z5 (`s3.amazonaws.com/elevation-tiles-prod/terrarium/5/x/y.png`, h=R*256+G+B/256-32768), 1024 tessere in 1 minuto, rifatte in equirettangolare 4096x2048. Hanno anche i FONDALI: si può alzare o abbassare il mare a piacere (svuotare, allagare).
- Globo ortografico in numpy: colore calcolato solo sui pixel visibili (0,7 s a fotogramma a 1080x1920), rilievo ombreggiato, terra verde-neve, fondale da sabbia a marrone scuro, acqua più scura dove è profonda, schiuma bianca sulla riva che si muove, bordo d'atmosfera, sole, stelle. Contatore grande in alto che scende con il livello.
- Ritmo: ogni frase = un salto di livello sulla parola del numero; primi piani sull'Italia (h_it z7) alternati al globo; volo veloce con motion blur verso il punto finale; flash bianco sui cambi grossi.
- Copertina PRIMA/DOPO: lo stesso globo tagliato in diagonale, metà col mare e metà senza.
- Codice: project-files mappamondo-prove/codice-oceani/ (globo.py, anim.py, fine.py, cop.py).
- Gio 28/12 sulla v1 (34 s): "più animato e dinamico, scritte e animazioni in più, più lungo". La v2 (58 s) è PIACIUTA ed è uscita: 11 tappe, a ogni tappa una scritta che sbatte (scala 2,3 -> 1, rotazione, emoji), un'icona o un disegno che si muove (omino che cammina, bici, Titanic disegnato, linea della dorsale che si disegna e brucia), transizioni a zoom con flash tra mappa e globo, scossa a ogni discesa, bolle, asta della profondità a lato, un grafico a sezione (l'Everest che cade nella Fossa), finale col mare che torna e lo splash. Regola: mai 3-4 secondi con solo la mappa che si muove; ogni frase deve avere la sua animazione.
- Pubblicare un video fatto fuori dal motore: `video/<asset>.mp4` e `.jpg` (sotto i 100 MB) su un ramo nuovo di **Motore-3D**, che è privato (es. `video-mappamondo-<asset>`, solo quei file), json in data/da_pubblicare con `"ramo": "3d:video-mappamondo-<asset>"`, poi carica-anteprima.yml (con `prova: true` scarica soltanto e non pubblica). MAI più il ramo `video-extra` o altri rami di questo repo: è PUBBLICO e il video si vedrebbe prima dell'uscita (Gio 31/12).

- Musica: ogni video una canzone diversa scelta per l'umore, mai una delle ultime 5 (`data/musiche_usate.json`). Gio 28/12: "varia con la musica di sottofondo".

## Italia in rilievo coi palazzi ("Tutta l'umanità in Italia", 29/12 ore 12)
- File su misura `motore/prove/20261229-umanita-in-italia.tsx` (copione accanto, `20261229-1200-umanita-in-italia.json`). Pezzi da copiare in un altro video:
  `Italia` (regioni vere come lastra in rilievo, 1.500 palazzi 3D che spuntano a onda, persone che arrivano in volo), `Fiumi` (persone da 890 città
  verso un punto sul globo), `Luci` (globo di notte con le città che si spengono), `Concerto` (folla che salta), `Cartello` (bandiera che sventola o globino + numero).
- Dati già dentro il file: `REG` (regioni semplificate, con gruppo), `PAL` (punti dentro le regioni), `CITTA` (città con abitanti).
- Camera inclinata: `{lon, lat, R, inc, y}`; `inc` 40-45 = diorama, i palazzi davanti coprono le regioni piccole dietro (Valle d'Aosta): abbassarli con `basso`.
- Una regione = nome che sbatte sulla parola della voce (tabella `REGN`): senza, dopo l'arrivo delle persone restano 2 secondi fermi.
- Idea dello stesso tipo: numeri che "riempiono" le regioni (superfici diverse, stessa densità). Controllare sempre che le superfici tornino (scarto sotto il 5%).
- CONTROLLO VELOCE in locale: `npx remotion render src/index.ts Short <cartella> --sequence --props=<json con "fps": 2>` fa tutto il video a 2 fotogrammi
  al secondo in circa 30 secondi (serve la voce Edge per i tempi: parole e frasi nei props). Due giri così prima della prova del motore.
- Colori sempre con 6 cifre (`#111111`): con `#111` le sfumature del codice diventano bianche.
- TRAPPOLA GROSSA (29/12): se l'animazione su misura dà errore, il motore NON si ferma: monta da solo un video di riserva fatto male (pochi MB, senza .jpg)
  e la run risulta "success". Dopo ogni prova guardare nel log "Remotion non riuscito" e il peso del file (giusto: oltre 100 MB, circa 58 MB se è molto scuro o a tinte piatte). Un montaggio vero così uscirebbe sul canale.
- I tempi veri della voce si fanno in locale con `clipping/tts.py` del motore (`synthesize` + `word_timestamps`, con `av<17` e certifi puntato al certificato
  del proxy): sono uguali a quelli del motore, i tempi di Edge da soli no (l'errore del 29/12 veniva da lì). Le chiavi della camera devono essere sempre crescenti:
  copiare la funzione `K` di umanita-in-italia, che le mette in fila da sola.
- Tempi del 29/12: prova da 1 video = 15 minuti; caricamento del motore a 60 fotogrammi compreso.

## Una sola camera che insegue un punto ("Il messaggio in fondo al mare", 29/12 ore 15)
- File `motore/prove/20261229-messaggio-sotto-il-mare.tsx`. Un mondo unico visto di lato, disegnato in canvas: città, strada in sezione, monti, spiaggia,
  oceano con luce che cala, fondale, relitto, dorsale, nave, New York. La camera non stacca quasi mai: segue un impulso di luce agganciato alla voce.
- Come si riusa: `FONDO` (forma del terreno, d = strada fatta, y = profondità), `kd` (a che punto del viaggio è l'impulso su ogni parola), zoom e altezza
  con `K`; oggetti pronti da copiare: `squalo`, `titanic`, `nave`, `uncino`, `medusa`, `rana` (pesce lanterna), `eiffel`, `colosseo`, `liberta`, `torre`,
  `satellite`, `telefono`, `spaccato` (cavo a strati), `Mappina` (mini mappa con rotta, km e profondità), `Cavi` (cavi luminosi sul globo di notte),
  `Spenta` (un paese che perde le luci), `Occhio` (che sbatte). Adatto a: fiumi, tunnel, viaggio di un pacco, di una goccia, di una tartaruga.
- Regola imparata: le scritte grandi vanno a y 985 (sotto il punto) quando in alto c'è la mini mappa, se no coprono il soggetto.
- La posa `guida` di `Omino` è seduta: serve una panchina sotto; per chi lavora in piedi usare `fermo` e disegnare le braccia.
- Se la camera deve tornare indietro di molto, meglio uno stacco con flash: attraversare il terreno dà mezzo secondo di nero.
- Il validatore vuole massimo 157 parole: contarle prima di fare la voce.

## 100 persone vere in un mondo 3D ("E se l'Italia avesse solo 100 abitanti?", 29/12 ore 18)
- File `motore/prove/20261229-italia-100-abitanti.tsx`. Tutto in canvas con una camera 3D sola (`pro`: x, y, z, distanza, inclinazione, rotazione).
  Pezzi da copiare: `persona` (omino di fronte, bambino/adulto/anziano, cammina, salta, triste, occhiali, cilindro, maglia a strisce, sciarpa),
  `Mappa` (rilievo vero di Italia e Mediterraneo in prospettiva, con sera), `Lastre` (Nord, Centro, Sud che si staccano e si alzano),
  `Piazza` + `fondale` (paese con case, campanile, bandierine, notte), `forma` (dove sta ogni persona in ogni scena: per una scena nuova si aggiunge
  un caso e la folla ci corre da sola), `auto`, `moneta` + `cono` (montagna di monete), `bandiera` (9 bandiere che sventolano), `piccione`, `vaso`, `vuoto`.
- Come si riusa: "se il mondo fosse 100 persone", "la tua regione in 100 persone", una classe, una squadra, sondaggi. Ogni dato = una scena fisica
  (altalena, auto che arrivano, monete), mai un grafico.
- Montagne o mucchi da confrontare: stesso rapporto di VOLUME (lato = radice cubica) e tutte e due nella stessa inquadratura, se no lo zoom inganna.
- Le domande corte nel copione ("Le auto? 70!") fanno pause di 1,5 secondi l'una: meglio frasi intere (67 s diventati 63).
- La frase comincia prima della parola: per i cambi di scena usare il tempo di una PAROLA (`quando(..., 'adesso') - 0.6`), non l'inizio della frase. Nel motore i silenzi sono più corti che in locale (63 s diventati 58): la scena
  non deve chiudersi prima dell'ultima parola detta (il calcolo di `T.s` in questo file lo fa da solo) e i giri finali vanno misurati su `durata`.
- Con la scossa dello schermo ingrandire un poco (3%), se no si vede il bordo.

## Torre a scala vera, dal marciapiede alla Luna ("Il debito in monete", 30/12 ore 12)
- File `motore/prove/20261230-debito-luna.tsx`. Pezzi da copiare: `pila` (pila di monete, altezza e larghezza qualsiasi), `gira` (moneta che ruota, faccia scelta),
  `faccia` (moneta con scritta: "1", "SÌ", "NO"), `Salita` (oggetti in METRI veri: persona, Colosseo 48 m, Everest, Terra dalla Stazione Spaziale), `Stazione` con astronauta,
  `Luna` (crateri disegnati), `Comuni` (forme vere di Roma, Milano, Napoli, Torino in km che si riempiono), `Neonato` su un mucchio di monete, `Eiffel` in metri, moneta finale SÌ/NO.
- Come si riusa: qualunque cosa numerosa messa in fila o impilata (pizze, caffè, auto, libri). Misura di un pezzo x quantità = altezza, poi si confronta con cose conosciute.
- Zoom per potenze di dieci: `KL` (come `K` ma logaritmica) su altezza `h` e scala `S`; la torre parte prima, la camera la insegue dopo 0,2 s.
- La larghezza della torre è ingrandita (se no sarebbe un filo): solo l'altezza è vera.
- Parole con l'apostrofo: `quando(..., 'everest')` NON trova "l'Everest", serve 'leverest' (anche nei suoni: "l'Everest"). Se non la trova usa l'inizio della frase, senza avvisare.
- `inc` della Terra nello spazio: 46-52 fa vedere l'Italia sotto la torre; oltre 60 si vede solo l'Africa.
- `tra(x, a, b)` vuole a < b, se no il video dà errore.
- Forme vere dei comuni: raw.githubusercontent.com/openpolis/geojson-italy, file `limits_R_<regione>_municipalities.geojson` (si scarica dalla sessione).
- Voce nel copione: il campo `voce` va DENTRO `copione`, non fuori.

## Catena di persone attorno al mondo ("Tutti gli italiani per mano", 30/12 ore 15)
- File `motore/prove/20261230-italiani-per-mano.tsx`. Pezzi da copiare: `via` (punto a N km da Roma lungo un cerchio massimo; `96` = direzione), `catena` (omini per mano
  sul globo + nastro colorato, dal km a al km b), `girotondo` (persone in piedi tutte attorno al globo: buono anche per copertina e apertura), `fila` (persone grandi per mano,
  con una luce che passa di mano in mano), `Bollo` (sagoma vera della regione + numeri che salgono), `Barra` (quanto manca alla fine del giro), `Mare` (spiaggia con metà fila in acqua),
  `Stagioni` (calendario che vola da gennaio a giugno, neve -> fiori -> spiaggia), `Baltico` (paesi veri che si alzano), `Candele`, `Tu` (posto vuoto accanto a te), e i disegni
  `canguro`, `balena`, `vela`, `palma`, `tempio`.
- Come si riusa: qualunque cosa messa in fila (auto, treni, pizze, letti, spaghetti): numero x lunghezza = km, poi si guarda dove arriva. Provare più direzioni di partenza
  e scegliere quella che passa sui posti più famosi; i conti regione per regione fanno commentare ("e la mia?").
- La risposta deve arrivare entro 25 secondi (qui il giro si chiude a 25 s), poi una sorpresa nuova ogni 4-5 secondi.
- `persona` accetta `mani: [x1, y1, x2, y2]` (punti dello schermo): così due persone si toccano davvero le mani.
- Controllo a 6 fotogrammi al secondo in locale (36 s): ha trovato quello che a 2 non si vedeva (una persona mancante proprio sul "GIRO CHIUSO", scritte lette per meno di mezzo secondo). Farlo sempre prima della prova del motore.
- Omini sul globo: sotto i 90 pixel di altezza non si leggono sul telefono.

## Tutti in un posto, visto dal drone ("Tutti gli italiani al mare lo stesso giorno", 30/12 ore 18)
- File `motore/prove/20261230-tutti-al-mare.tsx`. Pezzi da copiare: `COSTA` (542 punti della costa VERA: lon, lat, direzione verso il mare, regione), `Mappa` (Italia con riva
  turchese, ombrelloni sulla costa, gente che corre dall'interno al mare, regioni che si alzano con `su`, oro che scorre con `oro`), `bagnante` (persona in costume, pose su/giu/corre/
  tuffo/relax/stretti, umore, salvagente, gelato), `ombr` e `ombrAlto` (ombrellone di lato e dall'alto), `telo`, `Teli` (zoom da 1 asciugamano a migliaia, parametro `cella`),
  `Metro` (quante persone in 1 m²), `Folla`, `Stanza` (mobili dall'alto), `Tuffo`, `Livello` (asta e lente), `Pipi`, `Piscine`, `auto` + `Coda` (strada che si allunga), `Pianta` (posti con nome).
- Come si riusa: "tutti gli italiani in/su X" (stadi, piste da sci, autostrade, Roma): superficie vera / 58,9 milioni = metri quadrati a testa, poi una regione stretta e una larga.
- Folle veloci: disegnare 24 persone una volta sola in piccoli canvas (`fogli()`) e copiarle con `drawImage`: migliaia di persone senza rallentare.
- TRAPPOLA: le scritte grandi fatte in HTML con `filter: drop-shadow` e scala a volte escono TAGLIATE in un fotogramma (visto a 6 fotogrammi al secondo). Qui `Scritta` e `Conta`
  sono disegnate nel canvas (`parolone`): copiare queste, non quelle vecchie.
- Anello di mare e sabbia: solo sui punti di `COSTA`, mai sul contorno delle regioni (se no le Alpi hanno la spiaggia).

## Tornano tutti: gente che arriva e riempie l'Italia ("Tornano tutti gli italiani del mondo", 1/1/2027 ore 12)
- File `motore/prove/20270101-tornano-tutti.tsx`. Base: l'Italia in rilievo di `20261229-umanita-in-italia.tsx`. Pezzi nuovi da copiare: `gente` (persona grande di fronte:
  valigia di cartone, grembiule, occhiali da sole, capelli lunghi, cappellino, maglia col numero, bocca `oh`), `OM` (1.390 posti nelle regioni, 1 omino = 100.000 persone, per
  gruppo), `fogli`/`omino` (folla veloce), `Italia` (arrivi a ondate, regione che si alza con `alza` e si illumina), `ospite` (personaggio che cade sulla mappa), `telo`/`bandiera`
  (IT FR RU BR AR US VE AU che sventolano), `Altalena` (due gruppi sui piatti), `Russia` (57 Italie a grandezza vera dentro un paese), `Borgo` (case vuote che si accendono), `Nonna`.
- Come si riusa: "arrivano/partono tutti i X" (turisti, tifosi, studenti), sempre con un conto semplice: gente / 302.068 km², poi un paragone che tutti conoscono (la Lombardia).
- Folla che da lontano sembra una macchia marrone: dare a ogni gruppo un CAPPELLINO di colore pieno. La visiera va sopra la fronte, mai sugli occhi.
- Regione alzata: pareti chiare (oro), resto della mappa scurito e disegnarla per ULTIMA, se no sembra un buco.
- Oggetti impilati (altalena, torri): controllare che la pila più alta non copra le etichette.
- Stanze e strade: riempire anche il terzo in basso (pavimento, forno, folla), ma niente gente dietro la riga delle parole.
- TRAPPOLA 1/1/2027: la prova muore con `open() got an unexpected keyword argument 'metadata_errors'`: la libreria `av` si è aggiornata da sola. In `requirements.txt` del motore serve `av>=11,<17`; se manca, aggiungerla nel ramo prima della prova.
- Copertina: due colonne di persone ai lati, un protagonista al centro in basso, Italia piena dietro. Il protagonista non deve coprire le persone ai lati.

## Plastico 3D dell'Italia e auto 3D ("Tutte le auto d'Italia in autostrada", 1/1/2027 ore 18)
- File `motore/prove/20270101-auto-in-autostrada.tsx`, immagini in `motore/video/public/auto3d/`, come rifarle o farne altre in `motore/attrezzi/plastico3d/LEGGIMI.md`.
- IDEA DELLA TECNICA: le cose si modellano e si fotografano UNA volta in Blender (gratis, nel cloud, 10 minuti in tutto) e poi si animano come ritagli nel canvas.
  Sembra 3D vero, ma si monta come un 2D. È la via più veloce per un aspetto nuovo: il giorno dopo si cambiano oggetti e colori, non tutto il codice.
- Pezzi da copiare: `fondo` (plastico dell'Italia giorno/notte con rilievo, neve, alberi, città; la notte sfuma da sola), `strada` (autostrade VERE che si riempiono
  di auto in fila), `mini` (auto in 24 direzioni), `suolo` + `fila` + `traffico` (autostrada infinita da vicino), casello chiuso, `cartelloA` (cartello stradale verde o blu),
  Sardegna che ride (regione staccata con la faccia), `Giri` (anelli di auto attorno alla Terra), `bip` (scritta PEEE!), persone, neonato, pecore e cane 3D.
- Suoni nuovi in libreria: `clacson-corto`, `clacson-doppio`, `clacson-coro`, `cane-bau` (volume 0,1-0,15 per i clacson: sono forti).
- Come si riusa: bus, treni, camion, biciclette, carrelli, mucche: "tutti i X d'Italia in/su Y: ci stanno?". Pezzi x lunghezza / posto disponibile, poi un giro di sorprese.
- Camera sul plastico: l'immagine va da x -56 a 56, quindi tenere `v.x` oltre `-55.5 + 560 / v.z`, se no si vede il bordo.
- Mai più di 2,5 secondi con la stessa inquadratura della mappa piena: a metà frase entrare con lo zoom su un nodo (Bologna).

## Ingredienti "sfida" (dal 1/1 non più un orario: c'è un solo video al giorno alle 10, vedi "Metodo del video unico" in docs/claude-qui.md)
Il 31/12 li ha usati il video delle 15. Dal 1/1 sono ingredienti da usare nel video unico quando l'idea li regge.
Dallo studio dei concorrenti del 31/12 (dati: progetto, `concorrenza/studio-31-dicembre.md`):
- **Domanda che tocca chi guarda**, detta e scritta subito: "si salva la tua provincia?", "la tua regione vince?". Cartocurio 330 mila.
- **Una gara**: una regola semplice, un contatore che scende (o sale), qualcuno che resta per ultimo e vince. Il vincitore si vede solo alla fine.
- **L'azione è già in corso al fotogramma 0**: la mappa si rompe, si stacca, viene mangiata. Niente globo che gira per 4 secondi
  prima della risposta (difetto visto nel nostro "8 miliardi"). Nel video dei confini a cerniera (480 mila) il Portogallo si stacca subito.
- Facoltativo: paesi o regioni con occhi e una reazione, e una chiusura che riprende la gag dell'inizio.
- Durata: quelli guardati durano 25-35 s. Prova 30-40 s, ma non è una regola: CronoMappe va forte anche a 84 s.
- Idea NOSTRA: niente lettere che mangiano la mappa e niente confini a cerniera, li hanno già fatti loro.
- "E se la Terra..." scientifico: quasi tutti sotto 3 mila, anche dagli altri. Da evitare in questo video.
Dal 1/1 il confronto si fa sulla fidelizzazione in YouTube Studio: obiettivo almeno 75% che resta e 80% guardato.

## COSA HA FUNZIONATO (dati veri)
- 29/12 "8 miliardi di persone in Italia: ci stanno?" (ore 12): 40.000 views in 2 ore e 200.000 su TikTok entro il giorno dopo (i video normali fanno 1.000-1.500 in giorni). Ingredienti: ITALIA protagonista (identità di chi guarda), numero enorme e assurdo (tutta l'umanità), domanda sì/no nel titolo ("ci stanno?") che obbliga a guardare fino alla risposta, l'Italia che si riempie davanti agli occhi (regione per regione) e una risposta che sorprende (in piedi basta Roma). Prima di scegliere un'idea, chiediti se ha questi ingredienti: se ne ha 3 o più, è da fare.
- TikTok 30/12 (schermate di Gio): 8 miliardi 216.800 views, 10.000 like, 142 follower nuovi, visione media 27,1 s, solo 7,6% fino alla fine. "Solo 100 in Italia?" 12.400; oceani 4.300; Terra ferma 4.000; sotto casa 3.700; camminata 1.400. I due migliori hanno la stessa copertina: Italia piena di omini colorati + scritta enorme in alto + etichetta rossa "IN ITALIA?". Su TikTok la gente resta circa 27 s: la sorpresa più forte va entro i 25 s e il finale deve essere corto.
- Gio 29/12: "le animazioni sono fatte fighissime" e "continua così, ti ho lasciato carta bianca e stai facendo un capolavoro". La QUALITÀ delle animazioni di quel video (motore prove/20261229-umanita-in-italia.tsx) è il metro per tutti i video. Carta bianca confermata: regia libera, idee scelte da Claude.
- 30/12: su YouTube 8 miliardi è a 24.000, gli altri tre del 28-29/12 fermi a 1.100-1.700: temi scientifici o viaggi senza l'Italia protagonista non partono. Italia + numero assurdo + domanda sì/no resta la strada da provare.
- 30/12 pomeriggio: 8 miliardi è a 43.000 su YouTube; "100 abitanti" 1.900 in 22 ore, il debito in monete 870 in 4 ore: Italia protagonista da sola non basta, forse serve la gente che riempie la mappa (da provare con "Tutti al mare").

- 30/12 extra "E se l'Italia conquistasse il mondo?" (chiesto da Gio, youtube z28t7fwr8z8): globo 3D dove i paesi veri (Natural Earth 50m rasterizzato a 8192x4096) diventano tricolore con un'onda che parte da Roma, bandiera 🇮🇹 piantata con rimbalzo e coriandoli tricolori a ogni conquista, emoji che si trasformano (baguette -> ciabatta, tè -> espresso), timbro REATO, contatore ITALIANI che sale fino a 8,3 miliardi, pioggia di 🍝 alle 13. Codice: project-files mappamondo-prove/codice-italia-conquista/ (g2.py = globo con paesi conquistabili, riusabile per ogni idea "paesi che cambiano").
- 30/12 extra "Dritto da Roma verso est: quanti paesi?" (youtube kHssvpTOPI0): linea luminosa con l'aereo che fa il giro del mondo sul parallelo di Roma, i paesi si accendono d'oro quando la linea li tocca (calcolati dal raster dei paesi: 22), contatori PAESI e KM, pin con le latitudini (Chicago 41,9° come Roma, New York 40,7°). Ricetta veloce: idea controllata coi dati in 5 minuti, render ~15 min. Codice: project-files mappamondo-prove/codice-dritto-da-roma/ (usa g2.py di codice-italia-conquista).
- 1/1/2027 (views.json): 8 miliardi è a 118.000 su YouTube e "Tutti al mare" a 19.900 in 29 ore. Conferma: Italia che SI RIEMPIE di gente + "ci stanno?" è la leva più forte che abbiamo. Il debito e il giro per mano, senza mappa che si riempie, molto meno.
- 31/12 prova dell'automatico "Tutti gli italiani stretti come a Milano" (mappa 2D, non uscita): regioni da motore `attrezzi/regioni3d/reg.json` disegnate con PIL a 1,5x, 2.600 omini che migrano da regione a regione (Friuli, Valle d'Aosta, Lampedusa: tutti "per un pelo", numeri veri ISTAT), barra "spazio usato", render 1.391 fotogrammi in circa 3 minuti con 4 processi. Codice: project-files mappamondo-prove/prova-automatico/codice/.
  TRAPPOLE: in edge-tts la correzione `certifi.where` va PRIMA di `import edge_tts`; nei grandi zoom indietro (da un'isola a tutta l'Italia) prima allargare restando centrati sul soggetto, poi spostare il centro, sennò il soggetto esce dal quadro.
- 31/12 prova "Ogni regione grande quanto la sua gente" (regioni in rilievo che si gonfiano/sgonfiano, non uscita): il confronto coi fotogrammi di "8 miliardi" ha trovato il nostro più piatto, corretto con omini IN PIEDI (corpo + testa + ombra) al posto dei puntini. Trucchi: contorno bianco dell'Italia vera sopra le regioni cambiate (si capisce subito quanto sono cambiate); regioni che cadono dall'alto con rimbalzo nel primo secondo; disposizione che si spinge da sola (cerchi che si respingono). Codice: project-files `mappamondo-prove/prova-qualita/codice/` (stessa base della mappa 2D, render 3 minuti).
- 31/12 prova "Un buco mangia il mondo partendo da Roma" (globo, NON uscita): BOCCIATA da Gio, "troppo noioso". Perché: per 38 s si vede quasi solo un cerchio arancione che si allarga, niente oggetti in 3D, niente personaggi o omini che reagiscono, niente cambio di scena. Un contatore che scende non basta. Lezione: ogni 3-5 secondi deve entrare una COSA NUOVA da guardare (oggetti 3D, gente, monumenti, reazioni), non solo la stessa forma più grande.

## Storia in numeri: 150 anni in un video ("Perché pensi ancora che siamo 60 milioni?", prova 2/1/2027)
- File `motore/prove/20270102-emigrazione.tsx` (ramo `claude/video-20270102-emigrazione`). Gio 2/1 00:26: funzionano le cose in 3D sulla mappa, i palazzi del video "8 miliardi" e le FOLLE DI OMINI CHE SI SPOSTANO, soprattutto nell'intro. Questo file mette tutto insieme.
- Pezzi nuovi: `Italia2` (Italia in rilievo con palazzi `pal`/`palT` e italiani che partono `dep`+`dirP` o tornano `arr`+`dirA`), `folla` (gente con la valigia che esce dall'Italia e viene verso chi guarda: buona per il primo secondo), `Rotte` (rotte tratteggiate sul globo, fiumi di omini, una `nave` o un `treno` grande per rotta), `Giovani` (1 su 3 parte, aereo), `crollo` (grafico che crolla), `Altalena2`, `Borgo2` (finestre che si spengono), bandiere DE CH BE GB, ANNO come calendario a destra in basso (x 880, y 1060) che sbatte sugli anni detti.
- Racconto anno per anno: ogni epoca ha il suo mezzo e la sua scena (navi -> folla che parte -> treni -> ritorno con coriandoli -> crisi -> altalena -> borgo), colore seppia leggero (0,45) sulle epoche vecchie. Finale che riprende l'inizio (stessa Italia piena, il contatore scende).
- Palazzi: uno ogni 5 punti e alti 30-130 px, se no coprono gli omini. Camera del diorama R 6800-7300, inc 44.
- TRAPPOLA: un raggio negativo minuscolo (-1e-16) in `ellipse`/`arc` fa fallire Remotion a un fotogramma qualsiasi e il motore passa al montaggio di riserva. Il file corregge `ellipse` e `arc` una volta sola all'avvio: copiarlo nei file nuovi.
