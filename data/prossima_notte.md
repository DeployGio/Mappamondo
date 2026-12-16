# PRIMA DI TUTTO (notte del 17/12)
- Oggi 16/12: 9:00 animali pericolosi (formula B), 13:00 vero o falso maschere (`20261216-0200`), 18:00 indovina strumenti (`20261216-0210`, TEST scalata di difficoltà).
- **Domani 17/12 gli orari prendono i copioni in ordine alfabetico:** ora in coda ci sono `20261216-0300` cani (formula B, va bene per le 9:00)
  e `20261216-0310` feste d'Europa (presentazione "sorpresa", NON vero o falso). Scrivi il vero o falso e l'indovina del 17/12
  con un nome che venga PRIMA della riserva feste (es. `20261216-0305-...` e `20261216-0306-...`), oppure rinomina le riserve.
- Riserva ravioli (`20261219-0900`): il validatore dà errore (solo Asia+Europa): aggiungi un paese di un altro continente o cambiala.
- Leggi `data/trascrizioni/` (workflow "Trascrivi video (Whisper)", lanciato il 16/12): ogni nome "da controllare" va corretto in `data/pronuncia.json`.
- Trascrizioni del 16/12: "mamba" sentito come "mamma", "makowiec" come "macovic". `scripts/trascrivi.py` controlla solo i nomi di `data/pronuncia.json`: salvare anche la pronuncia del copione nell'esecuzione (`data/esecuzioni.json`) così li controlla tutti.
- Varietà: oggi usati maschere (feste), strumenti (musica), e in riserva cani (animali) e feste. Evita feste/carnevale per qualche giorno.

# Lavoro per la prossima notte

## Per primi
- Leggere i risultati del test "gancio aperto" (cena di Natale, vero o falso) appena ci sono statistiche: retention contro la media.
- Polo nord: alone bianco a raggi e anello chiaro (texture del globo vicino al polo) in tutti i video del Nord Europa; e ovale chiaro in Antartide. Correggere in `video/src/Globe.tsx` (GlobeRaster) o in `scripts/texture_globo.py`, provare con still su Islanda/Svezia.
- Ritagli sporchi (16/12: grizzly, orso, coccodrillo col bordo dritto): scartare il ritaglio se la maschera tocca il bordo della foto, usare la forma "cerchio" per quell'adesivo.
- Arrivo su un paese: 1-2 s senza adesivo (Giappone, India, Sudafrica nel video animali). Far uscire il primo adesivo prima.
- Guardare a 1 fps il primo video con il nome della regione in alto (dolci di Natale delle regioni): leggibile? copre gli adesivi?

## Da prima (ancora aperti)
- Adesivi: per animali/statue cercare "<nome> sculpture close-up", scartare con CLIP le immagini dove il soggetto è piccolo; 2-3 candidati a confronto. Se CLIP < soglia meglio l'adesivo con l'iniziale che una foto sbagliata (pato = calciatore, unicorno = edificio).
- Prima tappa: l'adesivo deve uscire quando la voce dice il nome anche nella frase con l'intro (controllare _word_time sulla prima scena).
- Durata montaggio ~45 min (Commons lento): cache delle immagini già usate.
- Copertine: YouTube le rifiuta finché il canale non è verificato col telefono.

## Fatto il 15/12 (tolto dalla lista)
- Doppio adesivo al ritorno, paesi visitati troppo accesi, Russia rimpicciolita, nome della regione nella scala paese.

## Dal video "Dolci di Natale" v2 (15/12)
- Scala "paese": gli adesivi delle tappe passate si ammucchiano sull'Italia (10 cartoline una sopra l'altra). In scala paese le vecchie vanno nascoste o rimpicciolite molto di più.
- Zelten: l'unica foto giusta su Commons ("Zelten Trentino.jpg") aveva CLIP 0.223; soglia abbassata a 0.215 (il filtro "sembra altro" scarta già persone/edifici/scritte).

## DA FARE (Gio 15/12: "perché rimonti tutto per un solo frame?")
- Workflow "Cambia un'immagine": input = nome del video (asset) + elemento + nuova ricerca. Salvare props.json, voce/audio e cartella run/ di ogni video (artifact o release "pezzi") quando si monta; il workflow scarica i pezzi, cerca SOLO la nuova foto, aggiorna props e rifà solo `remotion render` (10-15 min invece di 45).
- Cache delle immagini Commons già scelte (query -> file) per non rifare ricerche e CLIP ogni volta.
