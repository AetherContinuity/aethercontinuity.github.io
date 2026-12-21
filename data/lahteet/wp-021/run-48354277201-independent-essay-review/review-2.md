## Julkaisusuositus

**Palautettava olennaisin korjauksin (*major revision*); ei julkaistavaksi v0.5:nä sellaisenaan.**

Graafien HTML-koodista laskien en löydä merkittäviä sisäisiä lasku- tai koordinaattivirheitä. Myös tekstin toistuva varovaisuus syistä, ennusteista ja tekoälyn vaikutuksista on vahvuus. Keskeinen ongelma on muualla: **jo otsikko, ingressi ja historialliset vertaukset antavat näytölle vahvemman merkityksen kuin se kantaa.** Aineisto osoittaa, että talousmittarit voivat kehittyä eri tahtiin. Se ei osoita kasvun ja työllisyyden yhteyden muuttuneen, tekoälyn aiheuttaneen muutoksia tai Suomen olevan Weimarin kaltaisessa palautekytkennässä.

**Varmennusraja:** En ole nähnyt alkuperäisaineistoa enkä voi todentaa lähdelinkkien sisältöä. Merkitsen luvut tunnisteella **[UV]**, kun ne on varmennettava alkuperäisestä tilastosta. HTML-koordinaateista tehty laskutoimitus todentaa vain kuvion ja tekstin yhtäpitävyyden, ei tilaston oikeellisuutta. Tämä koskee myös kaikkia kuvioiden datapisteitä, joita en erikseen toista.

## 1. Graafien sisäinen johdonmukaisuus

| Kohde | Tarkastuksen tulos |
|---|---|
| **Työttömyys 2005–2025** | Y-akseli on johdonmukainen: 11 kuvayksikköä prosenttiyksikköä kohti. Tekstin luvut Suomi **8,4 → 9,7 %** ja Sachsen **18,7 → 4,8 %** vastaavat käyriä **[UV]**. Kuviosta rekonstruoituna Pohjois- ja Itä-Suomi on **11,4 → 9,0 %** ja Thüringen **17,2 → 3,7 %** **[UV]**. X-akseli on oikein aikaperusteinen, vaikka havaintovuosia on vain seitsemän. |
| **Tuloindeksit** | Y-akseli vastaa indeksipisteitä johdonmukaisesti. Vuoden 2024 arvoiksi saadaan BKT **119,6**, nettokansantuote **116,0**, nettokansantulo **110,2** ja mediaanitulo **132,8** **[UV]**. Vuosina 2021–2024 mediaani muuttuu indeksissä **136,2 → 132,8** **[UV]**, mikä on suhteellisena muutoksena **−2,50 %**, ei vain 3,4 indeksipisteen laskuna ilmaistuna. Tekstin väite sekä mediaanin että nettokansantulon heikentymisestä pitää siis kuvion perusteella paikkansa. |
| **Tulokymmenysten muutokset** | Palkkien pituudet 78, 25 ja 41 ovat keskenään verrannollisia lukuihin **−7,8 %, −2,5 % ja −4,1 %** **[UV]**. Kaikkien kotitalouksien **−2,5 %** täsmää tuloindeksikuvion kanssa. Graafinen esitystapa on kuitenkin ongelmallinen: kaikki negatiiviset muutokset piirretään vasemmalta oikealle kasvavina palkkeina. |
| **Toimialat 2019–2025** | Nollakohta on johdonmukaisesti 35 %:ssa ja negatiivisten palkkien oikea reuna päättyy siihen. Pituudet vastaavat ilmoitettuja prosentteja. Kaikki luvut vaativat varmennusta: rahoitus **+9,5 / +8,9 / +4,7**, ohjelmistot **+30,3 / +20,5 / +20,1**, teollisuus **−8,8 / −0,1 / +0,1**, rakentaminen **−16,0 / −11,9 / −15,2**, julkinen hallinto **+6,0 / +6,0 / +7,1** ja energia **+29,6 / +17,2 / +16,3 %**, järjestyksessä arvonlisäys, työlliset ja työtunnit **[UV]**. Tekstin kuvaus rahoituksesta, ohjelmistoista ja rakentamisesta vastaa kuviota. |
| **Suomi–Saksa-taulukko** | Taulukon kuusi lukua – Suomi **+2,5 / +3,0 / +0,4 %** ja Saksa **+1,2 / +1,3 / −1,3 %** – ovat **[UV]**. Niistä johdetut vertailut ovat sisäisesti mahdollisia, mutta ne eivät tue yksiselitteistä Suomen poikkeuksellisuutta. |

### Korjattavaa kuvioissa

- **Valittujen vuosien yhdistäminen jatkuviksi viivoiksi liioittelee tiedon tiheyttä.** Kuviot näyttävätkään vuosittaissarjoilta, vaikka ne sisältävät vain valittuja pisteitä. Paras ratkaisu on näyttää kaikki vuodet. Muuten tarvitaan selvästi näkyvät havaintopisteet ja katkoviivat tai muu selkeä merkintä puuttuvista välivuosista.
- **Tulokymmenyskuvio on piirrettävä uudelleen.** Negatiiviset palkit tulisi suunnata nollaviivasta vasemmalle tai käyttää pistekuviota. Nykyisin pisin oikealle työntyvä palkki voi näyttää suurimmalta kasvulta, vaikka kyse on suurimmasta laskusta.
- **Mobiililuettavuus on heikko.** SVG-kuvien 12 yksikön tekstit pienenevät koko kuvion mukana; kapealla puhelinnäytöllä akselitekstit jäävät vain muutaman pikselin kokoiseksi. Tarvitaan responsiivinen ratkaisu, suurempi teksti tai vaakavieritettävä kuvio.
- **Värit ovat ainoa käyrien erottelukeino.** Lisää suorat sarjanimitykset viivoihin, erilaiset viivatyypit tai havaintopisteiden muodot. Aria-selitteet eivät välitä tietoja ruudunlukijalle; jokaisen kuvion tarkat luvut tulisi olla saatavilla myös taulukkona.
- Toimialakuviossa on sama skaala kaikissa riveissä, mikä on hyvä, mutta näkyvä akseli tai muutama asteikkoviiva helpottaisi tulkintaa. Lähes näkymättömät ±0,1 prosentin palkit tarvitsevat erityisesti numerotunnisteet.
- Otsikko **”Sama kasvu, eri kokemus”** ei vastaa tarkasti esitettyä jaksoa: vuosina 2021–2024 myös useat kokonaistalouden reaalimittarit ja tulot heikkenevät. Parempi olisi esimerkiksi **”Reaalitulot heikkenivät eri tahtiin”**.

## 2. Tulkintojen rajat ja vastanäyttö

### Artikkelin oma aineisto osin kyseenalaistaa sen retorisen asetelman

Jos artikkelin luvut pitävät paikkansa, niistä löytyy ainakin viisi tärkeää vastanäyttöä:

1. **Pitkällä aikavälillä mediaanitulo ei ole jäänyt nettokansantulosta jälkeen, vaan kasvanut selvästi nopeammin.** Vuoteen 2024 mennessä indeksit ovat noin 132,8 ja 110,2 **[UV]**. Tämä ei osoita, että kaikki kotitaloudet olisivat hyötyneet, mutta se on vahva vastapaino väljälle käsitykselle kasvun systemaattisesti ohittaneen kotitaloudet.

2. **Vuosien 2021–2024 kehitys ei esitä selkeää irtautumista kasvusta.** Nettokansantulo laskee indeksin perusteella noin **5,8 %** ja mediaanitulo **2,5 %**; myös BKT ja nettokansantuote heikkenevät hieman **[UV]**. Kyse näyttää enemmän yhteisestä heikentymisestä ja eri suuruisista muutoksista kuin tilanteesta, jossa talous kasvaa mutta kotitalouksien tulot eivät.

3. **Suomen kokonaisluvut eivät kuvaa työtöntä kasvua.** Reaalinen arvonlisäys kasvaa **2,5 %**, mutta työllisten määrä **3,0 %** **[UV]**. Työlliset kasvavat siis arvonlisäystä nopeammin. Työtuntien **+0,4 %** ja työllisten **+3,0 %** yhdistelmä **[UV]** tarkoittaa laskennallisesti noin **2,5 %:n laskua keskimääräisissä tunneissa työllistä kohti**. Tämä voi liittyä muun muassa työaikojen, alarakenteen tai työvoiman koostumuksen muutoksiin, ei välttämättä tekoälyyn.

4. **Saksa näyttää taulukossa samankaltaiselta tuntikehitykseltä.** Luvuista johdetun arvonlisäyksen kasvu työtuntia kohti on Suomessa noin **2,1 %** ja Saksassa noin **2,5 %**, ja keskimääräiset tunnit työllistä kohti laskevat molemmissa noin **2,5–2,6 %** **[UV]**. Taulukko ei siten osoita Suomelle omaa, selvästi Saksasta poikkeavaa murrosta.

5. **Aluevertailu ei tue yksinkertaista Itä-Suomen ja itäisen Saksan rinnastusta.** FI1D:n työttömyys on kuvion päätepisteissä laskenut **11,4 → 9,0 %**, ja vuonna 2025 se on kuviossa Suomen koko maan **9,7 %** alapuolella **[UV]**. Lisäksi FI1D ei ole pelkkä Itä-Suomi, eivätkä Sachsen ja Thüringen ole koko itäinen Saksa. Kuvateksti myöntää jälkimmäisen rajoituksen, mutta johdonmukaisuus edellyttää sen huomioimista myös johdannossa ja johtopäätöksissä.

### Mitä eri mittareista voidaan päätellä?

- Asukaskohtainen nettokansantulo ja kulutusyksikköä kohti laskettu mediaanitulo ovat hyödyllisiä rinnakkain, mutta niiden indeksien erot eivät vielä jaa kehitystä palkkoihin, voittoihin, veroihin ja tulonsiirtoihin. Kotitalouksien koostumus ja väestörakennekin voivat vaikuttaa.
- Pienituloisimman kymmenyksen **−7,8 %** on tärkeä havainto **[UV]**, mutta suurituloisimman kymmenyksen **−4,1 %** **[UV]** osoittaa, ettei kyse ole yksinkertaisesti tulojen siirtymisestä ylöspäin. Mediaanimuutokset eivät yksin kerro eriarvoisuuden, köyhyyden tai elinkustannusten kokonaiskehitystä.
- Mediaanit eivät kerro absoluuttisia tulotasoja. Jakso alkaa koronavuodesta 2021, joten vertailun herkkyyttä tukiveroihin, tulojen poikkeukselliseen volatiliteettiin ja tulokymmenysten vaihtuvaan kokoonpanoon olisi tarkasteltava.
- Toimialojen valintaperuste puuttuu. Rahoituksen poimiminen tekoälykeskusteluun on hyvä esimerkki, mutta ei edustava testi. Mukana olisi syytä olla joko peruste valinnalle tai laajempi toimialajoukko.
- **Weimarin vertaukselle ei esitetä empiirisiä vertailukohtia.** Finanssipolitiikan suunnan, hintakehityksen, rahajärjestelmän, sosiaaliturvan ja instituutioiden erot olisi käsiteltävä, jos analogia säilytetään. Muuten se on lähinnä retorinen pelotte, vaikka artikkeli erikseen kieltääkin ennustavansa saman kehityksen.
- Julkisen talouden osalta ei esitetä veropohjaa, työllisyysherkkyyttä tai vaihtoehtoisia skenaarioita. Viittaus SM-023:aan ei yksin riitä osoittamaan ”kasvun varaan rakennettua sopeutusta”.

## 3. Tekoälyn vaikutusviive

Teksti tekee oikein, kun se sanoo rahoituslukujen **eivät osoittavan** tekoälyn vähentäneen henkilöstöä. Rahoituksessa työllisten määrä ja tunnit itse asiassa kasvavat. Sitä vastoin väite rekrytointien mahdollisesta näkymisestä ennen irtisanomisia on perusteltu hypoteesi, mutta artikkelissa ei ole rekrytointiaineistoa.

Aikajänne on liian lyhyt ja epäpuhdas AI-attribuutioon:

- ChatGPT:n marraskuun 2022 julkaisu **[UV]** ei ole tekoälyn käyttöönoton alkamisajankohta. Rahoitusalalla automaatiota ja koneoppimista käytettiin jo aiemmin.
- Vuodet 2019–2025 sisältävät sekä ennen julkaisua että sen jälkeisen ajan. Julkaisun jälkeen täysiä vuosia on vain noin kolme, eikä käyttöönotto, työprosessien uudistaminen ja työvoiman sopeutuminen tapahdu samanaikaisesti.
- Vaikutus voi näkyä ensin avoimissa työpaikoissa, urapolkujen aloitustasoissa, ali­hankinnassa, tehtäväsisällöissä, työajoissa tai palkoissa. Henkilöstömäärä voi muuttua myöhemmin – tai kasvaa, jos tuottavuuden paraneminen lisää kysyntää ja uusia tehtäviä.
- Samanaikaiset selittäjät ovat vähintään koronajälkeinen normalisoituminen, korot ja kysyntä, sääntely, ulkoistukset, vanhempi automaatio sekä toimialojen suhdanteet.

AI-väitteen tutkiminen vaatisi vuositason kehityksen ennen vuotta 2022, yritys- tai alakohtaisen käyttöönotto-/altistusmitan sekä vertailun altistuneiden ja vähemmän altistuneiden yksiköiden välillä. Ilman tällaista teksti on pidettävä nimenomaan **tutkimusagendana**, ei empiirisenä AI-havaintona.

## 4. Lähteet ja toistettavuus

Ennen julkaisua on varmennettava paitsi luvut myös:

- Eurostat- ja Tilastokeskus-kyselyiden täsmälliset sarjatunnukset, suodattimet ja yksiköt **[UV]**
- FI1D:n sekä Saksan alueiden NUTS-versio ja aluerajojen yhdenmukaisuus koko jaksolla **[UV]**
- toimialakoodit, erityisesti ”ohjelmistot ja tietopalvelut”, ”julkinen hallinto” ja ”rahoitus ja vakuutus” **[UV]**
- työttömyyslukujen vuosikeskiarvo- ja ikämäärittelyt **[UV]**
- hintapohjat, reaaliarvot ja ketjutettujen volyymien muutoslaskenta **[UV]**
- tulojen kulutusyksikköasteikko, painotus ja tulokymmenysten muodostaminen **[UV]**
- vuosien 2024–2025 tietojen mahdollinen ennakkoluonteisuus ja myöhemmät korjaukset **[UV]**
- julkaisu- ja aineiston hakupäivän sekä GitHub-ajon vastaavuus lopulliseen versioon **[UV]**.

Yleiset tietokantalinkit eivät riitä itsenäiseen toistamiseen. Julkaisun mukana tai linkkinä tulisi olla raakadata, muunnoskoodi sekä taulukko, jossa jokainen kuvion luku voidaan jäljittää lähdesarjaan.

## Ehdotettu johtopäätös ja julkaisuehdot

Nykyisellä näytöllä puolustettavin johtopäätös olisi:

> **Työttömyys, tuotanto, työllisten määrä, työtunnit ja eri tulomittarit voivat kehittyä eri tahtiin. Esitetty aineisto ei vielä osoita, että kasvun ja työllisyyden yhteys olisi rakenteellisesti muuttunut tai että tekoäly olisi muutosten syynä.**

Julkaisun edellytykset:

1. Kaikkien **[UV]**-lukujen lähde- ja laskentavarmennus.
2. Pääteesin keventäminen kuvailevaksi tai uusi, nimenomainen työllisyysherkkyyden ja mahdollisen trendimurroksen analyysi.
3. Vastanäytön ottaminen mukaan tekstiin, ei vain metodihuomautuksiin.
4. Tulokymmenyskuvion, mobiililuettavuuden ja saavutettavuuden korjaus.
5. Historiallisten analogioiden ja tekoälyviiveen joko perusteleminen tai selvä alistaminen avoimiksi kysymyksiksi.

Näiden korjausten jälkeen artikkeli voi olla **julkaisukelpoinen kuvailevana tausta-analyysinä tai esseenä**. Sitä ei nykyisellään pidä julkaista tutkimustuloksena kasvun, työllisyyden, tekoälyn tai finanssipolitiikan syyvaikutuksista.