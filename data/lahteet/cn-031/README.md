# CN-031 ja TN-023 — arkistoidut lähteet

Kuormatasojen kalibrointi Luken tilastoon, haettu 22.12.2026. Tämä aineisto on
TN-023 v1.3:n ja CN-031 v1.2:n korjauksen perusta: versioon v1.2 asti kuormien
taso oli arvio, jota ei ollut verrattu tilastoon, ja arviot osoittautuivat
3,0–6,2-kertaisiksi tilastoituun nähden.

| Tiedosto | Sisältö |
|---|---|
| `luke/enekul_0400_2023.json` | Maa- ja puutarhatalouden energiankulutus tuotantosuunnittain, 2023 (`LUKE/maa/enekul/0400_enekul.px`) |
| `luke/yrirak_0400_2023.json` | Maatalous- ja puutarhayritysten lukumäärä tuotantosuunnittain, koko maa ja Pohjois-Savo, 2023 (`LUKE/maa/yrirak/0400_yrirak.px`) |
| `luke/q_energia.json`, `luke/q_tilat.json` | PxWeb-kyselyt sellaisenaan |
| `luke/HAKULOKI.md` | Haun tiedot: taulukot, parametrit, statukset |
| `audit_tuntiaineisto.csv` | TN-023:n tuntiaineisto: tuulen CF, spot, kolme kuormaprofiilia, 8 735 tuntia |
| `luke_kalibrointi.py` | Laskenta, joka tuottaa TN-023 §03:n ja §05:n korjatut luvut |
| `lestijarvi_vuokra.py` | CN-031 v1.4: Lestijärven voimalakohtaisen vuokran suuruusluokka tuntiaineistolla (lisätty 30.12.2026) |
| `finlex/sml933.xml` | Laki sähkömarkkinalain muuttamisesta 933/2025, Akoma Ntoso -muodossa Finlexin avoimesta datasta |
| `finlex/eduskunta_he45_2025_aikajana.json` | HE 45/2025 vp:n käsittelyaikajana eduskunnassa (35 vaihetta, vastaus 8.10.2025) |

Haut tehtiin ACI:n PxWeb-proxyn kautta. `luke`-upstream lisättiin proxyyn
samana päivänä ([aci-pxweb-proxy#1](https://github.com/AetherContinuity/aci-pxweb-proxy/pull/1)),
koska Luken tilastokanta `statdb.luke.fi` ei ollut aiemmin tavoitettavissa.

Tarkisteet: `ARKISTO.json` (SHA-256 per tiedosto).

## Toistaminen

```
cd data/lahteet/cn-031
python3 luke_kalibrointi.py
```

Vain standardikirjasto. Tulostaa neljä osaa: synteettisten ja tilastoitujen
tasojen suhteen, omakäyttöasteet molemmissa tuotannon mitoitusskenaarioissa,
energiatasapainotetun nimellistehon tuotantosuunnittain, ja Luke-tasolle
skaalatut profiilit preemioineen.

## Mitä aineisto ei kerro

Tilastoluku on keskiarvo kaikkien tuotantosuunnan tilojen yli, pienimmät mukaan
lukien. Voimalaa harkitseva tila on keskimääräistä suurempi. Hajontaa ei ole
haettu, eikä sitä tässä taulukossa ole; se on kirjattu TN-023 §10:n
revisioehdoksi.

Vuosi 2023 on tuorein saatavilla — taulukko sisältää vain vuodet 2020 ja 2023.

## Oikeudellinen lähde

Säädösteksti haettiin Finlexin avoimesta datasta ACI:n policy-proxyn kautta
(`?fx=akn/fi/act/statute/2025/933/fin@`) ja eduskuntakäsittely
`?asia=HE 45/2025`. Palautettu eduskuntatunnus tarkistettiin täsmäävän
pyydettyyn, koska Eduskunnan `search` rankkaa eikä suodata.

Kaksi havaintoa tekstistä, jotka eivät käy ilmi toissijaisista lähteistä:

1. Sanaa *rengasyhteys* ei esiinny säädöksessä kertaakaan. Erillisen linjan
   rajoite ei ole kielto vaan 4 §:n 2 kohdan positiivinen luettelo siitä, kenelle
   jakelu on luvanvapaata.
2. 4 b § sallii nimenomaisesti, että kaksi tai useampi erillinen
   voimalaitoskokonaisuus liittyy yhteisellä liittymällä tuottajien omassa
   määräysvallassa olevan liittymisverkon kautta. Tuotannon niputtaminen on siis
   sallittu, kulutuksen ei ole luettelossa.

Huomattava rajaus: Finlexin `fin@` palauttaa **alkuperäisen** säädöksen, ei
konsolidoitua versiota — sähkömarkkinalain 588/2013 haku palautti vuoden 2013
tekstin, jossa erillistä linjaa ei vielä ole. Tässä käytetty 933/2025 on
muuttava säädös, joten pykälien ajantasaisuus muiden myöhempien muutosten osalta
on tarkistamatta.
