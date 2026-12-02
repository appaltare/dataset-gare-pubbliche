"""Aggiorna il dataset giornaliero delle gare pubbliche aperte in Italia.

Legge https://gare.appaltare.com/api/numeri (Bollettino gare di Appaltare) e aggiunge una riga per giorno ai CSV in serie/,
salva la fotografia completa in giornaliero/AAAA-MM-GG.json e aggiorna la tabella «Oggi» nel README.
Solo libreria standard di Python: gira così com'è nell'azione di GitHub.
"""
from __future__ import annotations

import csv
import json
import os
import re
import urllib.request
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

FONTE = os.environ.get("FONTE_NUMERI", "https://gare.appaltare.com/api/numeri")
QUI = os.path.dirname(os.path.abspath(__file__))


def scarica() -> dict:
    req = urllib.request.Request(FONTE, headers={"User-Agent": "dataset-gare-pubbliche (github.com/appaltare)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def aggiungi(nome: str, intestazioni: list[str], righe: list[list], giorno: str) -> None:
    """Aggiunge le righe del giorno al CSV; se il giorno c'è già, lo sostituisce (rilanci dello stesso giorno)."""
    percorso = os.path.join(QUI, "serie", nome)
    esistenti: list[list[str]] = []
    if os.path.exists(percorso):
        with open(percorso, encoding="utf-8", newline="") as f:
            esistenti = [r for r in list(csv.reader(f))[1:] if r and r[0] != giorno]
    with open(percorso, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(intestazioni)
        w.writerows(esistenti)
        w.writerows(righe)


def migliaia(n: float) -> str:
    return f"{round(n):,}".replace(",", ".")


def main() -> None:
    n = scarica()
    giorno = datetime.now(timezone.utc).astimezone(ZoneInfo("Europe/Rome")).strftime("%Y-%m-%d")
    os.makedirs(os.path.join(QUI, "serie"), exist_ok=True)
    os.makedirs(os.path.join(QUI, "giornaliero"), exist_ok=True)

    json.dump(n, open(os.path.join(QUI, "giornaliero", f"{giorno}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    aggiungi("totali.csv", ["giorno", "gare_aperte", "nuove_ultime_24_ore", "scadono_entro_7_giorni", "gare_con_importo", "valore_dichiarato_euro"],
             [[giorno, n["gare_aperte"], n["nuove_ultime_24_ore"], n["scadono_entro_7_giorni"], n["gare_con_importo"], n["valore_dichiarato_euro"]]], giorno)
    aggiungi("regioni.csv", ["giorno", "regione", "gare_aperte", "valore_dichiarato_euro"],
             [[giorno, r["regione"], r["n"], round(r["valore"])] for r in n["per_regione"]], giorno)
    aggiungi("settori.csv", ["giorno", "settore", "gare_aperte", "valore_dichiarato_euro"],
             [[giorno, s["nome"], s["n"], round(s["valore"])] for s in n["per_settore"]], giorno)
    aggiungi("categorie_soa.csv", ["giorno", "categoria_soa", "gare_aperte"],
             [[giorno, s["soa"], s["n"]] for s in n["categorie_soa"]], giorno)

    # tabella «Oggi» nel README, tra i due segnaposto
    oggi = "\n".join([
        f"| Gare pubbliche aperte | **{migliaia(n['gare_aperte'])}** |",
        f"| Nuove nelle ultime 24 ore | {migliaia(n['nuove_ultime_24_ore'])} |",
        f"| Scadono entro 7 giorni | {migliaia(n['scadono_entro_7_giorni'])} |",
        f"| Valore dichiarato (gare con importo) | {n['valore_leggibile']} |",
        f"| Regione con più gare | {n['per_regione'][0]['regione']} ({migliaia(n['per_regione'][0]['n'])}) |",
    ])
    readme = os.path.join(QUI, "README.md")
    testo = open(readme, encoding="utf-8").read()
    testo = re.sub(r"<!-- OGGI -->.*?<!-- /OGGI -->",
                   f"<!-- OGGI -->\nAggiornato il {giorno}.\n\n| | |\n|---|---|\n{oggi}\n<!-- /OGGI -->", testo, flags=re.S)
    open(readme, "w", encoding="utf-8").write(testo)
    print(f"{giorno}: {n['gare_aperte']} gare aperte")


if __name__ == "__main__":
    main()
