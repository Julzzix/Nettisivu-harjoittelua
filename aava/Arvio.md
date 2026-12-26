# Aava Kelo | Brändi ja laadunarviointi

## Brändi

Aava on kuvitteellinen rovaniemeläinen ulkoilu- ja matkailuvalokuvaaja. Hänen työtään ohjaavat uteliaisuus, luonnon kunnioittaminen ja tarkkuus. Suomenkielinen sivusto palvelee aluksi kotimaisia matkailuyrittäjiä, majoituskohteita ja ulkoilubrändien markkinointitiimejä. Kuvausalue ulottuu Pohjoismaihin. Ihminen ja persoona ovat esillä, yksityiselämää avataan vain tarinan kannalta tarpeellisissa kohdissa.

**Pohjoisen valossa.** Aava kuvaa miltä paikassa tuntuu olla. Asiakkaan ongelma on usein konkreettinen. Yksi kaunis vaakakuva ei kerro, mitä paikan päällä voi tehdä, eikä välttämättä toimi varauspalvelun pikkukuvassa. Aavan suunnitelmassa yksi tarina toimii isossa otsikkokuvassa, puhelimen pystynäkymässä ja pienessä nostossa. Tätä havainnollistetaan kolmella esimerkillä. Kyseessä on valittu asemointi, jonka kysyntää ei vielä ole mitattu.

Kuvien sävyissä toistuvat kuusenvihreä, lämmin iltavalo ja vaalea paperi. Vuorimerkki yhdistää usean rinteen ja auringon. Instrument Serif ja sen kursiivi antavat otsikoille rytmin. DM Sans pitää hinnat ja ohjeet selkeinä. Aava puhuu minämuodossa, kertoo työvaiheista ja antaa lukijan arvioida kuvia itse.

**Ensisijainen tavoite** on saada kuvauspyyntöjä. Kävijä tutustuu projektiin, avaa palvelun sisällön ja hinnan ja näkee kyseisen palvelun valmiiksi valittuna lomakkeella. Kokeilussa polku päättyy esikatseluun. Toisena reittinä opas tarjoaa ladattavan kuvauslistan. Sähköpostilistan, oppaiden ja kurssien kysyntää voi tutkia myöhemmin. Mahdollisia jatkuvia tulonlähteitä ovat vuodenaikojen mukaan toistuvat kuvaukset ja kuvalisenssien uusiminen.

## Kriittinen itsearvio

| Osa-alue | /10 | Perustelu |
|---|---:|---|
| Visuaalinen laatu | 9 | Kuvien rajaukset ja typografia tukevat toisiaan. Kuvavalikoima toistuu artikkeleissa. |
| Ammattimaisuus | 9 | Hinnat, rajaukset ja ehdot näkyvät samassa yhteydessä. |
| Tunnistettavuus | 8 | Yhtenäinen kuvakieli ja oma merkki. Vuorimotiivi on alalla yleinen. |
| Luotettavuus | 7 | Kokeilu on merkitty näkyvästi. Todelliset referenssit puuttuvat tarkoituksella. |
| Käyttökokemus | 9 | Lyhyet polut sekä linkit takaisin lähtökohtaan. Käyttäjätestejä ei ole tehty. |
| Mobiilikäytettävyys | 9 | Valikko, skaalautuvat kuvat ja suuret kosketuskohteet. Fyysiset laitteet vielä testaamatta. |
| Myyntipotentiaali | 7 | Esimerkkihinnat auttavat valinnassa. Yhteydenottoja ei vastaanoteta eikä kysyntää ole mitattu. |
| Hakukoneoptimointi | 9 | Omat sivut ja metatiedot. Julkista indeksoitumista tai hakusijoja ei ole todennettu. |
| Tekninen suorituskyky | 9 | Staattiset sivut, paikalliset fontit ja WebP. Oikeiden kävijöiden mittaustiedot puuttuvat. |
| Skaalautuvuus | 8 | Sisältö ja ulkoasu ovat erillään. Tilit, maksut ja hallinta tarvitsevat taustapalvelut. |
| Sisällön kiinnostavuus | 8 | Käytännöllinen kuvauslista ja kolme näkökulmaa kuvaamiseen. Seuraava lisäys olisi kuvasarja saman projektin eri vaiheista. |

## Testit

Paikallinen Lighthouse-mobiiliajo etusivulle, enimmäistulos 100 pistettä.

| Koonti | Suorituskyky | Saavutettavuus | Parhaat käytännöt | SEO |
|---|---:|---:|---:|---:|
| Yksityinen | 100 | 100 | 100 | 69 |
| Julkaisuasetukset, vain paikallinen testi | 100 | 100 | 100 | 100 |

Yksityisen version hakukonepisteisiin vaikutti tarkoituksellinen indeksointikielto. Arvot kuvaavat yhtä paikallista ajoa kummallakin asetuksella. Julkaisuasetusten testissä käytettiin esimerkkiosoitetta. Sivustoa ei julkaistu.

Playwright ja Chromium kävivät läpi yhdeksän sivua leveyksillä 320, 375, 430, 700, 768, 900, 1024 ja 1440 px. Tarkistettiin vaakaylivuoto sekä HTML-linkkien vastaukset ja ankkurikohteet. Työpöytä- ja puhelinkoossa kokeiltiin kuvien vaihtoa painikkeilla, projektilinkkiä, päävalikkoa, mobiilivalikon sulkemista Esc-näppäimellä, kaikkia palveluvalintoja, artikkelisuodatusta, tiedoston latausta, usein kysyttyjä kysymyksiä, pakollisia kenttiä ja viestin näyttämistä tekstinä. Axe-core ei raportoinut rikkomuksia yhdeksän sivun oletustiloissa. Näkymistä tarkastettiin lisäksi kuvakaappauksia. Korjattiin erityisesti tabletin kuvarajausta, kapean näytön välistystä ja valikon kohdistusta.

Tämä ei ole WCAG-vaatimustenmukaisuustodistus. Ruudunlukijat, koko näppäimistöpolku, pyyhkäisyeleet fyysisillä laitteilla, Safari, Firefox, eri kuvien tekstikontrastit kaikilla rajauksilla, oikeat jakopalvelut ja tuotantopalvelin vaativat erillistä testausta. Lomakkeen toimitusta, maksamista tai tilaamista ei ole kytketty ulkoisiin järjestelmiin.
