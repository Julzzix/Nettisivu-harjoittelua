"""Aavan sivuston toimituksellinen sisältö. Tekstit ovat fiktiota."""
photos = {
    'hero': ('Lofootit, Norja', 'Oranssitakkinen vaeltaja katsoo kallion reunalta sumuiseen vuonoon.'),
    'meri': ('Saimaa, Suomi', 'Meloja ylittää auringon valaiseman salmen usvaisena aamuna.'),
    'talvi': ('Riisitunturi, Suomi', 'Punaisen mökin ikkunasta kajastaa valoa tykkylumisten kuusten keskellä.'),
    'aava': ('Aava Kelo', 'Aava Kelo kamera kädessä vuonon rannalla.')
}
projects = [
    ('vuonon-reunalla','Vuonon reunalla','hero','Ulkoilu',
     'Miten näyttää vuoren koko, kun katsoja näkee kuvan puhelimen näytöltä?',
     'Jätin vaeltajan pieneksi ja etsin kohdan, jossa oranssi takki erottuu veden vaaleasta pinnasta. Vuorten välissä kulkeva sumu erottaa harjanteet toisistaan.',
     'Sijoitin henkilön oikealle, jotta kuvan vasempaan reunaan mahtuu otsikko. Pystyrajauksessa katse seuraa vuonon mutkaa suoraan vaeltajan luo.'),
    ('ennen-tuulta','Ennen tuulta','meri','Matkailu',
     'Miltä tuntuu olla ensimmäisenä vesillä? Melontaretken tunnelma piti saada kuvaan kaukaa rannalta.',
     'Valitsin korkean kuvauspaikan ja vastavalon. Odotin, kunnes kajakki ehti valon reunaan ja melasta irtoavat pisarat näkyivät tummaa vettä vasten.',
     'Kajakin vana näyttää suunnan ja liikkeen. Etualan veden voi rajata pois vaaka­kuvasta tai jättää tilaksi lehden kansitekstille.'),
    ('ikkunavalo','Ikkunavalo','talvi','Majoitus',
     'Miten näyttää mökin lämpö kuvaamatta sisätiloja?',
     'Sommittelin ikkunan kahden lumisen puun väliin. Kuvaushetki löytyi iltahämärästä, kun ikkunan valo alkoi erottua mutta lumessa näkyi vielä sävyjä.',
     'Katse löytää mökin yhden lämpimän värin avulla. Sama yksityiskohta toimii myös pienessä majoitushaun kuvassa.')
]
services = [
    ('Brändikuvaus','Saat yhtenäisen kuvasarjan tuotteestasi aidossa käyttöympäristössä.', 'Kuvaussuunnitelma, yksi kuvauspäivä ja 15 viimeisteltyä kuvaa verkkoon ja someen.', '1 650 €'),
    ('Matkailu- ja majoituskuvaus','Näytä vieraalle, millaiseen aamuun hän herää ja mitä hän voi kokea ovelta lähtiessään.', 'Ennakkopalaveri, kaksi kuvausjaksoa samassa kohteessa ja 24 kuvaa sisätiloista ja ympäristöstä.', '2 200 €'),
    ('Kuvien lisensointi','Valitse valmis maisemakuva julkaisuun, kampanjaan tai toimitilaan.', 'Kuvaehdotukset, käyttötarkoitukseen sovitettu tiedosto ja kirjallinen käyttöoikeus yhdelle kuvalle.', '180 €')
]
about = [
    'Olen Aava, Rovaniemellä asuva valokuvaaja. Lapsena vietin kesät Saimaalla. Isoisä opetti soutamaan niin hiljaa, että airojen jäljiltä veden pintaan jäi vain kaksi pientä pyörrettä. Sellaisia yksityiskohtia etsin yhä kameran kanssa.',
    'Pohjoiseen muutin pitkien talvien takia. Kun päivänvalo kestää vain hetken, kuvauspaikka on tunnettava jo ennen aamua. Kuljen reitin ensin ilman kameraa ja mietin, mistä suunnasta valo tulee ja missä voi liikkua jälkiä jättämättä.',
    'Kuvaan ulkoilua, majoitusta ja matkailua Suomessa ja muualla Pohjoismaissa. Haluan, että kuvasta tunnistaa paikan vielä sittenkin, kun saapuu itse perille.'
]
articles = [
    ('kameran-edessa','Mitä teen käsilläni?','Kentältä','aava',
    'Kun siirryn kameran takaa sen eteen, ensimmäinen kysymykseni koskee käsiä. Rannalla vastaus löytyi kameran hihnasta.',[
    ('Kymmenen sekuntia aikaa','Asetin kameran jalustalle, käynnistin itselaukaisimen ja kävelin rantakivelle. Ehdin työntää kädet taskuihin, vetää ne takaisin ja ristiä käsivarret. Kuvassa näytin siltä kuin odottaisin myöhässä olevaa bussia.'),
    ('Pieni tehtävä','Seuraavalla kerralla otin toisen kameran mukaan. Sen hihna oli kiertynyt takin kauluksen alle. Suoristin hihnan, nostin katseen vuonolle ja kuulin sulkimen napsahtavan. Siinä kuvassa hartiani olivat viimein laskeutuneet.'),
    ('Anna liikkeen jatkua','Kun kuvaan ihmistä työssään, pyydän häntä näyttämään yhden tutun työvaiheen. Meloja säätää liivin, opas taittaa kartan. Kuvaan myös sen hetken, kun kartta on jo taskussa ja katse etsii polun alkua.'),
    ('Kokeile itse','Tue puhelin vakaasti silmien korkeudelle ja laita ajastin päälle. Ota ensin kuva, jossa katsot suoraan kameraan. Ota sitten toinen, jossa käärit paidan hihat tai kaadat kahvia kuppiin. Vertaa kuvista ensin käsiä, sitten suuta ja hartioita. Kummasta kuvasta tunnistat itsesi?')]),
    ('kuvauslista','Viisi kuvaa, jotka matkailusivusto tarvitsee','Oppaat','meri',
    'Hyvä kuvalista syntyy, kun kuljet asiakkaan reitin ensimmäisestä haaveesta lähtöaamuun.',[
    ('1. Näytä sijainti','Aloita kaukaa. Kuvaa mökki tai lähtölaituri niin, että myös vastaranta näkyy. Kuvasta pitäisi ymmärtää, millaisessa maisemassa päivä alkaa.'),
    ('2. Kulje ovelta rantaan','Kuvaa reitti vieraan silmien korkeudelta. Pitkät portaat tai kivikkoinen polku kannattaa näyttää jo varausta harkitsevalle.'),
    ('3. Anna ihmisen tehdä jotain','Airot kolahtavat veneen pohjalle, liivi napsahtaa kiinni. Pyydä kuvattavaa tekemään tuttu asia omaan tahtiinsa. Sovi kuvien käytöstä kirjallisesti.'),
    ('4. Pysähdy lähelle','Valitse yksi yksityiskohta, joka kuuluu juuri tähän paikkaan. Se voi olla puinen melojen teline, johon paikallinen tekijä on kaivertanut järven nimen.'),
    ('5. Kuvaa toinen vuorokaudenaika','Palaa aamun kuvauspaikalle illalla. Näytä, miten sama ranta muuttuu tuulen tyyntyessä. Ota viimeisestä näkymästä sekä pysty- että vaakakuva.')]),
    ('sininen-hetki','Kun ikkunat syttyvät','Kentältä','talvi',
    'Pakkasiltana kuvaus alkaa usein vasta silloin, kun tekisi mieli pakata tavarat ja mennä sisälle.',[
    ('Kaksi valoa','Taivas tummuu minuutti minuutilta. Mökin ikkuna pysyy yhtä kirkkaana. Jossain välissä niiden välinen ero on niin pieni, että ikkunan ruudut ja lumen muodot erottuvat samassa kuvassa.'),
    ('Odottamisen työ','Asetan kameran jalustalle ennen hämärää. Otan kuvan muutaman minuutin välein ja tarkistan kirkkaimmat kohdat. Näin minun ei tarvitse arvailla oikeaa hetkeä sormet kohmeessa.'),
    ('Paluumatka','Vara-akku kulkee sisätaskussa ja otsalamppu lähellä. Suljen kameran laukkuun jo ulkona, jotta se lämpenee sisällä hitaasti eikä kylmään pintaan tiivisty heti vettä.')]),
    ('kuvien-kayttoo','Mitä kuvan käyttöoikeus kattaa?','Oppaat','hero',
    'Kuvaustarjouksia on helpompi verrata, kun olet ensin kirjannut ylös, missä kuvat näkyvät.',[
    ('Kanavat','Erota yrityksen omat verkkosivut, somejulkaisut, painotuotteet ja maksettu mainonta. Yhteen kanavaan sovittu käyttö ei automaattisesti kata muita.'),
    ('Aika ja alue','Kirjaa kampanjan kesto ja maat. Jos kuva jää verkkosivuille kampanjan päätyttyä, sovi siitä samalla.'),
    ('Kumppanit','Saako paikallinen matkailuyhdistys julkaista kuvan? Entä jälleenmyyjä? Nimeä tarvittavat käyttäjät ennen tarjousta ja tallenna sovitut ehdot kuvatiedostojen yhteyteen.')])
]
# Näkyvät vasta, kun käytössä on oikea julkaisukohde.
products = []  # (nimi, kuvaus, hinta, https-osoite)
social = []    # (nimi, https-osoite)
booking = ''
newsletter = ''
