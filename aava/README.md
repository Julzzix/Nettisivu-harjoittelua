# Aava Kelo — Pohjoisen valossa

Fiktiivinen suomalainen henkilöbrändi. Henkilö, tarina, kohteisiin sijoitetut esimerkkiprojektit ja hinnasto on luotu harjoitukseen. Tekoälykuvat havainnollistavat tyyliä. Ne eivät dokumentoi todellisia paikkoja tai asiakastöitä. GitHub Pages -kokeilu käyttää main-haaran docs-kansiota. Maksullisia palveluita ei ole liitetty.

## Käynnistys ja muokkaus

Tarvitset paikallisesti Pythonin 3.10 tai uudemman. Sivut toimivat ilman erillistä sovelluspalvelinta. Avaa komentorivi puretun paketin aava-kansiossa ja suorita seuraavat komennot.

```sh
python3 build.py
python3 -m http.server 3000 --bind 127.0.0.1 --directory ../docs
```

Avaa selaimessa http://127.0.0.1:3000/ ja lopeta palvelin näppäimillä Ctrl+C. Windowsissa komento voi olla py eikä python3. Työtilan yksityinen esikatselu on jo käynnissä. Jos muutat lähdetiedostoja siellä, suorita vain ensimmäinen komento ja päivitä selain.

* Muokkaa sisältöä tiedostossa content.py. Kopioi uuden projektin tai artikkelin pohjaksi olemassa oleva tietue. Anna yksilöllinen lyhyt osoite pienillä kirjaimilla ja yhdysmerkeillä. Projektien järjestys määrää pääkuvien järjestyksen. Säilytä vähintään yksi projekti. Palvelun järjestys vastaa yhteydenottolomakkeen valintaa.
* build.py sisältää HTML-pohjat, etusivun pääviestin, lomakkeen, usein kysytyt kysymykset ja tietosuojan. Syötä vain luotettua, itse tarkastettua sisältöä. Generaattori sallii toimitetun HTML-koodin ja sitä ei saa kytkeä suoraan käyttäjäsyötteisiin.
* assets/site.css määrittää värit, välit, kirjasimet ja mobiilinäkymät. assets/site.js hoitaa valikon, kuvien vaihdon, suodattimet ja viestin esikatselun. DM Sans ja Instrument Serif ovat paikallisia. Säilytä mukana toimitetut lisenssit.
* Lisää uutta kuvatunnistetta varten assets-kansioon tunniste.webp (1672 px), tunniste-sm.webp (850 px) ja tunniste.jpg (1200 × 630 jakoa varten). Kirjaa sijainti ja saavutettava kuvailu photos-sanakirjaan. Testaa rajaus pysty- ja vaakasuunnassa. Vaihda myös jakokuva, kun vaihdat kuvituksen.
* ../docs on generoitu kansio. Älä muokkaa sitä käsin. Kun poistat sivuja tai muutat osoitteita, nimeä vanha docs-kansio varmuuskopioksi ennen uutta koontia, jotta vanhat sivut eivät jää mukaan. Tarkasta linkit myös alihakemistossa. Säilytä erillinen varmuuskopio lähteistä.

## Julkaisun ylläpito

Päivitä tiedostot aava-kansiossa, suorita python3 build.py ja vie myös päivittynyt docs-kansio main-haaraan. Pages julkaisee muutokset automaattisesti. Kokeilussa noindex on päällä. Seuraavat ohjeet koskevat myöhempää indeksoitavaa julkaisua.

1. Pyydä omistajan hyväksyntä. Myös lähdetiedoston lisääminen julkiseen GitHub-repositorioon tekee sen näkyväksi. Indeksointikielto ei ole salasanasuojaus.
2. Jos kyse on aidosta liiketoiminnasta, vaihda fiktiiviset tiedot, kuvat ja ehdot oikeiksi, varmista oikeudet ja valitse kaupalliseen käyttöön sopiva palvelu. Pidä kokeilussa fiktiomerkintä näkyvissä.
3. Lomake on esikatselu, joka toimii selaimessa. Vastaanottajaa, tietokantaa tai viestien lähetysrajapintaa ei ole. Oikeaa lähettämistä varten tarvitaan HTTPS-palvelu, palvelinpuolen pituus-, tyyppi- ja alkuperätarkistukset, pyyntömäärien rajoitus, piilokentän tarkistus ja tarvittaessa bottitarkistus. Älä vie salaisia avaimia sivuille tai versionhallintaan. Testaa virhetilat ja toimitus. Selosta rekisterinpitäjä, käsittelyperusteet, vastaanottajat, säilytysajat ja oikeudet ennen käyttöönottoa.
4. Muodosta hyväksytty julkaisuversio tyhjään docs-kansioon. Esimerkiksi alla oleva komento olettaa oman verkkotunnuksen. Korvaa osoite todellisella HTTPS-osoitteella mahdollinen alihakemisto mukaan lukien. Tämä luo tiedostot paikallisesti, poistaa indeksointikiellon ja päivittää canonical-, Open Graph-, Schema.org- ja sivukarttaosoitteet.

```sh
SITE_URL=https://oma-verkkotunnus.example/ PUBLIC_BUILD=yes python3 build.py
```

5. Julkaise vain docs-kansion sisältö. GitHub Pages -asetuksista voi valita Settings → Pages → Deploy from a branch → main → /docs. Käytä silloin SITE_URL-arvona juuri kyseisen projektisivuston osoitetta. Varmista julkaisun jälkeen HTTPS, mobiilivalikko, lataus, lomake, esikatselukuvat, robots.txt ja sitemap.xml. Harjoitusjulkaisun voi lopettaa asetusten Unpublish site -toiminnolla, mutta se ei piilota julkista lähdekoodia.
6. Tarkista sisällöt ja linkit neljännesvuosittain. Seuraa palautetta ennen ominaisuuksien lisäämistä. Aja Lighthouse uudestaan oikeassa ympäristössä ja testaa keskeiset polut näppäimistöllä, ruudunlukijalla ja puhelimella.

## Laajennukset

Aseta content.py-tiedostoon social, booking, newsletter ja products vasta, kun sinulla on oikeat HTTPS-osoitteet. Tyhjät osiot jäävät pois. Aloita maksuttomasta kuvauslistasta. Tarjoa erillinen vapaaehtoinen uutiskirje, jossa on vahvistus ja helppo peruutus. Älä kerää henkilötietoja kokeilussa.

Maksullisille oppaille voi lisätä maksulinkin. Automaattinen toimitus, jäsenyydet, kurssit ja asiakastilit tarvitsevat erillisen palvelun, tunnistautumisen ja käyttöoikeuksien tarkistukset. Vahvista Stripe-tapahtumat palvelimella. Hallintapaneelin ja CMS:n voi liittää vaihtamalla sisältömoduulin tarkistettuun tietolähteeseen. Kieliversiot kannattaa generoida omiin polkuihinsa kielikohtaisilla metatiedoilla. Lisää automaatioita, tekoälyavustaja tai analytiikka vasta tarpeen mukaan. Arvioi tietosuoja ja hanki tarvittavat suostumukset ennen seurantaa tai ulkoisia upotuksia.
