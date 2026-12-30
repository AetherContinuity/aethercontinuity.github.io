"""CN-031 v1.4: Lestijärven voimalakohtaisen maanvuokran suuruusluokka.

Vuokra ja voimalakoot: Yle 22.11.2022 (https://yle.fi/a/74-20005024).
Tuulen myyntihinta ja käyttöaste: audit_tuntiaineisto.csv (koko maan tuuli).
Vaikutusaluekorvaus (54 €/ha) ei ole mukana. Vain standardikirjasto.
"""
import csv
from pathlib import Path

VUOKRA_ALKU, VUOKRA_UUSI = 8000, 8000 + 500   # €/voimala/v
MW_ALKU, MW_UUSI = 3.0, 6.3
OSUUS = 0.06                                  # arvioijan mainitsema uusi taso

with open(Path(__file__).parent / "audit_tuntiaineisto.csv", encoding="utf-8") as f:
    rivit = list(csv.DictReader(f))
cf = [float(r["tuuli_CF"]) for r in rivit]
spot = [float(r["spot_EUR_MWh"]) for r in rivit]
cf_ka = sum(cf) / len(cf)
hinta = sum(c * p for c, p in zip(cf, spot)) / sum(cf)

a, u = VUOKRA_ALKU / MW_ALKU, VUOKRA_UUSI / MW_UUSI
print(f"€/MW: {a:.0f} -> {u:.0f} ({100 * (u / a - 1):.0f} %)")
print(f"tuulen myyntihinta {hinta:.2f} €/MWh, käyttöaste {100 * cf_ka:.1f} %")
for k in (cf_ka, 0.30, 0.35, 0.40):
    myynti = MW_UUSI * k * 8760 * hinta
    print(f"käyttöaste {100 * k:.1f} %: myynti {myynti:,.0f} €/v, "
          f"vuokra {100 * VUOKRA_UUSI / myynti:.2f} %, 6 % = {OSUUS * myynti:,.0f} €")
