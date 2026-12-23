# TN-026 — hinnastolähteet ja laskenta

`kiila.py` laskee TN-026 v1.3:n kiilat ja preemiot ja toistaa v1.2:n §05-taulukon. Tuntiaineisto: `../cn-031/audit_tuntiaineisto.csv`.

| Lähde | Voimassa | URL |
|---|---|---|
| Savon Voima Verkko, verkkopalveluhinnasto | 1.6.2026 | https://savonvoima.fi/hinnastot-ja-sopimusehdot/verkkopalveluhinnasto/ |
| PKS Sähkönsiirto, verkkopalveluhinnasto | 1.8.2026 | https://pkssahkonsiirto.fi/wp-content/uploads/pkss_verkkopalveluhinnasto_01082026.pdf |
| PKS Sähkönsiirto, alueverkon verkkopalveluhinnasto | 1.1.2026 | https://pkssahkonsiirto.fi/wp-content/uploads/pkss_alueverkon_verkkopalveluhinnasto_01012026.pdf |

Haettu 23.12.2026 WebFetchillä (mallin poiminta sivusta, ei alkuperäistä PDF:ää arkistossa). Savon Voiman luvut toistavat
v1.2:n siirtosarakkeen, mikä vahvistaa ne. PKS:n verkkopalveluhinnasto 1.8.2026
on tarkistettu alkuperäisestä PDF:stä 23.12.2026 (Markon toimittama; SHA-256
`e732d860ffc04e5aacb3a3313b8f5aacd45ab3582605606287081358d545751e`): kaikki käytetyt hinnat, talviarkipäivän määritelmä
(1.11.–31.3. ma–la klo 7–22) ja sähkövero täsmäävät. Alueverkon (110 kV) luvut ovat yhden koneellisen poiminnan varassa.

Sähkövero II 0,135 snt/kWh (alv 0 %): PKS:n hinnasto 1.8.2026; sama arvo Elenian, KSOY:n ja VSV:n hinnastoissa 2026.
