# Hakuloki — Luke, maa- ja puutarhatalouden energiankulutus

Haettu 22.12.2026 ACI PxWeb -proxyn kautta (`up=luke`, lisätty samana päivänä,
AetherContinuity/aci-pxweb-proxy#1).

| Tiedosto | Taulukko | Kysely | Status |
|---|---|---|---|
| `enekul_0400_2023.json` | `LUKE/maa/enekul/0400_enekul.px` — energiankulutus tuotantosuunnittain | `q_energia.json` | 200 |
| `yrirak_0400_2023.json` | `LUKE/maa/yrirak/0400_yrirak.px` — yritysten lukumäärä tuotantosuunnittain maakunnittain | `q_tilat.json` | 200 |

Vuosi 2023 on tuorein saatavilla (taulukossa vain 2020 ja 2023).
Energiamuuttujat haettu yksikköinä (`INFO=KUL_YKS`), ei GWh-energiasisältönä,
jotta sähkö tulee kilowattitunteina.

Tilamäärät haettu sekä koko maalle (`MK=SSS`) että Pohjois-Savolle (`MK11`).

## Käyttö

Tilakohtainen sähkönkulutus = sähkö (kWh) / tilojen lukumäärä, tuotantosuunnittain.
Tämä on keskiarvo kaikkien kyseisen tuotantosuunnan tilojen yli, pienimmät mukaan
lukien — ei siis tyypillinen investointia harkitseva tila. Hajontaa ei ole haettu.
