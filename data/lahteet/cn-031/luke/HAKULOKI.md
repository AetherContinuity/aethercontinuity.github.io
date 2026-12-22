# Hakuloki — Luke, maa- ja puutarhatalouden energiankulutus

(Finlex- ja eduskuntahaut: ks. ylätason README.md.)

Haettu 22.12.2026 ACI PxWeb -proxyn kautta (`up=luke`, lisätty samana päivänä,
AetherContinuity/aci-pxweb-proxy#1).

| Tiedosto | Taulukko | Kysely | Status |
|---|---|---|---|
| `enekul_0400_2023.json` | `LUKE/maa/enekul/0400_enekul.px` — energiankulutus tuotantosuunnittain | `q_energia.json` | 200 |
| `yrirak_0400_2023.json` | `LUKE/maa/yrirak/0400_yrirak.px` — yritysten lukumäärä tuotantosuunnittain maakunnittain | `q_tilat.json` | 200 |
| `enekul_0400_2v.json` | sama energiataulukko, vuodet 2020 ja 2023, vain sähkö | `q_energia_2v.json` | 200 |
| `yrirak_0400_2v.json` | sama tilamäärätaulukko, vuodet 2020 ja 2023 | `q_tilat_2v.json` | 200 |
| `yrirak_0550_aikasarja.json` | `LUKE/maa/yrirak/0550_yrirak.px` — tilamäärä ja ha/tila 2010–2026 | `q_rakenne.json` | 200 |
| `sato_viljat.json` | `LUKE/maa/sattil/0400_sattil.px` — vehnän, rukiin, ohran ja kauran sato 2018–2026 | `q_sato.json` | 200 |

Vuosi 2023 on tuorein saatavilla (taulukossa vain 2020 ja 2023).
Energiamuuttujat haettu yksikköinä (`INFO=KUL_YKS`), ei GWh-energiasisältönä,
jotta sähkö tulee kilowattitunteina.

Tilamäärät haettu sekä koko maalle (`MK=SSS`) että Pohjois-Savolle (`MK11`).

## Käyttö

Tilakohtainen sähkönkulutus = sähkö (kWh) / tilojen lukumäärä, tuotantosuunnittain.
Tämä on keskiarvo kaikkien kyseisen tuotantosuunnan tilojen yli, pienimmät mukaan
lukien — ei siis tyypillinen investointia harkitseva tila. Hajontaa ei ole haettu.

## Vuosivaihtelu

Energiataulukossa on vain vuodet 2020 ja 2023. Viljanviljelyn sähkönkulutus putosi
niiden välillä 36,5 prosenttia tilamäärän laskiessa 6,9 prosenttia, joten
tilakohtainen luku on 13,8 tai 9,4 MWh sen mukaan kumpi vuosi valitaan.
Viljasatotilasto haettiin tämän erottelemiseksi: 2020 oli noin 104 ja 2023 noin 91
prosenttia yhdeksän vuoden keskiarvosta, mikä selittää erosta vain osan.
Kuivausöljy ja moottoripolttoöljy laskivat samaan suuntaan, joten kyse ei ole
polttoaineen vaihdosta. Sadon kosteutta, joka määrää kuivausenergian tonnia
kohden, ei tässä aineistossa ole.

Lypsykarjataloudessa muutos on vastakkainen ja rakenteellinen: sähkö −8,2 %,
tilamäärä −21,2 %, eli tilakohtainen kulutus nousi.
