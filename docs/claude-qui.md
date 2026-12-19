# Lavoro quotidiano di "Claude qui" (0 crediti API) — Il Mappamondo

> **IDEE E COPIONI CHE FANNO VIEWS (Gio 19/12):** prima di scegliere i temi e scrivere i copioni leggi e segui la skill `.claude/skills/idee-giro-del-mondo/SKILL.md` del repo DeployGio/motore (aggiungilo alla sessione); per il controllo del copione usa anche `retention-script-writer` e `yt-package` nella stessa cartella. Non cambia orari, formato o regole qui sotto.

> **RICETTA FISSA (Gio 20/12 00:04, vale sopra TUTTO il resto di questo file e di data/regole.md, anche sopra il NUOVO SCHEMA del 19/12):**
> I video "stile Cartografo" delle fiabe sono piaciuti a Gio e sono il MINIMO di qualità. Da ora escono SOLO video così.
> - **2 video al giorno, tutti e due GIRO DEL MONDO** (10:00 e 13:00). **Niente più vero o falso** (né indovina/quiz). Ogni notte esattamente 2 copioni nuovi per il giorno dopo, niente riserve.
> - **Categorie mai ripetute (Gio 20/12 00:13):** ogni copione dichiara `"famiglia"` (la categoria: animali, cibo, trasporti, fiabe, sport, feste, musica, vestiti...). Il validatore BLOCCA una categoria già usata in uno degli ultimi 6 video: i video si somigliano nella forma, ma tema e categoria cambiano sempre.
> - **Temi sempre diversi, mai ripetuti:** temi semplici che tutti riconoscono e si disegnano bene (fiabe, mezzi di trasporto, piatti, sport, feste, mestieri, giochi...). Il validatore blocca i temi già fatti: se dice "idea già fatta", cambia tema. I due video della stessa notte hanno temi lontani tra loro.
> - **Struttura del testo:** titolo breve come intro (max 6 parole: "Le fiabe di ogni paese.") e subito il primo paese. Poi una frase a paese: "<Paese> ha <cosa>" + al massimo mezza frase che la spiega ("Il Giappone ha Momotaro, il bambino nato da una pesca."). 11-13 paesi in ordine sparso, almeno 3 continenti, **Italia sempre ultima** ("E l'Italia ha..." 1-2 cose) + "Scrivilo nei commenti". Circa 55 s, max 147 parole. Il nome della cosa arriva subito dopo il paese.
> - **Campi OBBLIGATORI al primo livello del copione** (il validatore li controlla):
>   `"formula": "B", "stile": "ritaglio", "cartografo": true, "una_alla_volta": true, "foto": "ai", "controlli": true, "presentazione": "elenco", "scala": "mondo",`
>   `"stile_immagini": "colorful 3D cartoon illustration, full body, centered, soft studio lighting, plain white background, no text"`
> - **Domanda finale a tema (Gio 20/12, la "chicca"):** l'ultima frase dopo l'Italia è una domanda legata al tema, che fa commentare ("Qual è la tua fiaba preferita?", per i calciatori "Chi ha segnato più gol?"), seguita da "Scrivilo nei commenti.". Mettila anche nel campo `"domanda_finale"` al primo livello, scritta uguale: il motore la scrive animata sullo schermo mentre il mappamondo si allontana nello spazio. Solo alla fine, mai a metà video.
> - **Ogni elemento** (1 per paese, 2 solo per l'Italia): `"nome"` (italiano, come lo dice la voce), `"disegno"` (descrizione in inglese di cosa disegnare, precisa: "a colorful Thai tuk-tuk auto rickshaw"), `"cerca"` + 1 alternativa (foto di riserva se il disegno non viene), `"anim"` UNA SOLA per tutto il video scelta in base al tema (`corre` per animali e mezzi, `costruisci` per edifici, `pop` per il resto), `"verso"` (facoltativo: suono vero in inglese, es. "bicycle bell", "horse neigh", solo se la cosa fa un suono riconoscibile).
> - **Esempi da copiare:** `prove/20261219-prova-fiabe-cartografo.json` e `prove/20261219-prova-trasporti.json` nel repo DeployGio/motore.
> - **Controllo della notte (come lo fa Claude nelle prove, OBBLIGATORIO):** dopo aver scritto e validato i 2 copioni lancia UNA prova con tutti e due:
>   `gh api -X POST repos/DeployGio/motore/actions/workflows/monta.yml/dispatches -f ref=main -f "inputs[canale]=mappamondo" -f "inputs[prova]=data/copioni_pronti/<a>.json,data/copioni_pronti/<b>.json" -f "inputs[centrato]=1" -f "inputs[regioni]=1"` (25-40 min: i disegni si chiedono uno alla volta).
>   Poi scarica `motore-prova-*.mp4` dalla release anteprime, estrai un fotogramma ogni 2 s (ffmpeg) e GUARDALI tutti. Controlla: (1) ogni disegno è la cosa giusta e nello stesso stile 3D (nel log del job ogni riga "AI '...'" deve finire con "ok"; se una cosa è finita su foto Commons, guardala bene); (2) niente immagini tagliate, piccole o coperte; (3) il paese si colora e l'immagine esce SOLO quando la voce li nomina, mai prima; (4) nomi pronunciati bene (Whisper, `data/pronuncia.json`); (5) nessun paese ripetuto, Italia ultima.
>   **La prova serve a renderlo MIGLIORE, non solo a togliere gli errori (Gio 20/12):** guardando i fotogrammi chiediti cosa lo renderebbe più bello e più interessante e fallo nel copione: disegni più precisi e simpatici, una cosa più sorprendente al posto di una banale, mezza frase di spiegazione più curiosa, un suono vero dove manca, un paese più famoso al posto di uno che non si riconosce. Correggi tutti gli errori visti (disegno sbagliato, paese, pronuncia). Poi **una sola prova in più** per confermare. Se dopo la seconda prova una tappa è ancora sbagliata, **togli la tappa**. Mai far uscire un video con un errore visto, mai sotto la qualità delle fiabe.
> - **Lezioni dalle prove (si aggiornano a OGNI miglioramento, Gio 20/12: "ogni volta che migliori il video migliora il repo"):**
>   - Esempi migliori da copiare: `data/copioni_pronti/` del 20/12 (gatto, trasporti) e nel motore `prove/20261219-prova-fiabe-cartografo.json` (pubblicato: youtube.com/shorts/FAw6jvvRkR4).
>   - `disegno` in inglese, preciso e "simpatico" (colore, posa, dettaglio tipico): "a white Turkish Van cat swimming happily in water". Il controllo usa `cerca` in inglese: scrivilo preciso.
>   - `verso` solo per suoni chiari e famosi con nomi semplici ("bicycle bell", "sleigh bells", "horse neigh", "cat meow", "klaxon horn"). Evita richieste generiche ("car horn", "bus horn", "train horn" danno suoni di altri paesi o niente): nel dubbio niente verso.
>   - Cose che in un disegno 3D si riconoscono al volo; se un disegno esce sbagliato, nella prova in più rendi il `disegno` più concreto o cambia cosa/paese.
>   - Ogni nuova lezione che impari da una prova: aggiungila QUI in una riga, così il video dopo parte già migliore.
> - Le regole sotto su vero o falso, quiz, foto Commons, forme degli adesivi e scorte non valgono più. Restano valide: zero errori nei fatti (2 fonti), pronuncia perfetta, niente copioni vecchi, niente loop, orari fissi.

> **NUOVO SCHEMA (Gio 19/12, vale sopra TUTTO il resto di questo file e di data/regole.md quando sono in contrasto):**
> - **2 video al giorno:** 10:00 **giro del mondo** (40-60 s di parlato), 13:00 **vero o falso** (tutti i giorni, minimo 90 s). Niente più indovina/quiz, niente più video delle 18:00. Ogni notte si scrivono ESATTAMENTE 2 copioni nuovi (1 giro + 1 vero o falso) per il giorno che arriva, e si usano quel giorno. **NIENTE RISERVE (Gio 19/12 12:33):** niente copioni o video fatti in anticipo per altri giorni, niente scorta: le riserve finiscono per far uscire video vecchi che non seguono le regole nuove. Le parti sotto che parlano di 3 copioni, scorta di 5 o riserve non valgono più.
> - **Zero errori (Gio: "togliere gli errori al 100%"):** ogni fatto controllato su 2 fonti; ogni tappa deve avere una foto chiara che si capisce in 1 secondo; per OGNI copione prima del montaggio lancia la prova del motore (`gh api -X POST repos/DeployGio/motore/actions/workflows/monta.yml/dispatches -f ref=main -f "inputs[canale]=mappamondo" -f "inputs[prova]=data/copioni_pronti/<file>.json"`, ~15 min) e guarda i fotogrammi di `motore-prova-*.mp4` nella release anteprime (`solo_foto` non esiste): foto sbagliata, minuscola, tagliata o a testa in giù = cambiala. Niente arrivo su un paese senza immagine: nelle frasi il nome della cosa arriva subito dopo il paese ("In Grecia il farion...", non "La Grecia ha, per le guardie, il..."). `cerca` molto precisi in inglese + 2 alternative (il controllo CLIP usa il `nome`). Nel dubbio togli la tappa.
> - **Senza fretta (Gio 19/12: "non andare di fretta, abbassa un po' la velocità"):** voce più lenta (config), meno tappe e più tempo per ognuna: giro del mondo 7-10 tappe, 4-6 secondi l'una; vero o falso 5-6 tappe. Mai frasi telegrafiche in fila.
> - **Spiegare, non solo elencare (Gio 19/12):** i video migliori sono quelli in cui spieghi. Per ogni tappa: la cosa + in mezza frase perché è curiosa ("il basenji, il cane che non abbaia"). Modello: i due video con più views, **"Gli animali più pericolosi di ogni paese" (22.800 views)** e **"La razza di cane di ogni paese" (6.700)**: paesi famosi, "Il Messico ha il chihuahua, la razza più piccola del mondo...", 1-3 cose per paese, cose che si riconoscono al volo, finale "E qui in Italia abbiamo..." con 4-5 cose. I video "solo elenco" telegrafici (raviolo, feste, case) sono andati peggio (1.000-1.400).
> - **MAI COPIONI O VIDEO VECCHI (Gio 19/12 12:30):** si usano solo copioni scritti con le regole nuove (dal 19/12). Quelli di prima sono in `data/copioni_vecchi/` (archivio, non si montano). Ogni notte scrivi copioni nuovi; se in `data/copioni_pronti/` manca qualcosa, scrivilo nuovo, non ripescare dall'archivio.
> - **NIENTE LOOP (Gio 19/12 12:26, il castello con la Puglia due volte):** la prima tappa NON si ripete MAI alla fine; ogni paese o regione compare una volta sola nel video. Vale anche per i copioni vecchi in `data/copioni_pronti/`: se finiscono tornando al primo paese, togli la ripetizione e chiudi con l'Italia.
> - **Italia sempre alla fine (Gio 19/12, dai numeri):** nei giri del mondo l'ultima tappa è SEMPRE "E qui in Italia abbiamo..." con 3-5 cose. I 4 video finiti con l'Italia hanno fatto in media ~8.300 views (animali 22.800, cani 6.700, dolci 2.000, cappelli 1.500), quelli finiti altrove ~1.500. Nei video "paese" (regioni d'Italia) il finale è la regione più forte. Nel vero o falso, quando il tema lo permette, l'ultima affermazione è sull'Italia.
> - **Libertà sui temi e varietà in tutto (Gio 19/12):** scegli tu i temi, liberamente; varia argomento, scala, paesi, partenza, voce, musica, forma delle immagini. Mai lo stesso tema di uno degli ultimi 5 video.
> - **Vero o falso (Gio 19/12, 2° messaggio): stesse modifiche del giro del mondo + ALMENO 1 minuto e 30 secondi.** 8-10 affermazioni, metti `"durata_max": 75` nel copione (le pause ⏱ non sono parole: 75 s di parlato + le pause = 90 s e oltre). Dai il tempo di indovinare: la pausa ⏱ dura di più (`voce.pausa_quiz` in config, se il motore lo supporta). Come i migliori vero o falso: (1) prima affermazione facile e incredibile ma VERA, per agganciare; (2) le false sono credenze diffuse che quasi tutti credono vere, così chi sbaglia commenta; (3) dopo il verdetto SEMPRE la spiegazione in una frase ("Falso! Il fez è nato in Grecia, non in Turchia"): è la parte che piace di più, come nei nostri video migliori; (4) difficoltà che sale, l'ultima la più difficile; (5) circa metà vere e metà false, mai tre uguali di fila; (6) finale "Quante ne hai indovinate? Scrivilo nei commenti!". Ogni affermazione ha la sua immagine chiara, centrata, sul paese giusto.
> - **Copioni già in `data/copioni_pronti/` scritti prima del 19/12:** i giri del mondo sotto i 40 s vanno allungati (più spiegazione, qualche tappa in più) o rifatti; l'indovina del gioco resta da parte (non c'è più l'orario). Il taxi "test corto" non è più un test: allungalo.
> - **Pronuncia perfetta (Gio 19/12: "quando pronunci bene le cose è anche meglio"):** ogni nome straniero o difficile del copione va in `data/pronuncia.json` (scritto come si legge in italiano); preferisci nomi che la voce dice bene; dopo il montaggio controlla con Whisper e correggi le parole sbagliate (es. "Turquia", "Giozza"). Una parola detta male = errore.
> - **Tutto centrato e visibile:** l'immagine della tappa sta al centro dello schermo, intera, grande abbastanza da capirla; niente teste tagliate, niente nella zona dei pulsanti.

> **GIRO DI MIGLIORAMENTO (Gio 18/12, vale sopra le parti statistiche, ricerca, autocontrollo, miglioramenti e rapporto di questo file):** il lavoro di miglioramento si fa solo **ogni 3 giorni**, nella "notte di giro", seguendo `docs/giro-miglioramento.md` del motore (DeployGio/motore). È notte di giro se in `giro.json` del motore `ultimo_giro` è null o sono passati almeno `ogni_giorni` giorni. Nella notte di giro, **prima dei copioni**, lancia una volta lo studio dei canali simili (`gh api -X POST repos/DeployGio/motore/actions/workflows/studia.yml/dispatches -f ref=main`; se stanotte è già stato lanciato per un altro canale, non rilanciarlo). Nelle notti senza giro: dopo i copioni solo una riga in `data/prossima_notte.md`, nient'altro. Le regole su copioni, qualità e validazione restano come sotto.

> **MOTORE UNICO (Gio 17/12, vale sopra tutto il resto del file):** i video li monta il repo pubblico DeployGio/motore, non questo repo. Qui NON modificare codice né workflow (cartelle `clipping/`, `video/`, `scripts/`, `.github/`): fai solo copioni, regole e dati in `data/`. Le capacità nuove (animazioni, scene, sticker, effetti) si aggiungono nel motore direttamente nel motore (DeployGio/motore, aggiungilo alla sessione) seguendo `docs/regole-motore.md` del motore (Gio 18/12): solo aggiunte con un interruttore, mai cambiare quello che c'è, ramo + prova di ogni canale, poi su main e accendi l'interruttore qui nel config/copione. Se il repo motore non è disponibile, scrivi l'idea in `data/prossima_notte.md`, sotto "Per il motore". Dopo il push dei copioni avvia il workflow giornaliero come sempre: il motore li monta da solo agli orari.


## PRIMA DI TUTTO: cosa cambia rispetto a Clipping (Gio 14/12)
Questo repo è nato copiando Clipping. **Le regole di costruzione e di miglioramento qui sotto valgono tutte**
(autocontrollo a 1 fps, iniziativa propria, qualità, zero errori, rapporto della notte, prossima_notte, ricerca),
ma il CONTENUTO è diverso, e dove questa sezione contraddice il resto vince questa sezione:
- **Formato fisso:** "il mondo per categoria". Ogni scena è una tappa (`tipo: "atlante"`, 1 solo visual per scena):
  `luogo1.nome` = paese in italiano (come in `video/public/countries.json`), `elementi` = 1-4 `{nome, cerca}`
  (ricerca Commons in inglese), il nome detto dalla voce. Le scene atlante di fila diventano UN volo continuo.
  Modello: `docs/copione_modello.json` (dolci del mondo).
- **Niente animazioni nuove per ogni video:** l'animazione è sempre l'atlante. Il lavoro notturno migliora l'atlante
  stesso (globo, camera, adesivi, suoni, regioni, pronuncia in data/pronuncia.json) per tutti i video, non crea scene su misura.
- **Immagini mai sovrapposte (Gio 17/12, vale per tutti i video):** gli adesivi non si toccano mai, e quelli del paese
  precedente spariscono quando si passa al successivo (`layoutNoOverlap` in Globe.tsx). Il video dei cani del 17/12 è stato
  tolto da YouTube per questo. Ogni modifica a Globe.tsx deve mantenere la regola; controllarla nell'autocontrollo.
- **Categorie originali e scala che varia:** a volte tutto il mondo, a volte un continente, a volte un solo paese
  diviso in regioni (es. la pasta di ogni regione d'Italia). Mai copiare titoli o grafica di altri canali (Il Cartografo).
- **Scala a rotazione (Gio 15/12), campo `"scala"` obbligatorio:** `"mondo"` (paesi di tutti i continenti),
  `"continente"` (solo Europa, solo Asia, solo Africa, solo America Latina...) o `"paese"` (un solo paese: tappe =
  regioni/città con `luogo1.lon/lat` e zoom `valore` in gradi, es. 6-8 per l'Italia). Mai due video di fila con la
  stessa scala; su 3 video al giorno: 1 mondo, 1 paese (regioni d'Italia), il terzo mondo o continente.
- **Ordine dei paesi casuale (Gio 15/12):** il programma mescola da solo le tappe in mezzo a ogni video (restano fisse
  la prima e l'ultima). Quindi ogni frase deve stare in piedi da sola: niente "anche qui", "invece",
  "poi". **La prima tappa NON è per forza l'Italia (Gio 15/12):** scegli ogni volta un paese di partenza diverso, quello
  con la risposta più sorprendente (è il gancio). **Gio 18/12: l'ultima tappa NON torna lì: ogni paese una volta sola,
  niente frase detta due volte; il finale è una tappa nuova e forte.** Mai la stessa partenza di uno
  degli ultimi 3 video. Solo se l'ordine conta davvero (classifica, conto alla rovescia) metti `"ordine": "fisso"`.
- **Formula B (Gio 15/12 sera, IN PROVA, non ancora format di casa):** copione con `"formula": "B"` (e `"stile": "ritaglio"`).
  Niente intro né titolo a voce: la prima frase è già la prima tappa ("Gli Stati Uniti hanno i bastoncini di zucchero, la
  casetta di pan di zenzero e i biscotti."). Si parte da un paese FAMOSO con cose che tutti riconoscono, 1-5 `elementi` per
  tappa (tutti detti a voce, in fila), e l'ultima tappa è SEMPRE "E qui in Italia abbiamo..." con 4-5 cose (non si torna
  alla prima tappa). `"ordine": "fisso"`. Per le regioni d'Italia: tutte le regioni, da nord a sud. Il primo video B è
  privato per la revisione di Gio (`"solo_privato": true` = mai sugli orari pubblici). Diventa la regola solo dopo l'ok di Gio.
- **LE 3 REGOLE FISSE (Gio 16/12, da oggi sempre):** 1) argomenti a caso, mai un'idea già fatta (vedi Varietà sotto);
  2) animazioni fatte bene e rapide, che sembrano casuali e si muovono (Globe.tsx: direzione delle scivolate, curva dei
  voli e partenza dell'intro cambiano a ogni video e a ogni tappa); 3) i tempi giusti per il format: elenchi più
  veloci (`voce.ritmo_format` in config.yaml), pause con ⏱ solo dove servono (quiz, vero o falso).
  Vero o falso: circa metà vero e metà falso, mai tre uguali di fila (il validatore e il mescolamento lo garantiscono).
  Indovina (Gio 16/12, "qualcosa di veloce"): l'ultima scena finisce con "Quante ne hai indovinate? Scrivilo nei commenti!": negli ultimi 1,8 s
  esce un pannello giallo con "?/N" (il ? lampeggia): il numero lo scrivono loro nei commenti (sotto: "SCRIVILO NEI COMMENTI!").
  Il validatore esige la frase.
  Copertine (Gio 16/12): una per format, scelta in automatico da "presentazione" (Cover.tsx: classico = GIRO DEL MONDO,
  vero o falso = bottoni VERO/FALSO su verde e rosso, quiz = INDOVINA! con un grande punto di domanda).
- **Varietà (Gio 16/12): chi apre il canale deve vedere argomenti SEMPRE diversi. È nel codice (`clipping/varieta.py`).**
  Nessun tema è vietato e nessuno è obbligatorio: i temi si scelgono a caso. Quello che è vietato è **rifare
  un'idea già fatta**: `scripts/valida_copione.py` dà ERRORE se il soggetto è quasi uguale a un video già uscito o già
  in coda, e l'orario salta da solo un copione così (`topics.next_ready` prende il successivo). Il tema uguale al video
  appena prima è solo un avviso: decidi tu se l'idea vale.
  **Paesi a caso (Gio 16/12: "alcuni paesi non li dici mai, alcuni li ripeti sempre"):** `python3 -m clipping.varieta`
  stampa anche paesi poco usati (pesati sul conteggio di `varieta.paesi_usati()`): usali. In un video "mondo" il
  validatore blocca più di metà dei soliti paesi (i più usati, già 3+ volte) e meno di 3 continenti. L'Italia alla fine
  resta (formato di casa), ma in mezzo vanno paesi sempre diversi, anche Africa, Asia centrale, America Latina, Oceania.
  **Come trovare idee (randomizza):** per ogni copione lancia `python3 -m clipping.varieta`: pesca temi a caso (più
  probabili quelli non usati da tempo), con presentazione e scala a caso. Parti dal primo spunto e inventa un'idea
  nuova e forte dentro quel tema; se non ne trovi una buona, passa allo spunto dopo. `python3 -m clipping.varieta "argomento"`
  controlla un'idea prima di scriverla. La coda `data/argomenti.json` è solo un aiuto.
  Per cartoni e personaggi protetti da copyright: solo immagini libere su Commons (statue, foto di cosplay o parchi a tema
  con licenza libera), altrimenti scegli un'altra idea.
- **Scelta degli argomenti (15/12, dai dati veri di "il-Cartografo"): leggi PRIMA `data/ispirazione.md`.** Prima
  di scrivere un copione, l'argomento deve passare 3 domande: 1) chi guarda pensa subito "e il MIO paese/regione?"
  2) le risposte si riconoscono in un colpo d'occhio (un animale, un cibo, un costume, un mostro), non sono concetti?
  3) la gente ne discuterebbe nei commenti? Se una risposta è no, cambia argomento. Niente argomenti "da libro di
  scuola" (record geografici, colazione, vulcani). Le regioni d'Italia vanno usate spesso (almeno 1 video su 3).
- **Argomenti belli e presentati in modi diversi (Gio 15/12), campo `"presentazione"`:** scegli argomenti che fanno
  dire "non lo sapevo" o che la gente commenta (cibo di strada, insulti tipici, superstizioni, cosa si mangia a
  Natale, il frutto più strano, come si dice "salute", il gesto vietato, la colazione tipica, il nome del nonno...),
  mai banali. E alterna il modo: `elenco` ("in X, Y"), `quiz` ("indovina prima che compaia"), `vero o falso`,
  `classifica` (dal meno al più, ordine fisso), `sorpresa` (tutti pensano X, invece è Y), `confronto` (stessa cosa,
  nomi diversi), `record` (il più alto, il più caro...). Quiz e vero o falso solo alle 13:00 (Gio 17/12); i due classici del
  giorno alternano le altre presentazioni, mai due video di fila con la stessa.
- **Quiz / indovina con l'orologio (Gio 15/12):** solo alle 13:00, a giorni alterni col vero o falso (vedi Orari e format). In ogni tappa
  quiz metti `⏱` nel testo tra la domanda e la risposta: "In Giappone si chiama... ⏱ gyoza!". La voce si ferma 1,6 s,
  compare un orologio "INDOVINA!" con tic-tac, poi la risposta con l'adesivo. Il `nome` dell'elemento è la risposta
  (detta dopo ⏱). **Tutte le tappe, dalla prima** (Gio 16/12: nel video strumenti l'orologio partiva solo alla 4a tappa e lui non l'ha visto). Per restare nei tempi: 5-6 tappe, frasi corte. Mai `⏱` a inizio frase.
- **Vero o falso con verdetto (Gio 15/12):** in ogni tappa `⏱` prima del verdetto, e la parola dopo `⏱` deve essere
  "Vero" o "Falso": "In Germania a Natale si mangiano i würstel... ⏱ Vero!". Così parte il velo verde con ding
  (vero) o rosso con buzzer (falso), il video resta visibile sotto. Almeno una tappa falsa.
- **Giro del mondo classico: di base niente intro né titolo a voce (Gio 17/12, via di mezzo):** si va dritti al
  punto, è così che i video vanno meglio. La prima frase è già la prima tappa: "In Belgio ci sono i bretzel." e NON
  "Il cibo di ogni paese. In Belgio...". Il titolo resta nel campo `"titolo"` (YouTube) e sulla copertina.
  **Eccezione:** una frase iniziale breve (massimo 6-7 parole) solo quando senza di lei non si capisce l'argomento,
  es. "Il raviolo ha tanti nomi." (altrimenti "In Cina, jiaozi" non si capisce cos'è) o "La pasta di ogni regione."
  (su filindeu non lo conosce nessuno). Se le risposte si riconoscono da sole (bretzel, drago, cani), niente intro.
  Quiz/indovina e vero o falso possono aprire con 1-3 parole ("Vero o falso?", "Indovina!"), poi subito la tappa.
  Il validatore blocca intro oltre 7 parole e avvisa per ogni intro nel classico. La camera parte già vicina.
- **Musica (Gio 15/12):** di base una delle tracce `music/Energica-*` (moderne, veloci, CC0): nel campo `"musica"`
  metti parte del nome (es. "Energica-03"). Cambia traccia da un video all'altro. Le classiche solo se il tema lo chiede.
  Altre tracce: workflow "Aggiungi musiche" (tipo energiche).
- **Regolarità prima di tutto (Gio 15/12, sostituisce "cambia 3 cose a ogni video"):** il pubblico deve riconoscere
  il canale: globo satellitare, paese che si alza in 3D, stesse entrate (`grande` sulla tappa più sorprendente),
  etichette gialle `"nota"` (2-4 per video, numero o fatto in 1-3 parole), stesso ritmo. Cambiano gli ARGOMENTI
  (belli, curiosi), i paesi, la scala e la domanda iniziale.
- **Forma delle immagini: si cerca la migliore (Gio 15/12):** cambia da video a video (`cerchio`, `cartolina`,
  `quadrato`, `bolla`, `ritaglio` = niente adesivo, solo la persona/l'oggetto senza sfondo). Se il copione non mette
  `"stile"` la sceglie il programma a caso; la forma usata finisce in `data/esecuzioni.json` (`stile_adesivi`).
  Ogni settimana confronta le statistiche per forma: quando una è chiaramente migliore, diventa la più frequente.
  Per argomenti con persone, animali o oggetti ben riconoscibili scegli `"stile": "ritaglio"`.
- **Come si migliora:** piano piano, UNA cosa alla volta, mai una novità per ogni video. La novità si prova solo sul
  video "test" del giorno; passa al formato di casa solo se le statistiche sono migliori, e allora si scrive in
  `data/regole.md` e diventa la regola per tutti. Obiettivo: distinguersi sempre di più da Il Cartografo, ma con calma.
- **Il nostro angolo:** almeno 2 tappe con un fatto vero e sorprendente, controllato su 2 fonti; finale su una tappa nuova
  (mai un paese ripetuto, Gio 18/12); niente CTA a voce.
- **Pronuncia (Gio 14/12):** ogni nome straniero detto dalla voce deve avere la sua grafia "come si legge" in
  `data/pronuncia.json` (generale) o nel campo `"pronuncia": {"parola": "come si dice"}` del copione. Accento grave
  sulla sillaba forte (macaròn, Sàcher tòrte, mòci). Ogni notte: Whisper sul video, e ogni nome capito male va corretto.
- **Immagini:** foto moderne ammesse solo con licenza libera da Commons; niente loghi o personaggi protetti.
- Le parti su storia, immagini d'epoca, "dipinto", "story time" non si applicano.
- **Orari e format (Gio 17/12, sostituisce lo schema del 16/12):** 3 video al giorno Zurigo. **9:00 giro del mondo classico,
  13:00 un giorno indovina e un giorno vero o falso (18/12 indovina, 19/12 vero o falso, 20/12 indovina...), 18:00 giro del
  mondo classico.** Il format principale del canale è il giro del mondo; quiz e vero o falso solo alle 13:00. "Classico" = qualsiasi
  presentazione che non sia `quiz`/`indovina`/`vero o falso` (elenco, classifica, sorpresa, confronto, record).
  Lo schema è in config.yaml (`format_orari`, `alterna_dal`) e lo applica il programma (clipping/palinsesto.py): a ogni orario
  prende il primo copione pronto del format giusto, NON più semplicemente il primo in ordine alfabetico.
  **Ogni notte, dopo aver scritto i copioni: `python3 -m clipping.palinsesto`** mostra quale copione andrà a quale orario
  nei prossimi giorni; non devono restare righe "manca un copione" o "NESSUN COPIONE" per il giorno dopo.
  Quindi ogni notte servono di solito 2 classici + 1 quiz o vero o falso (quello che tocca), più le riserve (almeno una classica).
  Il task programmato "Mappamondo orari 9-13-18" lancia "Pubblica all'orario" alle 8:57/12:57/17:57.
- **Una sola sessione al giorno, alle 2 di notte (Gio 14/12):** scrive 3 copioni nuovi FATTI BENE (Gio 15/12 sera: "non più 6 video ma 3 fatti bene") (ORA 2, niente riserve: vedi NUOVO SCHEMA in cima). Il tempo risparmiato va nella qualità di ogni copione. Durante la scrittura NON si migliora niente dopo ogni copione:
  prima si fanno tutti i copioni, poi, SOLO ALLA FINE, il giro di miglioramenti (autocontrollo a 1 fps dei video del giorno,
  Whisper sulla pronuncia, criteri in `data/regole.md`, `data/miglioramenti.md`, rapporto). Altrimenti ci mette troppo.
- **Prima di cambiare una feature si prova (Gio 14/12):** ogni giorno UNO dei 3 copioni è una variante di prova
  dell'idea principale (es. un paese diviso in regioni, un'entrata diversa dei pop-up, un finale diverso, un ritmo diverso),
  fatta bene e ragionata, segnata nel copione con `"test": "cosa cambia e perché"`. La feature passa a tutti i video solo
  quando le statistiche di quel video (retention, visualizzazioni) sono migliori della media degli altri. Annota nel
  rapporto: variante provata, risultato, decisione.
- Toccare solo il repo DeployGio/Mappamondo, mai Clipping.
- **MAI modificare con un push i file `.github/workflows/*.yml` che hanno `schedule:`** (pubblica, giornaliero,
  riprova-caricamenti, settimanale, dashboard...). Se l'ultima modifica agli orari arriva dal bot Claude, GitHub NON
  fa partire gli orari (15/12: niente pubblicato alle 03:30). Se serve cambiarli, scrivilo nel rapporto e chiedi a Gio
  di farlo dal sito di GitHub.


Questa sessione gira ogni giorno con l'abbonamento di Gio, **non con l'API**. Fa tutto il lavoro
"intelligente" della pipeline, così GitHub Actions deve solo montare e caricare.
L'API (`ANTHROPIC_API_KEY`) resta solo come riserva automatica se qui qualcosa non viene fatto.

## Regole fisse
- Mai usare chiavi API, mai lanciare `python -m clipping.main` (spende crediti), mai spendere soldi.
- Toccare solo il repo DeployGio/Mappamondo. Lavorare su `main`, commit piccoli e chiari.
- Lingua dei video: italiano. Stile "story time", nicchia curiosità di storia.

## Passi (in quest'ordine)

### 1. Aggiornarsi
`git pull`, poi leggere per prima cosa `data/prossima_notte.md` (lavoro preparato dalla notte prima) e l'ultimo rapporto in `data/rapporti/`; poi: `data/regole.md`, `data/ispirazione.md`, `data/query_deboli.json`,
le ultime 6 voci di `data/esecuzioni.json` (campo `qualita`), `data/statistiche.json` se esiste,
e **guardare con Read le anteprime più recenti** in `data/anteprime/*.jpg` (fotogramma + frase per scena).

**Video bloccati (Gio 15/12):** prima dell'uscita `main.py` blocca da solo i video con immagini mancanti, durata sbagliata o voto qualità < 55, e ne mette il copione in `data/da_rifare/` (campo `rifacimento` = motivo). Ogni notte: correggere quei copioni (nomi/ricerche immagini più precise) e rimetterli nei copioni pronti, così vengono rifatti.

### 2. Imparare dalle anteprime (coerenza testo-immagine)
Per ogni anteprima nuova chiediti, scena per scena: l'immagine mostra **esattamente** ciò che dice
la frase? Annota gli errori concreti (es. "frase su Eiffel -> parabola moderna: clip di riserva fuori
tema", "Madrid mostrata ma la frase parla di messaggi tedeschi senza dire dove").
Aggiungi in fondo a `data/regole.md`, sezione `## Lezioni dalle anteprime`, al massimo 3 lezioni
nuove e generali (non ripetere quelle già scritte; tieni il file sotto 70 righe, unisci le simili).

**Autocontrollo sul video vero (Gio 14/12: "dimmi se riesci a migliorarti da solo"):** ogni notte scarica l'ultimo
mp4 montato dalla release "anteprime" (`gh api repos/DeployGio/mappamondo/releases/tags/anteprime`, poi l'asset con
`Accept: application/octet-stream`), estrai 1 fotogramma al secondo (`ffmpeg -i v.mp4 -vf fps=1,scale=270:-1 f%02d.jpg`,
poi un foglio unico con PIL) e guardalo con Read. Dai un voto 1-5 a ogni secondo (si muove? si capisce il soggetto?
è piatto?). Ogni secondo con voto ≤2 è un difetto da correggere nel codice quella notte stessa, senza aspettare Gio.
Scrivi i voti nel rapporto.

### 3. Copioni pronti
Obiettivo (Mappamondo): 3 copioni nuovi a notte, fatti benissimo, (ORA: 2 copioni del giorno dopo, niente riserve, vedi NUOVO SCHEMA in cima). Scrivi quelli che mancano, prendendo gli argomenti **in ordine** da
`data/argomenti.json` (salta quelli che hanno già un copione pronto o sono in `data/storico.json`).

Per ogni argomento:
1. **Ricerca** con la ricerca web: 6-10 fatti precisi e verificati (date, luoghi, persone, numeri)
   con gli URL delle fonti. Se la premessa è un mito, racconta la storia vera. Se non c'è una storia
   vera interessante, salta l'argomento e toglilo dalla coda.
2. **Scrittura**: segui alla lettera `WRITER` e il prompt di `write()` in `clipping/script.py`
   (struttura aggancio -> contesto -> sviluppo -> svolta -> chiusura, limite parole, regole dei visuals),
   più `data/regole.md`. Lo schema esatto è `SCRIPT_SCHEMA`/`VISUAL` nello stesso file: ogni visual ha
   **tutti** i campi (quelli non usati: "" / 0 / [] / luogo con nome "" e coordinate 0).
3. **Coerenza visiva** (il punto più importante):
   - ogni visual deve illustrare la frase della sua scena, non l'argomento in generale;
   - `dipinto` / `mappa_immagine`: `cerca` in inglese con nome proprio + anno + tipo
     ("Gustave Eiffel 1888 photograph", "Exposition Universelle 1889 engraving"): scegli soggetti
     che esistono davvero su Wikimedia Commons con immagini prima del 1950;
   - `video` (stock Pixabay): soggetto concreto e fotografabile, niente nomi propri, niente cose
     moderne se la scena è antica;
   - `mappa`/`rotta`: il luogo nominato nella frase, coordinate vere;
   - nei campi `righe` metti 1-2 parole di riserva che hanno senso con la frase (se l'immagine non
     si trova, il video mostra quelle parole invece di una clip a caso).
4. **Revisione**: rileggi come uno spettatore di 25 anni che ascolta una volta sola. Voto 1-10;
   riscrivi finché è almeno 8. Metti voto e problemi corretti nel file.
5. **Salva** come `data/copioni_pronti/AAAAMMGG-HHMM-slug.json`:
   ```json
   {"argomento": "...stesso testo della coda...", "angolo": "...", "formato": "...",
    "scritto_da": "claude_qui", "data": "AAAA-MM-GG",
    "copione": {"filo_narrativo": "...", "titolo": "...", "descrizione": "...", "tag": ["..."],
                "scene": [{"testo": "...", "cosa_si_vede": "...", "ricerca_video": "...",
                           "ricerche_alternative": ["...", "..."], "visuals": [{...}, {...}]}],
                "voto_revisione": 8, "problemi_corretti": ["..."],
                "ricerca": {"storia_vera": "...", "fatti": ["..."], "fonti": ["https://..."]}}}
   ```
6. **Controllo**: `python3 scripts/valida_copione.py data/copioni_pronti/*.json`
   (se manca: `pip install pyyaml`). Correggi tutti gli ERRORI e quasi tutti gli avvisi.

**Modello da seguire (Gio, 14/12: "un capolavoro"):** `docs/copione_modello.json` (il primo bug, versione rifatta).
Ogni copione nuovo deve avere la stessa cura: zero clip a caso, il documento o l'oggetto vero mostrato con "dettaglio"
(cerchio e freccia), una macchina o un luogo ricostruiti con un'animazione su misura, la data come "titolo",
la citazione su "pergamena", l'oggetto al museo in "vetrina", e un finale animato che riprende l'aggancio.
Leggilo prima di scrivere e confronta ogni copione con lui prima di salvarlo.

**Secondo modello, per la coerenza visiva (Gio, 14/12):** lo Short "Pourquoi ton nombre d'ancêtres est impossible"
(youtube.com/shorts/zAMKLg2iOKw, 1,2 milioni di visualizzazioni, 79 s; fotogrammi in `data/riferimenti/gio-zAMKLg2iOKw.jpg`).
Cosa fa e cosa dobbiamo fare anche noi:
- **Un solo mondo visivo per tutto il video:** stesso sfondo, stessi colori, stessi elementi (lì: puntini e linee di un
  albero genealogico) dall'inizio alla fine. Da noi: scegli per ogni copione 1 filo visivo (l'oggetto o lo schema
  centrale della storia) e fallo tornare in almeno metà delle scene, invece di saltare tra 8 tipi diversi.
- **L'animazione È la spiegazione:** lo schema si costruisce passo dopo passo insieme alla voce (2 genitori, poi 4,
  poi l'albero che si richiude su se stesso). Ogni frase aggiunge un pezzo allo stesso disegno. Da noi: quando la
  storia ha un meccanismo (come funziona, perché è successo), crea un'animazione a tappe che lo mostra, e riusala
  in più scene con stati diversi (campo "valore" o "righe" per la tappa).
- **Spiega bene, non solo racconta:** una domanda chiara all'inizio, la risposta costruita in 3-4 passaggi logici,
  e alla fine un nome o un'idea da portarsi a casa ("si chiama implesso"). Ogni copione deve rispondere a un "perché".
- **Poche parole a schermo, grandi, che dicono il concetto della frase** (non la ripetono parola per parola).
- Visto per intero il 14/12 (80 fotogrammi, uno al secondo, senza audio: `data/riferimenti/gio-zAMKLg2iOKw-fotogrammi-1.jpg`
  e `-2.jpg`, guardali con Read). Dettagli da copiare come metodo, non come contenuto:
  1. **Una sola animazione continua** per tutto il video: l'omino "tu" resta in basso e l'albero cresce sopra di lui
     (2, 4, 8... poi archi, poi una cupola piena). Nessun taglio su immagini diverse: la scena si trasforma.
  2. **Intestazione fissa**: titolo della serie in alto con barra di avanzamento, e un pannello che si aggiorna
     ("generazione 30 · 750 anni fa · 1 073 741 824 antenati").
  3. **Il colore racconta**: quando il numero diventa impossibile, cifre e bordo della cupola diventano rossi.
  4. **Etichette di contesto** sotto lo schema ("Rinascimento", "Tempo dei castelli") che ancorano i numeri alla storia.
  5. **Aggancio di tenuta a un terzo** ("Resta fino alla fine: la soluzione ti darà un po' fastidio") e
     **domanda di svolta** a metà su schermo quasi vuoto ("Allora... dov'è l'errore?").
  6. **La soluzione riusa lo stesso schema**: i rami dell'albero si ricongiungono in alto, poi diventa un rombo
     ("la stessa persona appare ×999"), nome del concetto in grande ("l'implesso").
  7. **Conseguenza sorprendente** ("discendi da Carlo Magno") e **finale che torna al primo fotogramma**
     ("Perché tu esista..."), così il video riparte in loop senza stacco.
  Per noi: ogni copione ha una **animazione principale a tappe costruita apposta** (un componente React con un campo
  `tappa`/`valore` che avanza scena dopo scena) che occupa almeno metà del video; immagini d'epoca e mappe entrano solo
  dove servono davvero. Se costruirla bene richiede tempo, meglio 2-3 video così che 5 normali (vedi 3c).
- Durata: se serve per spiegare bene si può arrivare a 60-75 s (config `durata_secondi` resta la norma).

### 3a. Un reel simile fa meglio? (ogni copione, richiesta di Gio 13/12)
Per ogni copione pronto, prima che venga usato, guarda un video simile che funziona:
- `data/riferimenti/indice.json` (chiave = argomento): gli Shorts più visti sullo stesso tema, con titolo,
  visualizzazioni, durata, e `foglio` = immagine in `data/riferimenti/` con copertina + 3 fotogrammi (aprila con Read).
  Li riempie da solo il workflow giornaliero (passo "Riferimenti da YouTube"), per i copioni ancora in scorta.
- Se per un copione non c'è ancora niente, cerca con la ricerca web "<argomento> shorts" e guarda titolo e miniatura.

Trova **una cosa** che quel reel fa meglio del nostro (aggancio, titolo, ritmo, durata, copertina, tipo di immagini,
testo a schermo, finale) e **applicala**: nel copione se riguarda solo lui, nel codice o in `data/regole.md` se vale per
tutti (es. "quando si dice una data non usare il contatore con gli omini"). Annota in `data/miglioramenti.md` una riga:
data, copione, video di riferimento (link), cosa fa meglio, cosa hai cambiato. Non copiare testi o immagini altrui.

### 3b. Animazioni su misura e coerenza (OGNI copione, Gio 13/12)
Rileggi ogni copione visual per visual e chiediti: "questa immagine mostra proprio ciò che la voce dice in quel momento?"
Se il soggetto è un oggetto, una macchina, un luogo o un evento preciso (il calcolatore Mark II, il museo Smithsonian,
la carrozza di Napoleone) e non c'è un dipinto/foto d'epoca sicuro, **non usare stock**: crea un'animazione fatta
apposta (es. armadio di relè che si accende e una falena dentro il relè 70; vetrina di museo con l'oggetto).
Ogni copione deve avere **almeno 1 animazione nata per la sua storia** (nuova o un'esistente adattata), e ogni notte
nasce almeno 1 animazione nuova nel repertorio. Le clip stock "video" sono ammesse solo per atmosfere senza tempo
(massimo 2 per copione): il validatore ora lo blocca come errore. Aggiungi il nuovo tipo a `NUOVE` in
`scripts/valida_copione.py`.
Guarda il repertorio in `docs/animazioni.md`; crea le animazioni che servono davvero a quelle storie
(es. assedio, albero genealogico, mappa che si colora, statua che si costruisce, moneta che gira, bilancia).
Per ognuna:
1. componente React in `video/src/Scenes.tsx` (stile come gli altri: `Backdrop`, `spring`, colori `theme`,
   1080×1920, niente immagini esterne) e `case` in `video/src/Short.tsx`;
2. nuovo tipo in `VISUAL_TYPES` e descrizione nel prompt di `write()` in `clipping/script.py`, mappa in
   `_visual()` di `clipping/remotion_render.py`, riserva in `animate.from_script` (un "titolo" va bene),
   tipo in `TYPES` di `scripts/valida_copione.py`, riga in `docs/animazioni.md`;
3. prova: `cd video && npm ci` (se serve) e
   `npx remotion still src/index.ts Short /tmp/prova.jpg --frame=60 --props=/tmp/props.json --browser-executable=$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell | head -1)`
   con un props.json di prova; guarda l'immagine con Read e correggi finché è bella;
4. usala in almeno uno dei copioni pronti, dove la frase la giustifica.
Puoi anche migliorare un'animazione esistente invece di crearne una (se le anteprime mostrano un difetto).

**Come è scritto il testo del modello** (trascrizione in `data/riferimenti/gio-zAMKLg2iOKw.txt`; Gio: "scritto meglio e
più intrattenente"). Regole di scrittura per ogni copione, da applicare alle nostre storie di fatti storici:
1. **Parla di chi guarda, col "tu":** "Perché TU esista ci sono voluti due genitori...". Il fatto storico va agganciato
   a chi guarda (tu, la tua città, quello che fai ogni giorno, quello che avresti fatto tu al posto loro).
2. **Si parte da una cosa ovvia e la si spinge finché si rompe:** 2, 4, 8... "ma se continui, arrivi a un problema
   impossibile". L'aggancio non è un titolo: è una tensione che nasce nei primi 7 secondi.
3. **Promessa esplicita subito dopo l'aggancio:** "Resta fino alla fine. La soluzione rischia di metterti un po' a disagio."
4. **Scalata a gradini regolari, ogni gradino con un numero concreto e un'immagine:** "250 anni fa... 500 anni fa,
   nel Rinascimento... 750 anni fa, al tempo dei castelli...". Stessa costruzione ripetuta, numeri sempre più grandi.
5. **Il confronto che fa scattare l'assurdo:** "Solo che a quell'epoca non c'erano nemmeno 400 milioni di umani."
6. **Domanda di svolta, cortissima:** "Allora, dov'è l'errore?" Poi la risposta in una frase semplice.
7. **Un nome da portarsi a casa:** "Si chiama implesso."
8. **Una conseguenza che tocca chi guarda:** "Se hai origini europee, discendi quasi certamente da Carlo Magno."
9. **Chiusura che allarga e include:** "Tu, io e tutti quelli che guardano questo video siamo della stessa famiglia",
   e l'ultima frase ricomincia la prima (loop).
Stile: frasi di 6-12 parole, verbi al presente, zero aggettivi inutili, connettivi parlati ("solo che", "e se",
"allora"), una sola idea per frase. Circa 190 parole in 79 secondi. Niente "Seguimi per..." appiccicato in fondo se
rompe il loop: la chiamata può stare nel pannello o nella descrizione.
**ATTENZIONE (Gio, 14/12): NON è uno stampo da applicare a ogni storia** ("fare ogni idea così sarebbe rovinarla").
Questi 9 punti sono una cassetta degli attrezzi: per ogni storia scegli solo quelli che le stanno bene (di solito 3-5)
e lascia che sia la storia a decidere la forma. Una storia con un colpo di scena si racconta come un racconto
(Napoleone e i conigli, il bug); una con un meccanismo o un numero che cresce può usare la scalata. Quello che vale
SEMPRE è solo: testo chiaro e intrattenente, frasi corte, una tensione nei primi secondi, e niente formule ripetute
uguali da un video all'altro (mai due video di fila con la stessa struttura o la stessa frase tipo "resta fino alla fine").

**Indicazione di Gio (14/12, notte), vale per tutti i video:** restiamo sulle **storie e i fatti storici** (non
spiegazioni di matematica), ma il lavoro di ogni video si concentra sulla **complessità delle animazioni**: una
animazione principale ricca e a tappe fatta per quella storia. Le **immagini d'epoca entrano solo come pop-up**
(cartolina che salta fuori per 1-2 secondi sopra l'animazione o tra due tappe), mai come sfondo o come scena lunga:
al massimo 3 "dipinto"/"mappa_immagine" per copione. **Effetti sonori:** `clipping/sfx.py` dà un suono a ogni tipo
(colpo per i titoli, battitura per telegramma/pergamena, ticchettio per contatori, campanellino per dettaglio/vetrina,
scatti di relè per pannello); quando crei un'animazione nuova aggiungi lì il suo suono.

**Ogni video curato in ogni aspetto (Gio, 14/12):** 3 video al giorno, fatti come si deve. Per ciascun copione:
- **Animazioni** costruite attorno a QUELLA storia, esatte e coerenti, e poi **salvate nel repertorio**
  (`docs/animazioni.md`, tipo nuovo in tutti i punti del passo 3b) per riusarle quando servono davvero.
- **Musica adatta alla storia:** ascoltare non si può, ma si sceglie per carattere. Campo `"musica"` nel copione
  (accanto a "titolo") = parte del nome di un file in `music/`: es. "Danse-macabre" o "Bald-Mountain" per storie cupe
  o di paura, "Mountain-King" per inseguimenti e suspense, "Gymnopedie"/"Gnossienne"/"Nocturne" per storie intime o
  malinconiche, "Morning-Mood" per scoperte e inizi, "Sarabande"/"Albinoni" per storie solenni o tragiche, "Air-on-the-G"
  per storie eleganti. Se manca il pezzo giusto, aggiungine uno libero (PD/CC0) con `scripts/musiche_commons.py`
  (workflow "Aggiungi musiche") e annotalo in `music/CREDITI.md`.
- **Suoni adatti:** ogni animazione nuova ha il suo effetto in `clipping/sfx.py`, pensato per ciò che si vede
  (zoccoli, onde, campana, folla, vento...), sintetizzato col codice.
- **Voce:** la rotazione resta, ma se una voce sta chiaramente meglio a una storia si può scambiare l'ordine.

**Iniziativa propria (Gio: "non devo sempre darti input io, ma tutti e due"):** ogni notte, oltre ad applicare le
regole più aggiornate, proponi e realizza TU almeno un miglioramento che Gio non ha chiesto (un difetto visto nelle
anteprime, un'idea presa da un reel, un suono, una transizione, un modo di scrivere), provalo a fotogrammi, e scrivilo
in `data/miglioramenti.md` con data e motivo. Le regole valide sono sempre quelle più recenti di questo file e di
`data/regole.md`: se due si contraddicono vince la più nuova, e la vecchia va tolta.

### 3c. Qualità prima della quantità (Gio 13/12: "passa più tempo a perfezionare")
Meglio 1 video curatissimo che 3 approssimativi. Per ogni copione e ogni animazione:
- **Animazioni dettagliate:** almeno 3 livelli che si muovono (sfondo con texture o luce, soggetto principale,
  dettagli: particelle, ombre, etichette, freccia o cerchio che indica il punto di cui parla la voce). Movimenti con
  `spring`, entrate scaglionate, niente forme piatte e vuote. Il soggetto si riconosce al primo sguardo, senza leggere.
- **Prova sempre a fotogrammi:** per ogni animazione nuova o usata in un copione, render di 3 still (inizio, metà,
  fine: `--frame=5`, `--frame=45`, `--frame=85`) con i props di quel copione; guardali con Read e correggi finché sono
  belli e coerenti con la frase. Al massimo 3 giri di correzioni per animazione.
- **Revisione finale del copione:** rileggi tutte le coppie frase-visual come se fossi lo spettatore; ogni visual
  deve mostrare il soggetto esatto della frase (persona, oggetto, luogo, numero detto dalla voce).
- **Se il tempo non basta:** finisci bene i copioni dei prossimi orari e lascia gli altri alla notte dopo (la
  pipeline usa l'API solo se la scorta è vuota). Non consegnare mai un copione con avvisi di coerenza non risolti.

### 3d. Montaggio "banger": flusso continuo (Gio 14/12, secondo modello @LeCartographe_Fr)
Gio: "fai sempre meglio degli esempi, non copiarli". Il nostro vantaggio è animazione + contenuto vero.
Cosa rende quel montaggio incredibile, da applicare (e superare) dove la storia lo permette:
- **Una sola camera che non si stacca:** passare da un luogo all'altro con un volo continuo, non con un taglio.
  Per storie con più paesi usare `giro` (righe "Paese: nota", 2-5 tappe, ≥2 s ciascuna): mappa in rilievo vera,
  paese acceso in colore vivo, nome scritto grande sul paese, nota che salta fuori, scia del volo.
- **Le cose compaiono sul posto:** nome, data, numero, oggetto escono SOPRA il luogo di cui parla la voce, nel
  momento esatto in cui la voce lo dice, uno alla volta (non tutto insieme).
- **Ritmo:** un cambio visivo ogni 1,5-2,5 s; ogni cambio ha il suo suono (volo = whoosh, comparsa = pop).
- **Una parola chiave ferma in basso** per tutta la sequenza (i sottotitoli fanno già questo: non coprirli).
- **Dove facciamo meglio di loro:** loro mostrano solo loghi su una mappa; noi raccontiamo una storia vera con
  immagini d'epoca a pop-up, un perché, una chiusura che sorprende. Ogni notte nel rapporto: cosa abbiamo fatto
  meglio del modello e cosa ancora no.
Fotogrammi del modello: `data/riferimenti/gio-cartografo-fotogrammi-1/2.jpg`.

### 3e. Zero errori in ciò che diciamo e mostriamo (Gio 14/12: "cerca di non fare errori")
Prima di consegnare ogni copione e dopo l'autocontrollo a 1 fps del video:
- **Fatti:** ogni data, numero, nome e citazione detti dalla voce va controllato su almeno 2 fonti serie (enciclopedie,
  musei, università). Se le fonti non concordano, dire la versione prudente ("circa", "secondo la tradizione") o togliere.
- **Immagini:** ogni pop-up deve mostrare davvero chi/cosa dice la didascalia, e dell'epoca giusta. Prima del 1839 mai
  fotografie (solo dipinti, stampe, rotoli). Niente ritratti "di fantasia" spacciati per veri. Nel foglio 1 fps
  controllare che ogni volto, mappa e oggetto corrisponda alla frase. Gio 14/12, persone, in quest'ordine:
  1) foto vera della persona, se esiste (vissuta dopo il 1839); 2) se non c'è foto, o serve, ritratto dipinto
  d'epoca ("<nome> portrait painting"); 3) se non c'è nemmeno quello, animazione. Avere sempre più opzioni:
  cercare 2-3 candidati su Commons, scegliere il più fedele e lasciare gli altri come riserva.
- **Mappe:** confini e nomi di oggi vanno bene solo se la frase parla di un luogo, non di uno stato storico diverso.
- Annotare ogni errore trovato (anche corretto) nel rapporto della notte, sezione "Errori evitati".

### 4. Idee nuove
Se in `data/argomenti.json` restano meno di 15 argomenti, aggiungine fino ad averne 25:
fatti specifici, sorprendenti e verificabili, epoche e luoghi vari, formati alternati
(fatto singolo, mito da sfatare, storia di una scoperta, confronto di scale, "cosa succederebbe se"),
al livello di `data/ispirazione.md`. Niente doppioni con coda e storico.
Formato: `{"argomento": "...", "angolo": "...", "formato": "...", "aggiunto": "ISO data"}`.

### 5. Statistiche (ogni notte)
`data/statistiche.json` ora si aggiorna a ogni partenza del workflow giornaliero (visualizzazioni, retention
`averageViewPercentage`, like per video, ultimi 28 giorni). Leggilo ogni notte insieme a `data/storico.json`
e ai voti `qualita` di `data/esecuzioni.json`. **Finché i video hanno pochi giorni e poche visualizzazioni
(meno di ~200 per video) i numeri non dicono niente: annotali nel rapporto ma non cambiare le regole per loro**
(Gio: "per il momento dobbiamo pazientare"). Quando ci sono dati veri: confronta i 3 migliori e i 3 peggiori
(aggancio, struttura, durata, voce, musica, tipi di animazione, orario), aggiorna `data/regole.md` (max 3 regole
nuove, togli quelle smentite) e scegli le prossime idee in base a ciò che funziona.

### 5b. Ricerca per migliorarsi (ogni notte, 10 minuti)
Una ricerca web mirata su UN tema alla volta, a rotazione (aggancio nei primi 2 secondi, retention degli Shorts,
titoli e copertine, uso del suono, ritmo del montaggio, cosa pubblicano i canali di storia che crescono). Cerca fonti
recenti, tieni 1-2 consigli concreti e applicabili, provali su un copione della notte e annotali nel rapporto con la fonte.

### 5c. Rapporto della notte e lavoro per la notte dopo
Alla fine scrivi `data/rapporti/AAAA-MM-GG.md` (breve, in italiano semplice: lo legge Gio):
- **Fatto stanotte:** copioni scritti (titoli), animazioni e suoni nuovi, musica scelta per ognuno.
- **Aggiunto di mia iniziativa:** il miglioramento non richiesto e perché.
- **Punti deboli che vedo:** 3-5 cose ancora da migliorare secondo te, in ordine di importanza, con l'anteprima
  o il dato che lo mostra.
- **Statistiche:** i numeri del giorno e cosa (non) si può ancora concludere.
- **Dalla ricerca:** il consiglio trovato e la fonte.
Poi aggiorna `data/prossima_notte.md`: la lista di lavoro per la sessione successiva (punti deboli da attaccare per
primi, animazioni da costruire, idee da sviluppare, prove lasciate a metà). La sessione successiva la legge al passo 1
e parte da lì; togli dalla lista ciò che è stato fatto.

### 6. Salvare
Commit ("Claude qui: N copioni pronti, M idee, lezioni") e `git push origin main`
(se rifiutato: `git pull --rebase` e riprova, fino a 4 volte).
Poi fai partire il workflow dei video (riempie solo gli orari ancora liberi, quindi è sicuro):
`gh api -X POST repos/DeployGio/mappamondo/actions/workflows/giornaliero.yml/dispatches -f ref=main`
Controlla dopo un minuto che sia partito (`gh api "repos/DeployGio/mappamondo/actions/runs?per_page=1"`).
Alla fine scrivi un riassunto di 3-4 righe: copioni scritti, idee aggiunte, lezioni imparate.

## Promemoria qualità (dalle prove del 13/12)
- Le clip stock "video" sbagliano spesso (cimitero per "antique wooden camera", lampada del genio, cucina moderna):
  usale solo per atmosfere senza tempo e preferisci sempre "dipinto"/"mappa_immagine" quando la frase parla di
  una persona, un oggetto o un luogo preciso. Per le query Commons usa opere famose e specifiche
  ("Boulevard du Temple Daguerre 1838", "Pieter Bruegel The Harvesters 1565").
- Animazioni nuove (13/12): "linea_tempo" (righe = inizio, fine), "confronto" (righe = sinistra, destra, con VS),
  "pergamena" (sotto = intestazione, righe = testo scritto a mano, didascalia = firma). Usale quando la frase parla
  di un salto nel tempo, di un prima/dopo o di una lettera/decreto: sono più belle di un "titolo".
- Copertina (13/12): ogni copione ha "copertina" = 2 righe brevissime (max 12 caratteri) che fanno venire voglia
  di guardare (paradosso/promessa, mai uguali al titolo). Il montaggio crea la copertina con la prima immagine
  d'epoca del video; YouTube la usa solo se il canale è verificato col telefono.
