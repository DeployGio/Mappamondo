"""Pubblicazione diretta all'ora esatta (Gio 14/12): niente programmazione su YouTube.

La mattina i video vengono montati e messi da parte nella release in bozza "in-uscita-nascosti" del repo, ognuno con il suo
orario (data/in_uscita.json). All'orario, il workflow "Pubblica all'orario" li carica su YouTube già PUBBLICI.
Così nessuno vede il video prima dell'uscita, e su YouTube esce davvero a quell'ora.
"""
from __future__ import annotations

import json
import os
import subprocess
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .config import DATA

FILE = DATA / "in_uscita.json"
TAG = "in-uscita-nascosti"  # release in BOZZA (Gio 24/12): la vede solo chi può scrivere nel repo
ANTICIPO_MIN = 6  # un video si può caricare fino a 6 minuti prima del suo orario (il caricamento dura 2-4 minuti)


def diretta(cfg: dict) -> bool:
    return cfg["video"].get("pubblicazione", "programmata") == "diretta"


def load() -> list[dict]:
    return json.loads(FILE.read_text(encoding="utf-8")) if FILE.exists() else []


def _save(items: list[dict]) -> None:
    FILE.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")


def _gh(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["gh", *args], capture_output=True, text=True, timeout=600, env=os.environ.copy())


def taken() -> set[str]:
    """Orari già occupati da un video montato in attesa (formato "AAAA-MM-GG HH:MM", ora locale)."""
    return {it["ora_locale"] for it in load()}


def hold(video: Path, item: dict, sc: dict, when: datetime) -> bool:
    """Mette da parte un video montato per il suo orario. False se non riesce a salvarlo."""
    name = f"{video.parent.name}.mp4"
    if _gh("release", "view", TAG).returncode != 0:
        _gh("release", "create", TAG, "--title", "Video in uscita", "--draft",
            "--notes", "Video montati che aspettano il loro orario: escono su YouTube già pubblici all'ora giusta.")
    files = []
    tmp = Path(tempfile.gettempdir()) / name
    tmp.write_bytes(video.read_bytes())
    files.append(str(tmp))
    cov = video.parent / "copertina.jpg"
    if cov.exists():
        ctmp = Path(tempfile.gettempdir()) / name.replace(".mp4", ".jpg")
        ctmp.write_bytes(cov.read_bytes())
        files.append(str(ctmp))
    r = _gh("release", "upload", TAG, *files, "--clobber")
    if r.returncode != 0:
        print(f"Non riesco a mettere da parte il video per l'orario: {r.stderr[-300:]}")
        return False
    items = load()
    items.append({"file": name, "ora": when.isoformat(), "ora_locale": when.strftime("%Y-%m-%d %H:%M"), "item": item,
                  "copione": {k: sc.get(k) for k in ("titolo", "descrizione", "tag", "credits", "formato", "voto_revisione")}})
    items.sort(key=lambda x: x["ora"])
    _save(items)
    print(f"Video pronto, esce su YouTube alle {when.strftime('%d/%m %H:%M')}: {name}")
    return True


def _norm(t: str) -> str:
    import re
    return re.sub(r"[^a-z0-9àèéìòù ]+", "", (t or "").lower()).strip()


def _gia_usciti() -> tuple[set[str], set[str]]:
    """Gio 19/12: lo stesso video non deve MAI uscire due volte. Titoli e argomenti già usciti: storico,
    pubblicati a mano e (se si riesce) gli ultimi 50 video veri del canale su YouTube."""
    titoli, argomenti = set(), set()
    for nome in ("storico.json", "pubblicati_a_mano.json"):
        f = DATA / nome
        if f.exists():
            for x in json.loads(f.read_text(encoding="utf-8")):
                titoli.add(_norm(x.get("titolo")))
                argomenti.add(_norm(x.get("argomento")))
    try:
        from googleapiclient.discovery import build
        from .youtube import credentials
        yt = build("youtube", "v3", credentials=credentials(), cache_discovery=False)
        up = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
        for v in yt.playlistItems().list(part="snippet", playlistId=up, maxResults=50).execute().get("items", []):
            titoli.add(_norm(v["snippet"]["title"]))
    except Exception as e:
        print(f"Elenco video del canale non letto (controllo solo sullo storico): {e}")
    titoli.discard("")
    argomenti.discard("")
    return titoli, argomenti


def publish_due(cfg: dict) -> int:
    """Carica come PUBBLICI i video il cui orario è arrivato (o arriva entro ANTICIPO_MIN). Restituisce quanti."""
    from . import tiktok, topics, youtube
    items = load()
    now = datetime.now(timezone.utc)
    due = [it for it in items if datetime.fromisoformat(it["ora"]) - timedelta(minutes=ANTICIPO_MIN) <= now]
    # Gio 23/12: GitHub salta spesso le partenze programmate -> con video.programma_youtube il video si carica SUBITO
    # (appena montato) già programmato: YouTube lo rende pubblico da solo all'orario, Buffer lo manda a TikTok alla stessa ora.
    prog = bool(cfg["video"].get("programma_youtube")) and cfg["video"].get("privacy") == "public"
    if prog:
        due += [it for it in items if it not in due and datetime.fromisoformat(it["ora"]) - now >= timedelta(minutes=20)]
    if not due:
        print("Nessun video da pubblicare adesso. Prossimi: " + ", ".join(it["ora_locale"] for it in items) if items else "Nessun video in attesa.")
        return 0
    done = 0
    left = [it for it in items if it not in due]
    titoli, argomenti = _gia_usciti()
    doppi = [it for it in due if _norm((it.get("copione") or {}).get("titolo")) in titoli
             or _norm((it.get("item") or {}).get("argomento")) in argomenti]
    for it in doppi:  # già uscito: tolto dalla coda, mai ripubblicato
        print(f"GIÀ USCITO, non lo ripubblico e lo tolgo dalla coda: {(it.get('copione') or {}).get('titolo')} ({it['file']})")
        _gh("release", "delete-asset", TAG, it["file"], "-y")
        _gh("release", "delete-asset", TAG, it["file"].replace(".mp4", ".jpg"), "-y")
    due = [it for it in due if it not in doppi]
    with tempfile.TemporaryDirectory() as d:
        for it in due:
            late = (now - datetime.fromisoformat(it["ora"])).total_seconds() / 60
            if late > 60 * 3:  # più di 3 ore di ritardo: esce lo stesso, ma lo segnalo
                print(f"Attenzione: {it['file']} esce con {late:.0f} minuti di ritardo")
            r = _gh("release", "download", TAG, "-p", it["file"], "-D", d, "--clobber")
            path = Path(d) / it["file"]
            if r.returncode != 0 or not path.exists():
                print(f"Video in uscita non trovato ({it['file']}): {r.stderr[-200:]}")
                left.append(it)
                continue
            cov = Path(d) / it["file"].replace(".mp4", ".jpg")
            _gh("release", "download", TAG, "-p", cov.name, "-D", d, "--clobber")
            try:
                ora = datetime.fromisoformat(it["ora"])
                futuro = prog and ora - datetime.now(timezone.utc) >= timedelta(minutes=15)
                vid = youtube.upload(cfg, path, it["copione"], ora if futuro else None, cov if cov.exists() else None)
            except Exception as e:
                print(f"Pubblicazione non riuscita ({it['file']}): {e}")
                left.append(it)
                continue
            topics.record(it["item"], it["copione"], vid, it["ora"])
            tiktok.accoda(path, it["copione"], vid, cov if cov.exists() else None, esce=ora if futuro else None)  # Gio 20/12: anche su TikTok tramite Buffer (se acceso)
            _gh("release", "delete-asset", TAG, it["file"], "-y")
            _gh("release", "delete-asset", TAG, cov.name, "-y")
            done += 1
            print(f"{'Programmato su YouTube' if futuro else 'Pubblicato adesso'}: https://youtube.com/shorts/{vid} (orario {it['ora_locale']})")
    left.sort(key=lambda x: x["ora"])
    _save(left)
    return done


if __name__ == "__main__":  # python -m clipping.uscita (workflow "Pubblica all'orario", dipendenze leggere)
    from .config import load_config
    _cfg = load_config()
    if not _cfg.get("attivo", False):
        print("Interruttore spento (attivo: false). Nessuna azione.")
    else:
        publish_due(_cfg)
