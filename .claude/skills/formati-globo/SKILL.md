---
name: formati-globo
description: Format nuovi di Mappamondo oltre al "X di ogni paese" (Quante Italie ci stanno?, Grande davvero, ecc.), sempre col globo e la regia del motore. Usala quando Gio chiede un format diverso o quando un video usa gli attrezzi riempi/porta.
---

# Format nuovi col globo (Gio 27/12)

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

## Regole
- Un format nuovo si prova prima (prova nella discussione Mappamondo, Gio decide). Niente cambi alla notte senza il suo sì.
- Ogni miglioramento va scritto qui subito.
