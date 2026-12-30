"""TikTok via Buffer (Gio 18/12): ogni video pubblicato su YouTube esce anche su TikTok, in automatico.

TikTok non approva app "per uso personale", quindi si passa da Buffer (piano gratis: 3 canali, API inclusa).
- quando un video esce su YouTube, `accoda()` lo copia nella release in bozza "tiktok-nascosti" e lo segna in data/tiktok_coda.json;
- il workflow "Bozze TikTok" (parte dopo "Pubblica all'orario") chiama `python -m clipping.tiktok`, che carica il video
  su Buffer e crea il post sul canale TikTok scritto in config.yaml (`tiktok_buffer_canale`): Buffer lo pubblica subito;
- `python -m clipping.tiktok controlla` scrive in data/buffer_canali.json i canali collegati a Buffer.
Serve il secret BUFFER_API_KEY. Se qualcosa va storto YouTube non ne risente: il video resta in coda e si riprova.
"""
from __future__ import annotations

import sys
import shutil
import re
import base64
import json
import os
import subprocess
import tempfile
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

from .config import DATA, ROOT

API = "https://api.buffer.com"
UPLOAD = "https://uploads.buffer.com/uploads"
CODA = DATA / "tiktok_coda.json"
CANALI = DATA / "buffer_canali.json"
TAG = "tiktok-nascosti"  # release in BOZZA (Gio 24/12): la vede solo chi può scrivere nel repo
MAX_TENTATIVI = 12


def _gh(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["gh", *args], capture_output=True, text=True, timeout=600, env=os.environ.copy())


def _load() -> list[dict]:
    return json.loads(CODA.read_text(encoding="utf-8")) if CODA.exists() else []


def _save(items: list[dict]) -> None:
    CODA.write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")


def canale_scelto() -> str:
    """Nome (o id) del canale TikTok su Buffer, da config.yaml. Vuoto = TikTok spento."""
    try:
        import yaml
        cfg = yaml.safe_load((ROOT / "config.yaml").read_text(encoding="utf-8")) or {}
        return str(cfg.get("tiktok_buffer_canale") or "").strip()
    except Exception:  # noqa: BLE001
        return ""


MAX_HASHTAG = 5  # Gio 23/12: su TikTok al massimo 5 hashtag per video


def limita_hashtag(testo: str, extra: list[str] | None = None, n: int = MAX_HASHTAG) -> str:
    """Toglie tutti gli hashtag dal testo e ne rimette al massimo n in fondo (prima quelli del testo, poi extra), senza doppioni."""
    import re
    trovati = re.findall(r"#[^\s#]+", testo or "") + ["#" + t.replace(" ", "").replace("#", "") for t in (extra or []) if t]
    visti, scelti = set(), []
    for h in trovati:
        k = h.lower()
        if k in ("#shorts",) or k in visti or len(h) < 2:
            continue
        visti.add(k)
        scelti.append(h)
    corpo = re.sub(r"[ \t]*#[^\s#]+", "", testo or "")
    corpo = re.sub(r"\n{3,}", "\n\n", corpo).strip()
    return (f"{corpo}\n\n{' '.join(scelti[:n])}" if scelti else corpo).strip()


def didascalia(script: dict) -> str:
    """Testo del post TikTok (Gio 20/12: titolo, descrizione e tag come su YouTube; Gio 23/12: max 5 hashtag)."""
    descr = (script.get("descrizione") or "").split("Crediti")[0].strip()
    testo = f"{script.get('titolo', '')}\n\n{descr}" if descr else script.get("titolo", "")
    return limita_hashtag(testo, script.get("tag") or [])[:2200]


def _ffmpeg() -> str:
    """ffmpeg di sistema; se il runner non lo ha (21/12: Pubblica all'orario) usa imageio-ffmpeg."""
    if shutil.which("ffmpeg"):
        return "ffmpeg"
    try:
        import imageio_ffmpeg  # type: ignore
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "imageio-ffmpeg"], check=True, timeout=300)
        import imageio_ffmpeg  # type: ignore
    return imageio_ffmpeg.get_ffmpeg_exe()


def con_copertina(video: Path, cover: Path | None, out: Path) -> int | None:
    """Gio 21/12: Buffer non accetta un'immagine come copertina, solo un fotogramma (thumbnailOffset).
    Aggiunge la copertina in fondo al video per 0,6 s e restituisce il millisecondo da usare come copertina."""
    try:
        if not cover or not cover.exists():
            return None
        ff = _ffmpeg()
        info = subprocess.run([ff, "-hide_banner", "-i", str(video)], capture_output=True, text=True, timeout=60).stderr
        hh, mm, ss = re.search(r"Duration: (\d+):(\d+):([\d.]+)", info).groups()
        dur = int(hh) * 3600 + int(mm) * 60 + float(ss)
        mv = re.search(r"Video:.*?, (\d{2,5})x(\d{2,5})", info)
        w, h = mv.group(1), mv.group(2)
        mf = re.search(r"([\d.]+) fps", info)
        fr = mf.group(1) if mf else "30"
        f = (f"[1:v]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1,fps={fr},format=yuv420p[c];"
             f"[0:v]setsar=1,format=yuv420p[v];[v][0:a][c][2:a]concat=n=2:v=1:a=1[ov][oa]")
        r = subprocess.run([ff, "-y", "-loglevel", "error", "-i", str(video), "-loop", "1", "-t", "0.6", "-i", str(cover),
                            "-f", "lavfi", "-t", "0.6", "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex", f,
                            "-map", "[ov]", "-map", "[oa]", "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-c:a", "aac",
                            "-ar", "48000", "-movflags", "+faststart", str(out)], capture_output=True, text=True, timeout=900)
        if r.returncode != 0 or not out.exists():
            print(f"TikTok: copertina non aggiunta ({r.stderr[-200:]})")
            return None
        return int(dur * 1000) + 250
    except Exception as e:  # noqa: BLE001
        print(f"TikTok: copertina non aggiunta ({e})")
        return None


def accoda(video: Path, script: dict, youtube_id: str | None = None, cover: Path | None = None, esce: datetime | None = None) -> bool:
    """Mette un video appena uscito in coda per TikTok. Non solleva mai errori (YouTube viene prima)."""
    try:
        if not canale_scelto():
            return False
        if _gh("release", "view", TAG).returncode != 0:  # con le bozze "create" ne farebbe una doppia ogni volta
            _gh("release", "create", TAG, "--title", "Video per TikTok", "--notes", "Coda TikTok", "--draft")
        nome = f"tt-{datetime.now(timezone.utc):%Y%m%d-%H%M%S}-{video.name}"
        with tempfile.TemporaryDirectory() as d:
            copia = Path(d) / nome
            ms = con_copertina(video, cover, copia)
            if ms is None:
                copia.write_bytes(video.read_bytes())
            r = _gh("release", "upload", TAG, str(copia), "--clobber")
        if r.returncode != 0:
            print(f"TikTok: video non messo in coda ({r.stderr[-200:]})")
            return False
        items = _load()
        items.append({"file": nome, "titolo": script.get("titolo", ""), "didascalia": didascalia(script),
                      "youtube": youtube_id, "quando": datetime.now(timezone.utc).isoformat(), "tentativi": 0,
                      "copertina_ms": ms or 1500, **({"esce": esce.astimezone(timezone.utc).isoformat()} if esce else {})})
        _save(items)
        print(f"TikTok: {nome} in coda")
        return True
    except Exception as e:  # noqa: BLE001
        print(f"TikTok: video non messo in coda ({e})")
        return False


# ---------- Buffer ----------

def _key() -> str:
    return os.environ["BUFFER_API_KEY"].strip()


def _gql(query: str) -> dict:
    r = requests.post(API, timeout=60, json={"query": query},
                      headers={"Authorization": f"Bearer {_key()}", "Content-Type": "application/json"})
    try:
        j = r.json()
    except ValueError:
        raise RuntimeError(f"Buffer: HTTP {r.status_code} {r.text[:300]}") from None
    if j.get("errors"):
        raise RuntimeError(f"Buffer: {j['errors']}"[:400])
    return j["data"]


def organizzazione() -> str:
    return _gql("query { account { organizations { id } } }")["account"]["organizations"][0]["id"]


def canali(org: str) -> list[dict]:
    q = "query { channels(input: {organizationId: %s}) { id name displayName service } }" % json.dumps(org)
    return _gql(q)["channels"]


def trova_canale(org: str) -> str:
    voluto = canale_scelto().lower()
    for c in canali(org):
        nomi = (c["id"].lower(), (c.get("name") or "").lower(), (c.get("displayName") or "").lower())
        if (c.get("service") or "").lower() == "tiktok" and voluto in nomi:
            return c["id"]
    raise RuntimeError(f"canale TikTok '{canale_scelto()}' non trovato su Buffer (vedi data/buffer_canali.json)")


def carica_video(org: str, video: Path) -> str:
    meta = ",".join(f"{k} {base64.b64encode(v.encode()).decode()}" for k, v in
                    (("filename", video.name), ("organizationId", org)))
    data = video.read_bytes()
    r = requests.post(UPLOAD, data=data, timeout=900, headers={
        "Authorization": f"Bearer {_key()}", "Tus-Resumable": "1.0.0", "Content-Type": "application/offset+octet-stream",
        "Upload-Length": str(len(data)), "Upload-Metadata": meta})
    if r.status_code != 201:
        raise RuntimeError(f"Buffer upload: HTTP {r.status_code} {r.text[:300]}")
    asset = r.json()["id"]
    attesa = 5
    for _ in range(10):  # aspetta che Buffer abbia elaborato il video
        q = "query { assets(input: {organizationId: %s, ids: [%s]}) { edges { node { id status } } } }" % (
            json.dumps(org), json.dumps(asset))
        stato = _gql(q)["assets"]["edges"][0]["node"]["status"]
        if stato == "ready":
            return asset
        if stato == "failed":
            raise RuntimeError("Buffer non è riuscito a elaborare il video")
        time.sleep(attesa)
        attesa = min(attesa * 2, 60)
    return asset


def etichetta_ia() -> str:
    """Etichetta "generato con IA" di TikTok (Gio 30/12): serve quando voce o immagini fatte con l'IA sembrano vere.
    Le nostre voci lo sembrano, quindi e' accesa; config.yaml `tiktok_etichetta_ia: false` la spegne."""
    import yaml
    cfg = yaml.safe_load((ROOT / "config.yaml").read_text(encoding="utf-8")) or {}
    return "metadata: {tiktok: {isAiGenerated: %s}}, " % ("true" if cfg.get("tiktok_etichetta_ia", True) else "false")


def pubblica(canale: str, asset: str, testo: str, copertina_ms: int = 1500, esce: str | None = None) -> str:
    # Gio 23/12: con "esce" (ora futura) Buffer lo programma (customScheduled) e lo manda a TikTok all'ora giusta
    quando = datetime.fromisoformat(esce) if esce else None
    if quando and quando - datetime.now(timezone.utc) > timedelta(minutes=5):
        modo = 'mode: customScheduled, dueAt: %s' % json.dumps(quando.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"))
    else:
        modo = "mode: shareNow"
    m = ("mutation { createPost(input: {text: %s, channelId: %s, schedulingType: automatic, " + modo + ", " + etichetta_ia() +
         "assets: [{video: {id: %s, metadata: {thumbnailOffset: %d}}}]}) { ... on PostActionSuccess { post { id } } "
         "... on MutationError { message } } }") % (json.dumps(testo), json.dumps(canale), json.dumps(asset), int(copertina_ms))
    d = _gql(m)["createPost"]
    if d.get("message"):
        raise RuntimeError(f"Buffer createPost: {d['message']}")
    return d["post"]["id"]


def controlla() -> None:
    org = organizzazione()
    cs = canali(org)
    CANALI.write_text(json.dumps(cs, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Canali su Buffer:", ", ".join(f"{c.get('service')}: {c.get('name')} ({c['id']})" for c in cs))
    print("Canale scelto in config.yaml:", canale_scelto() or "(nessuno: TikTok spento)")


def invia_coda() -> int:
    items = _load()
    da_fare = [it for it in items if not it.get("inviato") and it.get("tentativi", 0) < MAX_TENTATIVI]
    if not da_fare:
        print("TikTok: nessun video in coda.")
        return 0
    if not canale_scelto():
        print("TikTok spento: manca tiktok_buffer_canale in config.yaml.")
        return 0
    org = organizzazione()
    canale = trova_canale(org)
    fatti = 0
    with tempfile.TemporaryDirectory() as d:
        for it in da_fare:
            r = _gh("release", "download", it.get("release", TAG), "-p", it["file"], "-D", d, "--clobber")
            path = Path(d) / it["file"]
            if r.returncode != 0 or not path.exists():
                it["tentativi"] = it.get("tentativi", 0) + 1
                it["errore"] = "file non trovato nella release"
                continue
            try:
                it["buffer_post"] = pubblica(canale, carica_video(org, path), limita_hashtag(it.get("didascalia") or it["titolo"]), it.get("copertina_ms", 1500), it.get("esce"))
            except Exception as e:  # noqa: BLE001
                it["tentativi"] = it.get("tentativi", 0) + 1
                it["errore"] = str(e)[:300]
                print(f"TikTok: {it['file']} non inviato ({e})")
                continue
            it["inviato"] = datetime.now(timezone.utc).isoformat()
            it.pop("errore", None)
            if it.get("release", TAG) == TAG:
                _gh("release", "delete-asset", TAG, it["file"], "-y")
            fatti += 1
            print(f"TikTok: '{it['titolo']}' mandato a Buffer (post {it['buffer_post']}), esce subito su TikTok")
    _save(items[-60:])
    return fatti


def prova(nome: str) -> None:
    """Manda su TikTok un video già montato della release "anteprime-nascoste" (nome del file, oppure "ultimo")."""
    if nome == "ultimo":
        r = _gh("release", "view", "anteprime-nascoste", "--json", "assets", "-q",
                "[.assets[]|select(.name|endswith(\".mp4\"))]|sort_by(.createdAt)|.[-1].name")
        nome = r.stdout.strip()
    if not nome.endswith(".mp4"):
        nome += ".mp4"
    items = _load()
    titolo = " ".join(nome[:-4].split("-")[2:]).capitalize() if nome[:8].isdigit() else nome[:-4]
    items.append({"file": nome, "release": "anteprime-nascoste", "titolo": titolo, "didascalia": titolo, "youtube": None,
                  "quando": datetime.now(timezone.utc).isoformat(), "tentativi": 0})
    _save(items)
    print(f"TikTok: prova con {nome}")


def stato(n: int = 8) -> None:
    """Solo lettura (Gio 23/12): com'è andata su Buffer/TikTok per gli ultimi post mandati (uscito, errore, link)."""
    for it in [x for x in _load() if x.get("buffer_post")][-n:]:
        q = ('query { post(input: {id: %s}) { id status dueAt sentAt externalLink text error { message rawError } } }'
             % json.dumps(it["buffer_post"]))
        try:
            p = _gql(q)["post"]
            n_hash = (p.get("text") or "").count("#")
            print(f"{it.get('titolo')}: stato={p.get('status')} uscito={p.get('sentAt')} hashtag={n_hash} "
                  f"link={p.get('externalLink')} errore={(p.get('error') or {}).get('message')} {((p.get('error') or {}).get('rawError') or '')[:200]}")
        except Exception as e:  # noqa: BLE001
            print(f"{it.get('titolo')}: non letto ({str(e)[:300]})")


if __name__ == "__main__":  # python -m clipping.tiktok [controlla | stato | video-di-prova] (workflow "Bozze TikTok")
    import sys
    arg = sys.argv[1].strip() if len(sys.argv) > 1 else ""
    if arg == "controlla":
        controlla()
    elif arg == "stato":
        stato()
    else:
        if arg:
            prova(arg)
        invia_coda()
