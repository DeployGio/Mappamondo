# PRIMA DI TUTTO (notte del 18/12)
- Gio 17/12 sera (via di mezzo): nel giro del mondo classico di base niente intro, la prima frase è già la prima tappa
  ("In Belgio ci sono i bretzel."). Frase breve solo se serve a capire l'argomento (raviolo, pasta). Vedi claude-qui.md.
- NUOVO SCHEMA (Gio 17/12): 9:00 classico, 13:00 indovina/vero o falso a giorni alterni, 18:00 classico. Il programma ora
  sceglie il copione per format (clipping/palinsesto.py): lancia `python3 -m clipping.palinsesto` prima e dopo aver scritto.
- Piano al 17/12 12:30: 17/12 18:00 raviolo (montato). 18/12: 9:00 cappelli (montato), 13:00 indovina la casa (`20261217-0120`, TEST indovina corto),
  18:00 mostri delle leggende (`20261219-0800`, era riserva, mondo). 19/12: 9:00 pasta delle regioni (`20261220-0900`, era riserva, paese),
  13:00 vero o falso invenzioni (`20261217-0110`), 18:00 MANCA un classico.
- Stanotte quindi: 1 classico per il 19/12 18:00 + 2 classici e 1 indovina per il 20/12 come scorta/riserva (le riserve sono state usate).
- Scala del 18/12 sera = mondo (mostri): il 19/12 alle 9:00 è la pasta delle regioni (paese), ok.
- Varietà: usati invenzioni (storia), cappelli (vestiti), case. Prima dei cani c'erano animali, feste, cibo (ravioli): cibo già 4 volte negli ultimi 12.
- Lanciato stanotte "Trascrivi video (Whisper)" sugli ultimi 3: leggi `data/trascrizioni/` e correggi i nomi capiti male.
- Guardare a 1 fps i cappelli: le foto di persone (evzoni, gondolieri, Sami) passano col ritaglio? Il copione ha "soggetto": "persone".

# Lavoro per la prossima notte

## Per primi
- Leggere i risultati del test "gancio aperto" (cena di Natale, vero o falso) appena ci sono statistiche: retention contro la media.
- Polo nord: alone bianco a raggi e anello chiaro (texture del globo vicino al polo) in tutti i video del Nord Europa; e ovale chiaro in Antartide. Correggere in `video/src/Globe.tsx` (GlobeRaster) o in `scripts/texture_globo.py`, provare con still su Islanda/Svezia.
- Ritagli sporchi (16/12: grizzly, orso, coccodrillo col bordo dritto): scartare il ritaglio se la maschera tocca il bordo della foto, usare la forma "cerchio" per quell'adesivo.
- Arrivo su un paese: 2-3 s senza adesivo (Giappone, India, Sudafrica negli animali; Ungheria, Spagna nelle feste). Far uscire il primo adesivo prima (in `_atlas_stop`: `first` e `_word_time`).
- trascrivi.py: salvare la pronuncia del copione in `data/esecuzioni.json` e controllare anche quei nomi.
- Gyoza del video raviolo: la foto era zucchero filato. Controllare se il filtro CLIP "sembra altro" può aggiungere "a photo of candy" per i cibi.
- Guardare a 1 fps il primo video con il nome della regione in alto (dolci di Natale delle regioni): leggibile? copre gli adesivi?

## Da prima (ancora aperti)
- Adesivi: per animali/statue cercare "<nome> sculpture close-up", scartare con CLIP le immagini dove il soggetto è piccolo; 2-3 candidati a confronto. Se CLIP < soglia meglio l'adesivo con l'iniziale che una foto sbagliata (pato = calciatore, unicorno = edificio).
- Prima tappa: l'adesivo deve uscire quando la voce dice il nome anche nella frase con l'intro (controllare _word_time sulla prima scena).
- Durata montaggio ~45 min (Commons lento): cache delle immagini già usate.
- Copertine: YouTube le rifiuta finché il canale non è verificato col telefono.

## Fatto il 17/12 (tolto dalla lista)
- Adesivo senza foto gigante con una lettera (ora parola intera, niente "grande"); filtro sui nomi dei file Commons (cuore, roccia...).

## Fatto il 15/12 (tolto dalla lista)
- Doppio adesivo al ritorno, paesi visitati troppo accesi, Russia rimpicciolita, nome della regione nella scala paese.

## Dal video "Dolci di Natale" v2 (15/12)
- Scala "paese": gli adesivi delle tappe passate si ammucchiano sull'Italia (10 cartoline una sopra l'altra). In scala paese le vecchie vanno nascoste o rimpicciolite molto di più.
- Zelten: l'unica foto giusta su Commons ("Zelten Trentino.jpg") aveva CLIP 0.223; soglia abbassata a 0.215 (il filtro "sembra altro" scarta già persone/edifici/scritte).

## DA FARE (Gio 15/12: "perché rimonti tutto per un solo frame?")
- Workflow "Cambia un'immagine": input = nome del video (asset) + elemento + nuova ricerca. Salvare props.json, voce/audio e cartella run/ di ogni video (artifact o release "pezzi") quando si monta; il workflow scarica i pezzi, cerca SOLO la nuova foto, aggiorna props e rifà solo `remotion render` (10-15 min invece di 45).
- Cache delle immagini Commons già scelte (query -> file) per non rifare ricerche e CLIP ogni volta.
