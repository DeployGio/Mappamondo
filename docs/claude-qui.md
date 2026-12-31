# Il Mappamondo: come si fa ogni video

**Gio 20/12 23:06:** questo repo serve per pubblicare e contiene le skill per fare i video del canale.

**Gio 28/12 02:23-02:24 (SUPERATO dal 31/12, vedi sotto):** niente più notte. Ogni giorno escono **tre video, alle 12:00, 15:00 e 18:00**
(Zurigo). Ogni video si fa **nelle 2 ore prima** del suo orario: una sessione parte alle 10, una alle 13, una alle 16
e fa SOLO il video del suo orario. Deve uscire in tempo: se mancano 5-10 minuti per l'ultima prova si può sfruttare il
ritardo (caricarlo pochi minuti dopo l'orario va bene), ma l'obiettivo è postarlo all'orario.
**Massimo 5 prove del motore per video** (Gio 28/12 02:24). Non ricreare tutto il codice a ogni prova: correggi solo
quello che è sbagliato e riusa gli attrezzi che ci sono già.

**Gio 28/12 00:07 e 02:21:** solo video DIVERSI, format nuovi che possono andare (`.claude/skills/formati-globo/SKILL.md`).
**Regia libera:** niente regole di forma (come deve iniziare, quanti paesi, Italia ultima, domanda finale, sempre il globo).
Si parte dall'idea e ci si chiede qual è il modo più bello di farla vedere: disegni 2D, spazio, spaccati, città disegnate,
schermo diviso, transizioni, globo solo quando serve davvero. Restano SOLO le regole di qualità: niente errori, fatti veri,
video controllato prima di uscire, copertina adattata. Le regole vecchie (cronologia git) NON valgono più.

**Gio 31/12 14:22 (SUPERA le 14:18):** "1 o 2 video al giorno": DUE video, alle **12:00** e alle **18:00** (Zurigo), ognuno fatto
LO STESSO GIORNO nelle 4 ore prima (sessioni alle 8 e alle 14). Niente video preparati o programmati per il giorno dopo.
Idea a caso da cosa va su YouTube, sia dai concorrenti sia dal NOSTRO canale (`data/views.json`: rifare le leve dei nostri video andati meglio),
tecnica dei video che vanno meglio (vedi sotto, Gio 31/12 18:22), fatti benissimo. I due video dello stesso giorno: tema diverso.
Gli extra che Gio chiede in discussione escono quando lo dice lui e non toccano i video fissi.

**Gio 31/12 18:21-18:22 (SUPERA "si varia la tecnica" delle 14:13):** "è sbagliato che vari tecnica", "neanche cambiare troppe cose", "i video che hanno fatto
**Gio 31/12 18:34-18:37:** "ti lascio libero su come fare i video ma devono uscire curati e fatti apposta", almeno belli e interessanti come la concorrenza o meglio. "Visto che fai solo 2, fai uscire solo dei banger", "fammeli uscire che fanno views semplicemente": idee semplici e chiare, che si capiscono al primo secondo, mai video riempitivi.
**Gio 31/12 21:39 (SUPERA le 18:21-18:22 "sempre la tecnica dei video migliori"):** "non è la strada giusta fare solo video così" (regioni 3D): il video con più views (8 miliardi) l'hai scelto e fatto da solo. "Non scombussoliamo troppo": i video devono uscire COME quelli degli ultimi 3 giorni (29-31/12), con lo stesso metodo, migliorando solo le skill. Cioè: idea scelta da te su cosa va ora, estetica e animazioni FATTE APPOSTA per quell'idea (non sempre lo stesso aspetto), copione forte, e se manca l'attrezzo o la skill la impari e la aggiungi.
molte views li hai fatti da solo". Quindi: si usa la TECNICA DEI NOSTRI VIDEO CHE VANNO MEGLIO (`data/views.json`; oggi: Italia piena di omini come
"8 miliardi", 68 mila), fatta liberamente come nei giorni dei video riusciti (29-30/12, idea e regia scelte dalla sessione). Cambiano l'idea e la storia,
non la tecnica. Si passa a un'altra tecnica solo se i numeri dicono che va meglio (almeno 2 video sopra la mediana con quella tecnica).
**Gio 31/12 14:13-14:14 (vale per ogni video automatico):** il video del giorno è A CASO, con l'idea presa guardando cosa va su
YouTube in questo momento (script concorrenti della skill video-forte). Si VARIA formato, stile e tecnica (globo, mappe 2D, regioni 3D, città,
disegni, dati...), restando nel tema del canale (Italia, mappe, geografia) e con la qualità degli ultimi video (8 miliardi, Sicilia, Primo sole).
Le regioni 3D sono UN attrezzo, non lo stile fisso. I video che Gio mostra o chiede in discussione servono a IMPARARE (tecniche e lezioni nelle
skill), non sono un modello da ripetere.

## Metodo del video unico (Gio 31/12, obiettivo 1 milione)
**Prima di tutto leggi la skill `video-forte`**: metodo completo, soglie, e lo script che in un minuto mostra cosa va oggi dai concorrenti. Prima del codice leggi la sezione "La qualità minima" (Gio 31/12 14:46): scegli il video metro della tecnica, riusa il suo codice e confronta 6 fotogrammi prima di pubblicare.
1. **20 idee**, se ne tiene UNA: si capisce in una frase e in una sola immagine. Meglio se tocca l'Italia e chi guarda
   (la tua regione, la tua provincia, gli italiani) e ha una gara o una classifica (contatore, chi resta per ultimo, chi vince).
2. **Tre versioni dei primi 3 secondi** (frase + immagine del fotogramma 0), messe a confronto PRIMA di fare il resto:
   si tiene quella che si capisce subito e ha già l'azione in corso. Mai globo fermo o che gira a vuoto all'inizio.
3. **Una sola storia che cresce** fino a una sorpresa (la risposta che non ti aspetti), non un elenco di esempi.
4. **Via le scene che non servono**: ogni secondo deve spingere verso la sorpresa. Finale corto.
5. Obiettivo in YouTube Studio: **almeno 75% che resta a guardare e 80% guardato**. "8 miliardi" ha 76% e 79%, i video
   da mille views 52-55%. Dati: progetto, `concorrenza/studio-31-dicembre.md`.

**Gio 28/12 02:38: le COPERTINE sono importanti, vanno fatte bene.** Ogni copertina: il fotogramma più forte del video
(non uno a caso), 2-4 parole enormi che fanno venire voglia di cliccare, un solo soggetto chiaro, colori forti,
niente testo piccolo. Guarda sempre il .jpg della prova: se non convince, cambia `copertina_secondo` o il testo,
oppure disegnala apposta. Una copertina debole conta come un errore.

**Gio 28/12 20:24: "Per tutti i video devi dare il meglio sempre."** Nessun video "abbastanza buono": idea, regia,
effetti visivi (lista in formati-globo), suoni e copertina al massimo ogni volta. Se c'è tempo per migliorare, si migliora.
Mai niente di fermo nei primi secondi (Gio 20:31): dal fotogramma 0 deve muoversi qualcosa di forte.

## La sessione (alle 8 per il video delle 12, alle 14 per quello delle 18)
1. `git pull`. Leggi `data/views.json` (views e ore online dei video): se un video recente è andato molto sopra o sotto gli altri, scrivi in una riga il perché nella sezione "COSA HA FUNZIONATO" di `formati-globo` e scegli l'idea di conseguenza. Guarda cosa è uscito oggi e nei 2 giorni prima (`data/copioni_pronti/`, storico): format e look diversi.
2. Idea: segui il "Metodo del video unico" qui sopra (20 idee, 3 versioni dei primi 3 secondi), scegli la più forte (spettacolo, si capisce in 1 secondo, tiene fino alla fine). Banca idee e
   attrezzi in `formati-globo`. Copione e regia scena per scena, su misura per l'idea.
3. Se serve un'animazione che il motore non ha, costruiscila nel motore (`DeployGio/motore` = Motore-2D) in un ramo
   `claude/video-AAAAMMGG-HHMM`, come attrezzo riusabile (interruttore del copione, senza regole di canale). Prima guarda
   se c'è già qualcosa da riusare (attrezzi del globo, disegni, scene degli altri video).
4. Prova: `gh api -X POST repos/DeployGio/motore/actions/workflows/monta.yml/dispatches -f ref=<ramo o main> -f "inputs[canale]=mappamondo" -f "inputs[prova]=prove/<file>.json"`
   (il file di prova sta nel motore, cartella `prove/`, sul ramo usato). Controlla foglio di fotogrammi + copertina
   (skill `video-mappamondo` punto 4). Massimo 5 prove.
5. Quando è giusto: copione in `data/copioni_pronti/AAAAMMGG-HHMM-slug.json` (data di oggi, HHMM = 1200 o 1800), commit e push
   su `main` (se rifiutato `git pull --rebase`), poi montaggio vero dello stesso ramo:
   `gh api -X POST repos/DeployGio/motore/actions/workflows/monta.yml/dispatches -f ref=<ramo o main> -f "inputs[canale]=mappamondo" -f "inputs[copione]=<slug>"`.
   Appena montato si carica da solo, programmato per il suo orario (YouTube + TikTok). Se l'orario è già passato,
   esce subito.
6. Se dopo 5 prove ha ancora errori, NON esce: scrivilo nella discussione Mappamondo.
7. Se hai aggiunto cose al motore (Gio 29/12 14:17: "fallo in automatico, aggiungicele"): quando il montaggio vero è riuscito e il video
   è caricato, apri la PR del ramo e uniscila TU nel motore, senza card e senza chiedere a Gio. Solo aggiunte già provate (file nuovi, attrezzi
   che si accendono dal copione): se la modifica cambia come funziona il motore per gli altri video, chiedi prima a Gio.
   Scrivi l'attrezzo in `formati-globo` (campi, esempio, trappole). Averlo nel motore NON obbliga a riusarlo: ogni video resta fatto
   apposta per la sua idea.
8. Riassunto di una riga nella discussione Mappamondo: titolo, idea, orario, eventuali problemi.

## Regole fisse
- VOCE (Gio 30/12: "usa pure la voce della femmina, ho l'impressione che parla meglio italiano"): usa spesso la voce femminile it-IT-IsabellaNeural, almeno un video su due, scegliendo la voce adatta all'idea. Nel copione del motore: `"voce": {"voce": "it-IT-IsabellaNeural", "velocita": "+6%", "tono": "+2Hz"}`; nei video fatti a mano la usi tu nell'edge-tts.
- MUSICA DIVERSA OGNI VIDEO (Gio 28/12): scegli la canzone di `music/` adatta all'umore del video (epica, misteriosa, allegra, tesa...) e MAI una delle ultime 5 usate. Segna ogni scelta in `data/musiche_usate.json` (data, ora, video, file). Nel copione del motore va nel campo `"musica"` (parte del nome del file); nei video fatti a mano la metti tu nel mix.
- Mai chiavi API, mai `python -m clipping.main` in locale, mai spendere soldi.
- In questo repo non si cambia codice né workflow (`clipping/`, `video/`, `scripts/`, `.github/`): solo copioni, dati e skill.
  Le capacità nuove di montaggio vanno nel motore con le sue regole (`docs/regole-motore.md`).
- Mai usare copioni o video vecchi. Mai toccare gli orari o la coda senza che Gio lo chieda.
- Un montaggio con `copione` carica SUBITO il video programmato: lancialo solo quando la prova è giusta.
- monta.yml ha una coda per canale: non lanciare una prova se un'altra del canale è in attesa (la annulla).
- I cambi "per oggi" chiesti da Gio valgono un giorno solo.
