#!/usr/bin/env python3
"""kiila.py — TN-026 v1.3:n kiilat ja preemiot kahden jakeluverkkoyhtiön hinnastoilla.

Toistaa ensin v1.2:n siirtosarakkeen (Savon Voima Verkko), sitten laskee PKS Sähkönsiirron.
Siirtomaksu painotetaan karjatilan kulutusprofiililla tuntitasolla. Kaikki €/MWh, alv 0 %.
Vain standardikirjasto. Käyttö: python3 kiila.py
"""
import csv
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALV = 1.255
VERO2 = 1.35          # sähkövero II 0,05 + huoltovarmuusmaksu 0,085 snt/kWh, 1.4.2026 alkaen
VERO2_V12 = 0.76      # v1.0–v1.2:n arvo
OSTO, MYYNTI = 3.9, 3.0

rows = [(datetime.fromisoformat(r["t"]), *(float(r[k]) for k in
         ("kulutus_karja_kW", "kulutus_vihannes_kW", "kulutus_vilja_kW", "tuotanto_100kW_kW")))
        for r in csv.DictReader(open(HERE.parent / "cn-031/audit_tuntiaineisto.csv", encoding="utf-8"))]
S = dict(Karjatila=0.290, Vihannestila=0.115, Viljatila=0.039)  # TN-023 v1.3 §05


def talvi(t): return t.month in (11, 12, 1, 2, 3)
def ma_la(t): return talvi(t) and t.weekday() < 6 and 7 <= t.hour < 22
def dhl(t): return t.month in (12, 1, 2) and t.weekday() < 5 and 7 <= t.hour < 21


def paino(f):
    """Karjatilan kulutuksella painotettu siirtomaksu, €/MWh (f palauttaa snt/kWh)."""
    return 10 * sum(r[1] * f(r[0]) for r in rows) / sum(r[1] for r in rows)


SVV = {  # Savon Voima Verkko 1.6.2026
    "Yleissähkö (pienjännite)": 52.0 / ALV,
    "Pj-tehosähkö 1": paino(lambda t: 3.05 if talvi(t) else 2.03),
    "Kj-tehosähkö 1 (20 kV)": paino(lambda t: 2.85 if talvi(t) else 1.80),
    "Kj-tehosähkö 3 (suuri)": paino(lambda t: 1.35 if ma_la(t) else 0.72),
    "Sj-tehosähkö 110 kV": paino(lambda t: 1.198 if dhl(t) else 0.60),
}
PKS = {  # PKS Sähkönsiirto 1.8.2026; 110 kV: alueverkkohinnasto 1.1.2026, vain ottomaksut (3,27 + 1,07)
    "Yleissiirto yksiaika (pienjännite)": 54.63 / ALV,
    "Voimasiirto (vuodenaika)": paino(lambda t: 2.828 if ma_la(t) else 1.408),
    "Keskijännitesiirto": paino(lambda t: 2.600 if ma_la(t) else 1.272),
    "Keskijännitesiirto 2 (suuri)": paino(lambda t: 1.492 if ma_la(t) else 1.046),
    "Alueverkkosiirto 110 kV": 3.27 + 1.07,
}


def kiila(siirto, vero=VERO2): return siirto + vero + OSTO + MYYNTI


if __name__ == "__main__":
    print("v1.2:n toisto (vero 0,76):")
    for n, x in SVV.items(): print(f"  {n:<36}{x:6.1f}{kiila(x, VERO2_V12):7.1f}{0.29 * kiila(x, VERO2_V12):6.1f}")
    for nimi, h in (("Savon Voima Verkko 1.6.2026", SVV), ("PKS Sähkönsiirto 1.8.2026", PKS)):
        print(f"{nimi} (vero 1,35):")
        for n, x in h.items(): print(f"  {n:<36}{x:6.1f}{kiila(x):7.1f}{0.29 * kiila(x):6.1f}")
        k = [kiila(x) for x in h.values()]
        print(f"  suhde pienjännite / 110 kV: {k[0] / k[-1]:.2f}; järjestys laskeva: {k == sorted(k, reverse=True)}")
    b = PKS["Yleissiirto yksiaika (pienjännite)"]
    print("§02 PKS-skenaario:")
    for n, x in (("nykyinen", b), ("+42 %", b * 1.42), ("+83 %", b * 1.83), ("+83 % vain kiinteisiin", b)):
        print(f"  {n:<24}{x:6.1f}{kiila(x):7.1f}  " + "  ".join(f"{s * kiila(x):.1f}" for s in S.values()))
    print(f"  kasvu täydessä skenaariossa: {kiila(b * 1.83) / kiila(b) - 1:.1%}")
