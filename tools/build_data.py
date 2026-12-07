"""
Zet de bronbestanden om naar data die in de webpagina (en de exe) wordt ingebakken.

  - vragen.txt           -> QUIZ (waar/niet waar, meerkeuze, open vragen)
  - Pagina 1.txt ... 10  -> VERHAAL (automatisch gestructureerd per pagina)

Overal waar 'Ralph' staat, wordt dat 'Ralf'.
"""

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
VRAGEN = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "vragen.txt"
PAGINAS = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "pagina_bron"
UIT = HERE / "data.json"

# Hard-gewrapte tekst: een regel die korter is dan dit is het einde van een alinea.
WRAP_GRENS = 72
WRAP_VOL = 82


def fix(tekst):
    return re.sub(r"\bRalph\b", "Ralf", tekst)


# ---------------------------------------------------------------
# Vragen
# ---------------------------------------------------------------

def maak_item(v):
    if v["deel"] == 1:
        antw = v["antwoord"]
        uitleg = re.search(r"\((.*)\)", antw)
        return {"type": "tf", "vraag": v["vraag"],
                "waar": antw.upper().startswith("WAAR"),
                "uitleg": uitleg.group(1) if uitleg else ""}
    if v["deel"] == 2:
        opties, goed = [], None
        for o in v["opties"]:
            schoon = o.replace("[GOED]", "").strip()
            if "[GOED]" in o:
                goed = schoon
            opties.append(schoon)
        if not opties:
            return None
        return {"type": "mc", "vraag": v["vraag"], "opties": opties, "goed": goed or opties[0]}
    if not v["antwoord"]:
        return None
    return {"type": "open", "vraag": v["vraag"], "antwoord": v["antwoord"],
            "alternatieven": v["alternatieven"]}


def lees_vragen(pad):
    ruw, deel, huidig = [], None, None
    regels = pad.read_text(encoding="utf-8-sig").splitlines()
    for regel in regels:
        r = regel.strip()
        m = re.match(r"DEEL\s+(\d)\s*:", r)
        if m:
            if huidig:
                ruw.append(huidig)
                huidig = None
            deel = int(m.group(1))
            continue
        m = re.match(r"Vraag\s+\d+\s*:\s*(.+)", r)
        if m and deel:
            if huidig:
                ruw.append(huidig)
            huidig = {"deel": deel, "vraag": m.group(1).strip(), "antwoord": "",
                      "alternatieven": [], "opties": []}
            continue
        if huidig is None:
            continue
        if r.startswith("Antwoord:"):
            huidig["antwoord"] = r[len("Antwoord:"):].strip()
        elif r.lower().startswith("vergelijkbaar accepteren"):
            huidig["alternatieven"] = re.findall(r'"([^"]+)"', r)
        elif r.startswith("- ") and huidig["deel"] == 2:
            huidig["opties"].append(r[2:].strip())
    if huidig:
        ruw.append(huidig)

    items = []
    for v in ruw:
        item = maak_item(v)
        if item:
            items.append(_fix_alles(item))
    return items


def _fix_alles(obj):
    if isinstance(obj, str):
        return fix(obj)
    if isinstance(obj, list):
        return [_fix_alles(x) for x in obj]
    if isinstance(obj, dict):
        return {k: _fix_alles(v) for k, v in obj.items()}
    return obj


# ---------------------------------------------------------------
# Verhaal: pagina's automatisch structureren
# ---------------------------------------------------------------

def alineas(regels):
    """Zet hard-gewrapte regels om naar alinea's."""
    alinea_lijst, huidig, vorige_regel = [], [], None
    for ruw in regels:
        r = ruw.strip()
        if not r:
            if huidig:
                alinea_lijst.append(" ".join(huidig))
                huidig = []
            vorige_regel = None
            continue
        begint_dialoog = r[0] in "‘'“\""
        if vorige_regel is not None:
            vorige_lengte, vorige_eind = vorige_regel
            # een regel die eindigt op een leesteken en niet vol is, sluit een alinea af
            einde_alinea = vorige_lengte < WRAP_GRENS or (
                vorige_lengte < WRAP_VOL and vorige_eind in ".!?…"
            )
        else:
            einde_alinea = False
        if huidig and (begint_dialoog or einde_alinea):
            alinea_lijst.append(" ".join(huidig))
            huidig = []
        huidig.append(r)
        vorige_regel = (len(r), r[-1])
    if huidig:
        alinea_lijst.append(" ".join(huidig))
    return alinea_lijst


def soort(tekst, titelpagina):
    if titelpagina:
        return "titel"
    if tekst[0] in "‘'“\"":
        return "dialoog"
    if len(tekst) <= 25:
        return "kort"
    if tekst.endswith("!") and len(tekst) <= 110:
        return "citaat"  # korte uitroep, zoals een sms of schreeuw
    return "p"


def lees_pagina(pad, nr):
    regels = pad.read_text(encoding="utf-8-sig").splitlines()
    # alles vóór de scheidingslijn (════) en de kop 'Pagina N' weglaten
    start = 0
    for i, r in enumerate(regels):
        if r.strip().startswith("═"):
            start = i + 1
            break
    inhoud = [r for r in regels[start:] if not re.match(r"^\s*Pagina\s+\d+\s*$", r)]

    alin = [fix(a) for a in alineas(inhoud)]
    if not alin:
        return {"nr": nr, "cont_top": False, "cont_bottom": False, "blokken": []}

    # titelpagina's: alleen korte regels (titel en eventueel auteur)
    titelpagina = nr <= 2 and all(len(a) < 45 for a in alin)

    blokken = []
    for i, a in enumerate(alin):
        if titelpagina:
            k = "titel" if i == 0 else "auteur"
        else:
            k = soort(a, False)
        blokken.append({"k": k, "t": a})

    eerste = alin[0][0]
    laatste = alin[-1][-1]
    cont_top = (not titelpagina) and eerste.islower()
    cont_bottom = (not titelpagina) and laatste not in ".!?…’”\""
    return {"nr": nr, "cont_top": cont_top, "cont_bottom": cont_bottom, "blokken": blokken}


def lees_verhaal(map_):
    bestanden = []
    for p in map_.glob("Pagina *.txt"):
        m = re.match(r"Pagina\s+(\d+)\.txt$", p.name)
        if m:
            bestanden.append((int(m.group(1)), p))
    bestanden.sort()
    return [lees_pagina(p, nr) for nr, p in bestanden]


if __name__ == "__main__":
    quiz = lees_vragen(VRAGEN)
    verhaal = lees_verhaal(PAGINAS)
    UIT.write_text(json.dumps({"quiz": quiz, "verhaal": verhaal}, ensure_ascii=False, indent=1),
                   encoding="utf-8")
    from collections import Counter
    print("quiz:", len(quiz), dict(Counter(q["type"] for q in quiz)))
    print("pagina's:", len(verhaal))
