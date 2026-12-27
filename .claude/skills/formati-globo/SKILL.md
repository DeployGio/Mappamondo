---
name: formati-globo
description: Format nuovi di Mappamondo oltre al "X di ogni paese" (Quante Italie ci stanno?, Grande davvero, ecc.), sempre col globo e la regia del motore. Usala quando Gio chiede un format diverso o quando un video usa gli attrezzi riempi/porta.
---

# Format nuovi col globo (Gio 27/12)

**Gio 28/12 00:07 - DA QUESTA NOTTE i due video del giorno (12 e 16) sono SOLO format nuovi.** Non più "X di ogni paese".
Ogni video fatto apposta per la sua idea: se servono animazioni 2D invece del globo, transizioni tra una cosa e l'altra,
immagini con animazioni sopra, stile o regia diversi, si adatta tutto. Copertina adattata al format.
Escono solo video fatti bene, senza errori. Cercare tantissime idee, sceglierne una che convince, poi automatizzare.

**Gio 28/12 00:41: "devi cambiare ogni volta, non lo stesso video".** Ogni video deve SEMBRARE diverso, non solo cambiare tema:
idea, look e animazione nuovi. I due video dello stesso giorno mai con lo stesso attrezzo o lo stesso look, e mai un format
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
- Nomi dei paesi = quelli di `video/public/countries.json` del motore (es. "Stati Uniti d'America", "Svizzera").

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

## Ogni notte (2 video)
1. Scrivi almeno 15 idee nuove (anche dai 10 format sopra, rivisitati, o format mai fatti). Valuta: si capisce in 1 s?
   tiene fino alla fine (numero, sorpresa, domanda)? si vede bene col globo o con un'animazione? Scegli le 2 migliori,
   di format DIVERSI tra loro e dai 2 giorni prima (guarda `data/copioni_pronti/` e lo storico). Scrivi le idee scartate nell'`angolo`.
2. Copione: aggancio nella prima frase (niente intro), frasi corte, crescendo, finale con domanda. Numeri VERI con fonte.
3. Copertina adattata: `"copertina": ["RIGA 1", "RIGA 2"]` (max ~12 caratteri a riga), `"copertina_etichetta": "QUANTE ITALIE?"`
   (bollino in alto, "" = niente) e `"copertina_secondo": <s>` = il momento più forte (es. il contatore arrivato sulla Russia).
4. Prove del motore e controllo dei fotogrammi (foglio di 12-14 fotogrammi + copertina). Errori = correggi e riprova
   (al massimo 2 prove in più). Se resta un errore, quel video non esce: usa un format con attrezzo già provato.

## Attrezzi nuovi
- Se l'idea ha bisogno di un'animazione che il motore non ha (2D, transizione, effetto), costruiscila nel motore
  (repo `DeployGio/motore` = Motore-2D) in un ramo `claude/notte-AAAAMMGG`, come interruttore del copione, senza regole di canale.
  Usa le skill del motore: regia-video, suoni-video, retention-playbook, remotion-*, storia-vettoriale/personaggi-toon (disegni 2D).
- Prova dal ramo (`monta.yml` con `ref=<ramo>` e `prova`), poi il montaggio vero dallo stesso ramo (`copione=<slug>`).
- Scrivi qui l'attrezzo nuovo (campi, esempio, trappole) e in discussione che il ramo è da unire (unisce Gio).

## Regole
- Ogni miglioramento va scritto qui subito.
