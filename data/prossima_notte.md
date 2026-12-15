# PRIMA DI TUTTO (Gio 16/12 00:40: orari nuovi 9:00 / 13:00 / 18:00): i 3 video di mercoledì 16/12
- **9:00 = formula B: gli animali più pericolosi di ogni paese** (copione `20261216-0012-formula-B-animali-pericolosi.json`,
  lo monta il thread "diagnosi"). Se alle 2 NON è già in `data/in_uscita.json` per le 9:00, lascialo in `data/copioni_pronti/`.
  Il copione dei dolci di Natale (v4) è `solo_privato`: non prende orari, non toccarlo.
- **Varietà nel codice (Gio 16/12):** temi a caso con `python3 -m clipping.varieta`, mai un'idea già fatta (il validatore la blocca).
- **13:00 = un VERO O FALSO** (presentazione "vero o falso", ⏱ + Vero!/Falso!, metà vero e metà falso).
- **18:00 = un INDOVINA** (presentazione "quiz", ⏱ prima delle risposte).
- I copioni prendono gli orari in ordine alfabetico del nome file: chiama il vero o falso `20261216-0200-...` e l'indovina
  `20261216-0210-...`, le 2 riserve dopo (`20261216-0300-...`). Le vecchie riserve di cibo (ravioli, pasta) sono state rinominate 20261219/20261220 così non prendono gli orari di domani. Scegli gli argomenti con `data/ispirazione.md`.
- Da domani solo 3 video al giorno (Gio: "3 fatti bene"). L'animazione iniziale del globo resta SEMPRE (Gio 16/12).
- Il video "record del Sud America" è stato tolto dalle 11:30 (resta nella release in-uscita): non rimetterlo senza chiedere.

# Lavoro per la prossima notte

## Per primi
- Leggere i risultati del test "gancio aperto" (cena di Natale, vero o falso) appena ci sono statistiche: retention contro la media.
- Polo nord: alone bianco a raggi e anello chiaro (texture del globo vicino al polo) in tutti i video del Nord Europa; e ovale chiaro in Antartide. Correggere in `video/src/Globe.tsx` (GlobeRaster) o in `scripts/texture_globo.py`, provare con still su Islanda/Svezia.
- Whisper: huggingface.co è bloccato nella sessione notturna. Aggiungere al workflow giornaliero un passo che trascrive con faster-whisper l'ultimo video e salva il testo in `data/trascrizioni/`, così la notte dopo si confrontano i nomi stranieri.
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
