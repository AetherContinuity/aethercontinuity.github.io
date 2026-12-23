#!/usr/bin/env python3
"""
luke_kalibrointi.py — TN-023:n kuormatasojen kalibrointi Luken tilastoon.

Lukee:
  luke/enekul_0400_2023.json   Maa- ja puutarhatalouden energiankulutus
                               tuotantosuunnittain (LUKE/maa/enekul/0400_enekul.px)
  luke/yrirak_0400_2023.json   Maatalous- ja puutarhayritysten lukumäärä
                               tuotantosuunnittain (LUKE/maa/yrirak/0400_yrirak.px)
  audit_tuntiaineisto.csv      TN-023:n tuntiaineisto (tuulen CF, spot, profiilit)

Tulostaa:
  1. Synteettisten kuormatasojen ja Luken tilastoitujen tasojen suhteen
  2. Omakäyttöasteet molemmissa skenaarioissa, synteettisellä ja Luke-tasolla
  3. Energiatasapainotetun nimellistehon tuotantosuunnittain

Vain standardikirjasto.
"""

import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Luken tuotantosuunta -> TN-023:n synteettinen profiili
VASTAAVUUS = {
    "LYPS": "karja",      # Lypsykarjatalous
    "VILJ": "vilja",      # Viljanviljely
    "AVOM": "vihannes",   # Avomaan tuotanto
}


def lue_jsonstat(polku, dim_koodi, kiinnita=None):
    """Palauttaa {luokkakoodi: arvo} yksiulotteiselta viipaleelta.

    kiinnita: {ulottuvuus: luokkakoodi} niille ulottuvuuksille, joissa on
    useampi kuin yksi arvo. Yksiarvoiset kiinnittyvät itsestään.
    """
    kiinnita = kiinnita or {}
    d = json.loads(Path(polku).read_text(encoding="utf-8"))
    jarj = d["id"]
    koko = dict(zip(jarj, d["size"]))
    kat = {k: d["dimension"][k]["category"] for k in jarj}

    def idx(dimensio, koodi):
        return kat[dimensio]["index"][koodi]

    # Askelpituus kullekin ulottuvuudelle (rivimajoitus)
    askel = {}
    kerroin = 1
    for k in reversed(jarj):
        askel[k] = kerroin
        kerroin *= koko[k]

    kiinteat = {}
    for k in jarj:
        if k == dim_koodi:
            continue
        if k in kiinnita:
            kiinteat[k] = idx(k, kiinnita[k])
        else:
            kiinteat[k] = 0 if koko[k] == 1 else None

    tulos = {}
    for koodi, i in kat[dim_koodi]["index"].items():
        paikka = i * askel[dim_koodi]
        for k, j in kiinteat.items():
            if j is None:
                raise SystemExit(f"Ulottuvuus {k} on monikokoinen eikä kiinnitetty")
            paikka += j * askel[k]
        tulos[koodi] = d["value"][paikka]
    return tulos, {k: kat[dim_koodi]["label"][k] for k in kat[dim_koodi]["index"]}


def lue_tunnit():
    cf, spot, prof = [], [], {}
    with open(HERE / "audit_tuntiaineisto.csv", newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        sarakkeet = [c for c in r.fieldnames if c.startswith("kulutus_")]
        for c in sarakkeet:
            prof[c.replace("kulutus_", "").replace("_kW", "")] = []
        for row in r:
            cf.append(float(row["tuuli_CF"]))
            spot.append(float(row["spot_EUR_MWh"]))
            for c in sarakkeet:
                prof[c.replace("kulutus_", "").replace("_kW", "")].append(float(row[c]))
    return cf, spot, prof


def omakaytto(kuorma, tuotanto):
    u = sum(min(l, g) for l, g in zip(kuorma, tuotanto))
    return u / sum(tuotanto)


def main():
    cf, spot, prof = lue_tunnit()
    cf_summa = sum(cf)          # kWh vuodessa yhtä nimellistehon kilowattia kohden
    n = len(cf)

    sahko, _ = lue_jsonstat(HERE / "luke/enekul_0400_2023.json", "TUOTS",
                            {"ENERLAH": "SAH_KWH"})
    tilat, nimet = lue_jsonstat(HERE / "luke/yrirak_0400_2023.json", "TUOTS",
                                {"MK": "SSS"})

    print(f"Tuntiaineisto: {n} tuntia · CF ka {cf_summa/n:.4f} · "
          f"CF-summa {cf_summa:,.0f} kWh/kW")
    print()

    print("1. SYNTEETTINEN TASO vs. LUKE 2023 (MWh/v, keskiarvo tilaa kohden)")
    luke_taso = {}
    for koodi, p in VASTAAVUUS.items():
        per_tila = sahko[koodi] / tilat[koodi]
        luke_taso[p] = per_tila
        syn = sum(prof[p]) / 1000
        print(f"   {p:<10} synteettinen {syn:7.1f}   Luke {per_tila/1000:7.1f}"
              f"   suhde {syn/(per_tila/1000):5.2f}x")
    print()

    def skaalaa(p):
        s = luke_taso[p] / sum(prof[p])
        return [x * s for x in prof[p]]

    print("2. OMAKÄYTTÖASTE")
    for otsikko, gen_f in [
        ("A) energiatasapainotettu  G = CF · (kulutus / CF-summa)",
         lambda l: [c * (sum(l) / cf_summa) for c in cf]),
        ("B) kiinteä 100 kW         G = CF · 100",
         lambda l: [c * 100.0 for c in cf]),
    ]:
        print(f"   {otsikko}")
        for lbl, muunna in [("synteettinen", lambda p: prof[p]),
                            ("Luke-taso   ", skaalaa)]:
            o = {p: omakaytto(muunna(p), gen_f(muunna(p))) for p in VASTAAVUUS.values()}
            print(f"      {lbl}  karja {o['karja']:.3f}  vihannes {o['vihannes']:.3f}"
                  f"  vilja {o['vilja']:.3f}   kerroin {o['karja']/o['vilja']:.2f}")
    print()

    print("3. ENERGIATASAPAINOTETTU NIMELLISTEHO TUOTANTOSUUNNITTAIN")
    print(f"   {'Tuotantosuunta':<24}{'tiloja':>8}{'MWh/v yht':>11}"
          f"{'per tila MWh':>14}{'kW':>8}")
    rivit = []
    for koodi, tot in sahko.items():
        kpl = tilat.get(koodi)
        if not kpl or tot is None:
            continue
        per = tot / kpl
        rivit.append((nimet[koodi], kpl, tot / 1e6, per / 1000, per / cf_summa))
    for r in sorted(rivit, key=lambda x: -x[4]):
        print(f"   {r[0][:23]:<24}{r[1]:>8,.0f}{r[2]:>11,.1f}{r[3]:>14,.1f}{r[4]:>8,.1f}")
    print()

    KIILA = 49.7   # EUR/MWh, Savon Voima 1.6.2026, sähkövero II 1,35, alv 0 % (TN-023 §01)
    print(f"4. LUKE-TASOLLE SKAALATUT PROFIILIT JA PREEMIOT (kiila {KIILA} EUR/MWh)")
    print(f"   {'Tila':<12}{'min kW':>8}{'ka kW':>8}{'max kW':>8}{'MWh/a':>8}"
          f"{'omak.':>8}{'preemio':>9}")
    for p_ in ("karja", "vihannes", "vilja"):
        l = skaalaa(p_)
        o = omakaytto(l, [c * 100.0 for c in cf])
        print(f"   {p_:<12}{min(l):>8.1f}{sum(l)/len(l):>8.1f}{max(l):>8.1f}"
              f"{sum(l)/1000:>8.1f}{o:>8.3f}{o*KIILA:>9.2f}")
    print()
    print("   Vertailuksi energiatasapainotettu skenaario (mittakaavariippumaton):")
    for p_ in ("karja", "vihannes", "vilja"):
        l = skaalaa(p_)
        o = omakaytto(l, [c * (sum(l) / cf_summa) for c in cf])
        print(f"   {p_:<12}{'':>32}{sum(l)/1000:>8.1f}{o:>8.3f}{o*KIILA:>9.2f}")


if __name__ == "__main__":
    main()
