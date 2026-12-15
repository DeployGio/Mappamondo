"""Varietà degli argomenti, controllata dal codice. Nessuna API, solo regole.

Gio 16/12: chi apre il canale deve vedere argomenti SEMPRE diversi. Temi scelti a caso, nessuno vietato
o obbligatorio: l'unica cosa vietata è rifare un'idea già fatta.
1. BLOCCA (problemi): il soggetto (parole importanti dell'argomento) è quasi uguale a un video già fatto
   o già in coda (più di metà delle parole in comune), es. "il dolce di Natale" dopo "i dolci di Natale".
2. AVVISA soltanto (avvisi): stesso tema di uno dei 2 video subito prima, o tema molto usato di recente.
3. IDEE A CASO (pesca): sceglie temi a caso, più probabili quelli usati meno di recente, più un modo
   di presentarli e una scala a caso. La sessione notturna parte da lì per pensare idee nuove.
Un copione può dichiarare "famiglia": "..." per aiutare il riconoscimento; altrimenti si usano le parole chiave.
"""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

# famiglia -> radici di parole (minuscolo, senza accenti). Un argomento può stare in più famiglie.
FAMIGLIE: dict[str, list[str]] = {
    "cibo": ["cibo", "mangi", "piatt", "dolc", "frutt", "colazion", "panin", "pasta", "raviol", "formagg", "pane",
             "pizz", "ricett", "cucin", "torta", "biscott", "gelat", "salum", "zupp", "spezi", "snack", "street food",
             "carne", "pesce", "cena", "pranzo", "merend", "caramell", "cioccolat"],
    "bevande": ["bevand", "bere", "caff", "te ", "vino", "birra", "liquor", "succo", "cocktail"],
    "natale": ["natal", "regal", "babbo", "capodann", "befana"],
    "animali": ["animal", "cane", "cani", "gatt", "uccell", "pesci", "insett", "serpent", "ragn", "zoo", "razza"],
    "natura": ["record natural", "montagn", "fium", "lago", "vulcan", "deserto", "isol", "cascat", "foresta",
               "albero", "alberi", "fiore", "fiori", "pianta", "piante", "clima", "meteo"],
    "sport": ["sport", "calci", "squadr", "atlet", "olimpi", "campion"],
    "cartoni": ["cartoni", "cartone", "anime", "fumett", "supereroe", "personagg"],
    "giochi": ["gioc", "videogioc", "giocattol", "carte", "scacchi"],
    "arte": ["muse", "quadr", "dipint", "artist", "statu", "monument", "opera d'arte", "scultur"],
    "colori": ["colore", "colori", "bandier"],
    "leggende": ["leggend", "mostr", "mito", "miti", "fantasm", "strega", "superstiz", "portafortun"],
    "feste": ["festa", "feste", "festival", "carneval", "usanz"],
    "vestiti": ["costum", "vestit", "moda", "cappell", "scarpe"],
    "musica": ["music", "canzon", "cantant", "strument", "ballo", "danza"],
    "trasporti": ["auto", "macchin", "treno", "treni", "aere", "nave", "navi", "moto"],
    "marche": ["marca", "marche", "brand", "azienda", "aziende", "invenzion", "inventat"],
    "storia": ["storia", "storic", "castell", "re ", "regina", "imperator", "guerr", "antic"],
    "lingue": ["parol", "lingu", "dialett", "nome", "nomi", "cognom", "saluto"],
    "persone": ["celebr", "scienziat", "attore", "attori", "scrittor"],
    "citta": ["citta", "capital", "piazz", "palazz", "grattaciel", "ponte", "ponti"],
}

# parole che non dicono il soggetto
VUOTE = set("""il lo la i gli le un uno una di a da in con su per tra fra e o ed del dello della dei degli delle al allo alla
ai agli alle dal dalla dai nel nella nei nelle sul sulla sui ogni paese paesi regione regioni mondo nel italia italiano italiana
europa asia africa america sud nord americhe oceania continente piu meno che cosa quale quali vero falso indovina test
formula b classifica record tipico tipica tipici tipiche famoso famosa strano strana strani pazzo pazza simbolo nazionale
dove come chi non hanno ha c ce e' si""".split())

FINESTRA_FAMIGLIA, FINESTRA_LUNGA, MAX_LUNGA = 2, 12, 3
SOGLIA_SOGGETTO = 0.5


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", (s or "").lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return " " + re.sub(r"[^a-z0-9' ]", " ", s).replace("'", " ") + " "


def famiglie(argomento: str, dichiarata: str = "") -> set[str]:
    t = _norm(argomento)
    out = {f for f, radici in FAMIGLIE.items() if any((" " + r) in t for r in radici)}
    if dichiarata:
        out.add(dichiarata.strip().lower())
    return out


def _radice(w: str) -> str:
    return w[:-1] if len(w) > 4 and w[-1] in "aeio" else w


def soggetto(argomento: str) -> set[str]:
    return {_radice(w) for w in _norm(argomento).split() if w not in VUOTE and len(w) > 2}


def _load(p: Path) -> list:
    try:
        v = json.loads(p.read_text(encoding="utf-8"))
        return v if isinstance(v, list) else []
    except Exception:
        return []


def recenti() -> list[str]:
    """Argomenti già usciti o in uscita, dal più vecchio al più nuovo (senza ripetizioni)."""
    voci = []
    for e in _load(DATA / "storico.json") + _load(DATA / "pubblicati_a_mano.json") + _load(DATA / "in_uscita.json"):
        a = e.get("argomento") or e.get("titolo") or ""
        quando = e.get("pubblicazione") or e.get("creato") or e.get("caricato") or ""
        if a:
            voci.append((str(quando), a))
    voci.sort(key=lambda x: x[0])
    out: list[str] = []
    for _, a in voci:
        if not out or _norm(out[-1]) != _norm(a):
            out.append(a)
    return out


def in_coda_prima(path: Path) -> list[str]:
    """Copioni pronti che usciranno prima di questo (ordine alfabetico del nome file)."""
    out = []
    for p in sorted((DATA / "copioni_pronti").glob("*.json")):
        if p.name >= path.name:
            break
        d = json.loads(p.read_text(encoding="utf-8"))
        if not d.get("solo_privato"):
            out.append(d.get("argomento", ""))
    return out


def problemi(argomento: str, prima: list[str], dichiarata: str = "") -> list[str]:
    """Blocca solo le idee già fatte. prima = tutti gli argomenti venuti prima (fatti o in coda)."""
    sog = soggetto(argomento)
    for a in prima:
        s2 = soggetto(a)
        if sog and s2 and len(sog & s2) / len(sog | s2) > SOGLIA_SOGGETTO:
            return [f"idea già fatta: \"{a}\" (stesse parole: {', '.join(sorted(sog & s2))})"]
    return []


def avvisi(argomento: str, prima: list[str], dichiarata: str = "") -> list[str]:
    """Non bloccano: servono a far pensare se c'è un'idea più diversa."""
    out = []
    fam = famiglie(argomento, dichiarata)
    for a in prima[-FINESTRA_FAMIGLIA:]:
        comuni = fam & famiglie(a)
        if comuni:
            out.append(f"stesso tema ({', '.join(sorted(comuni))}) del video appena prima \"{a}\": va bene solo se l'idea è davvero forte")
    for f in fam:
        n = sum(f in famiglie(a) for a in prima[-FINESTRA_LUNGA:])
        if n >= MAX_LUNGA:
            out.append(f"tema \"{f}\" già {n} volte negli ultimi {FINESTRA_LUNGA} video")
    return out


PRESENTAZIONI = ["elenco", "quiz", "vero o falso", "classifica", "sorpresa", "confronto", "record"]
SCALE = ["mondo", "continente", "paese"]


def pesca(n: int = 6, seme: int | None = None) -> list[dict]:
    """n spunti a caso: tema (più è lontano l'ultimo uso, più è probabile; mai zero), presentazione, scala."""
    import random
    rnd = random.Random(seme)
    prima = recenti() + [json.loads(p.read_text(encoding="utf-8")).get("argomento", "")
                         for p in sorted((DATA / "copioni_pronti").glob("*.json"))]

    def peso(f: str) -> float:
        for k, a in enumerate(reversed(prima)):
            if f in famiglie(a):
                return min(1.0, (k + 1) / 8)
        return 1.0
    fam = list(FAMIGLIE)
    out = []
    while len(out) < n and fam:
        f = rnd.choices(fam, weights=[peso(x) for x in fam])[0]
        fam.remove(f)
        out.append({"tema": f, "presentazione": rnd.choice(PRESENTAZIONI), "scala": rnd.choice(SCALE)})
    return out


if __name__ == "__main__":  # python -m clipping.varieta "argomento"  |  python -m clipping.varieta  (idee a caso)
    import sys
    arg = " ".join(sys.argv[1:])
    print(sorted(famiglie(arg)), sorted(soggetto(arg)))
    if arg:
        print(problemi(arg, recenti()) or "OK", avvisi(arg, recenti()))
    else:
        for x in pesca():
            print(x)
