# Notte del 22/12
- Gio 20/12 23:06: da ora UN video al giorno alle 12:00. Scrivi 1 copione per il 22/12 (file 20261222-1200-...). Segui docs/claude-qui.md (nuovo) e la skill video-mappamondo. Evita natale, cibo, trasporti, animali. "Il cibo di strada di ogni paese" è montato ma tenuto da parte (data/in_attesa.json): non riscriverlo.

# Notte del 21/12
- 20/12 notte (notte senza giro, prossimo giro 22/12): scritti per il 21/12 "Le decorazioni di Natale di ogni paese" (10:00, famiglia natale) e "Il cibo di strada di ogni paese" (13:00, famiglia cibo). Per il 22/12 evitare natale, cibo, trasporti, animali. Attenzione: due prove di monta.yml lanciate da thread diversi si annullano (concurrency: la nuova in coda sostituisce quella in coda), controllare che la propria non sia 'cancelled'.
- PROVA 20/12 NON VISTA: la prova dei 2 copioni del 21/12 (run motore 50565876953) ha montato tutto (disegni AI tutti 'ok', qualità 100) ma è durata 65 min e il caricamento in anteprime è fallito con HTTP 401 (il token della GitHub App dura 1 ora). Fotogrammi da guardare sul video vero del 21/12. Per il motore: rigenerare il token prima di 'Anteprime' e 'Salva storico' in monta.yml (con le regole del motore, card a Gio). Le risposte 402 del servizio dei disegni (2 attese per disegno) allungano molto il montaggio.

# Notte del 20/12
- 19/12 notte: scritti gatti (20/12 10:00) e vero o falso credenze del mondo (20/12 13:00). Per il 21/12 e il 22/12 mancano i vero o falso (palinsesto: castelli e fiori sono classici, finirebbero alle 13). Taxi (21/12 10:00) è sotto i 40 s: allungarlo o rifarlo (regola 19/12). Primo giro fatto il 19/12, prossimo il 22/12 (rapporto: data/rapporti/giro-2026-12-19.md).
- Lo step `solo_foto` citato in claude-qui.md non esiste nel workflow "Monta i video" del motore: si usa `prova` con il copione intero.

# PRIMA DI TUTTO (notte del 19/12)
- Gio 17/12 sera (via di mezzo): nel giro del mondo classico di base niente intro, la prima frase è già la prima tappa
  ("In Belgio ci sono i bretzel."). Frase breve solo se serve a capire l'argomento (raviolo, pasta). Vedi claude-qui.md.
- Piano dopo la notte del 18/12 (`python3 -m clipping.palinsesto`): 19/12 9:00 pasta delle regioni, 13:00 vero o falso invenzioni,
  18:00 taxi (TEST giro corto). 20/12: 9:00 castelli delle regioni, 13:00 indovina il gioco, 18:00 balli d'Europa.
  21/12: 9:00 fiori simbolo, 13:00 vero o falso monumenti, **18:00 MANCA un classico**.
- Stanotte quindi: 1 classico per il 21/12 18:00 (scala paese o mondo: il 21/12 alle 13 è continente) + 22/12 (indovina alle 13) + 2 riserve classiche.
  I nomi dei file nuovi devono venire DOPO `20261221-0600` (l'orario prende il primo in ordine alfabetico per format).
- Varietà: usati stanotte trasporti, castelli (storia), giochi, danze (musica), fiori (natura), monumenti (arte). Cibo fermo da 2 giorni.
- Lanciato stanotte "Trascrivi video (Whisper)" sugli ultimi 3 (cappelli, case, mostri): leggi `data/trascrizioni/` e correggi i nomi.
- Whisper di feste e raviolo: "Turquia" e "Ukraine" invece di Turchia/Ucraina (la voce dice male i nomi italiani dei paesi?), gyoza capita "Giozza".

## Per il motore (il codice non si tocca qui: proposte da portare in DeployGio/motore con le sue regole)
- Musica che "pompa" (Gio 18/12, video delle case): in `clipping/render.py` (mix_audio) il ducking è `sidechaincompress threshold=0.015 ratio=12 release=350`: la musica sparisce sotto la voce e torna su di colpo in ogni pausa (nei quiz a ogni ⏱). Proposta: release 900-1200 ms e ratio 4-6, così sale e scende piano. Intanto `volume_musica` del Mappamondo è passato da 0.24 a 0.15.
- Primo adesivo prima: 2-5 s di paese vuoto all'arrivo (cappelli: Albania, Turchia; case: Tunisia, Italia; mostri: Polonia del loop).
- Indovina: tenere la risposta a schermo almeno 1,5 s prima del volo; l'adesivo non deve uscire quando la camera è già partita (Uros, case sec. 13-14).
- Ritaglio di persone: scartare il ritaglio se la figura è capovolta o la maschera tocca il bordo (evzone dei cappelli, sec. 9-11) e usare il cerchio.
- Calotta del polo nord bianca e seghettata (cappelli sec. 0 e 23-26): texture del globo vicino ai poli.

# Lavoro per la prossima notte

## Per primi
- Leggere i risultati del test "gancio aperto" (cena di Natale, vero o falso) appena ci sono statistiche: retention contro la media.
- (anche nel motore) Polo nord: alone bianco a raggi e anello chiaro (texture del globo vicino al polo) in tutti i video del Nord Europa; e ovale chiaro in Antartide. Correggere in `video/src/Globe.tsx` (GlobeRaster) o in `scripts/texture_globo.py`, provare con still su Islanda/Svezia.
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
