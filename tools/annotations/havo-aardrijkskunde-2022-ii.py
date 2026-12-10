# Annotaties (STAP 1B, 3-4) voor HAVO-AK-22-II-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/HAVO-AK-22-II-O.pdf havo-aardrijkskunde-2022-ii
#   python3 tools/ak_emit.py output/havo-aardrijkskunde-2022-ii tools/annotations/havo-aardrijkskunde-2022-ii.py
SOURCE = "HAVO Aardrijkskunde 2022-II"
KPDF = "pdfs/HAVO-AK-22-II-K.pdf"

W = "Samenhangen en verschillen in de wereld"
A = "Samenhangen en verschillen op aarde"
G = "Gebiedskenmerken"
L = "Nationale en regionale vraagstukken"

# page = 0-based index in the -K.pdf
KAARTEN = {
    "us": dict(page=6, slug="verenigde-staten", title="Verenigde Staten",
               desc="Verenigde Staten (Grote Bosatlas 55e editie, kaartblad 204/205), schaal 1: 17.000.000. "
                    "Natuurkundige overzichtskaart met hoogte- en dieptekleuren, rivieren, staten, plaatsen, verkeer en "
                    "grenzen. De kaart toont o.a. dat Utah in een hooggelegen gebied tussen de Rocky Mountains en de "
                    "gebergten langs de westkust ligt, ver van zee."),
    "pt": dict(page=9, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 1e editie, kaartblad 218A), schaal 1: 90.000.000. Wereldkaart met de "
                    "tektonische platen en hun namen, de typen plaatgrenzen (divergent, convergent met subductie, "
                    "transform), de bewegingsrichting van de platen, diepzeetroggen, vulkanen en aardbevingshaarden. De "
                    "kaart toont o.a. de plaatgrens tussen de Indisch-Australische plaat en de Pacifische plaat bij Tonga."),
    "kz": dict(page=11, slug="aarde-klimaatgebieden-zeestromen", title="Aarde Klimaatgebieden / Zeestromen",
               desc="Aarde Klimaatgebieden / Zeestromen (Grote Bosatlas 55e editie, kaartblad 244), schaal 1: 90.000.000. "
                    "Wereldkaart met de klimaatgebieden volgens Köppen, warme en koude zeestromen met hun namen, en een "
                    "inzetkaart over de oceanische circulatie. De kaart toont o.a. de zeestroom die in de Grote Oceaan "
                    "van de omgeving van Tonga westwaarts naar de noordoostkust van Australië stroomt."),
    "br": dict(page=7, slug="brazilie", title="Brazilië",
               desc="Brazilië (Grote Bosatlas 55e editie, kaartblad 228), schaal 1: 20.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, stuwdammen en stuwmeren, deelstaten, plaatsen "
                    "naar inwonertal, wegen, spoorwegen, nationale parken en grenzen. De kaart toont o.a. de ligging van "
                    "het noordoosten van Brazilië met de rivier de São Francisco en het Sobradinho-stuwmeer, en de grote "
                    "steden in dat gebied."),
    "kl": dict(page=10, slug="aarde-klimaat", title="Aarde Klimaat",
               desc="Aarde Klimaat (Grote Bosatlas 55e editie, kaartblad 240A-D), schaal 1: 200.000.000. Vier kaarten: "
                    "temperatuur en neerslag in januari en in juli, en luchtdruk en winden in januari en in juli (gebieden "
                    "met hoge en lage luchtdruk, isobaren, bestendige en veranderlijke winden). De kaarten tonen o.a. dat "
                    "het noordoosten van Brazilië in juli onder invloed van hoge luchtdruk ligt."),
}

EX = {
"Streaming en de muziekindustrie": {
 "labels": {"b1": "bron 1: top 10 muziekmarkten in 2017 en 2018 naar omzet",
            "b2": "bron 2: inkomsten in de muziekindustrie",
            "b3": "bron 3: de opkomst van streamingdiensten"},
 "desc": {"b2": "Gestapeld staafdiagram van de inkomsten in de muziekindustrie (in Amerikaanse dollars x miljard) van 2001 "
                "tot en met 2018. Legenda: fysiek (o.a. cd's), digitaal (excl. streamen), streamen, overige inkomsten; "
                "totale inkomsten in Amerikaanse dollars (x miljard). De totale inkomsten dalen van 23,9 (2001) tot 14,3 "
                "(2014) en stijgen daarna tot 19,1 (2018). Fysiek daalt van 23,3 (2001) tot 4,7 (2018); streamen stijgt "
                "vanaf 2011 tot 9,4 in 2018; digitaal stijgt tot 4,4 (2012) en daalt daarna tot 2,3 (2018).",
          "b3": "Foto's van de Nederlandse artiesten Ronnie Flex, Josylvio, Suzan en Freek en Davina Michelle."},
 "q": {
  1: ([W], ["indicatoren", "demografisch kenmerk", "economisch kenmerk", "welvaart", "afzetmarkt"],
      "Een gemeenschappelijk demografisch en economisch kenmerk geven van landen met een grote muziekmarkt."),
  2: ([W], ["tijdruimtecompressie", "ict-technologie", "streaming", "globalisering", "oorzaak-gevolgrelatie"],
      "Uitleggen hoe de muziekindustrie door tijdruimtecompressie sterk veranderd is."),
  3: ([W], ["centrum-periferie", "sociaal-culturele dimensie", "politieke dimensie", "amerikanisering", "culturele globalisering"],
      "Vanuit de sociaal-culturele en politieke dimensie het centrum-periferiepatroon in de muziekindustrie aangeven."),
  4: ([W], ["culturele globalisering", "culturele identiteit", "regionale identiteit", "streaming"],
      "Aangeven hoe streamingsdiensten bijdragen aan culturele globalisering en aan herwaardering van regionale identiteiten."),
 }},
"Verstedelijking in Afrika": {
 "labels": {"b4": "bron 4: verdeling van de bevolking over steden en landelijk gebied",
            "b5": "bron 5: de wijk Makoko in de Nigeriaanse hoofdstad Lagos"},
 "desc": {"b4": "Gestapeld staafdiagram met per werelddeel (Afrika, Azië, Europa, Latijns-Amerika en Caribisch gebied, "
                "Noord-Amerika, Oceanië) voor 2018 en 2030 het percentage van de bevolking naar aantal inwoners in een stad. "
                "Legenda: > 10 miljoen, 5 - 10 miljoen, 1 - 5 miljoen, 500.000 - 1 miljoen, < 500.000, landelijk gebied. "
                "Het aandeel landelijk gebied is in 2018 ongeveer: Afrika 57%, Azië 50%, Europa 25%, Latijns-Amerika 19%, "
                "Noord-Amerika 18%, Oceanië 32%; in 2030 is dat overal lager.",
          "b5": "Foto van de wijk Makoko in Lagos: een dichtbebouwde sloppenwijk van houten huizen op palen in het water, met "
                "op de achtergrond een brug en de stad."},
 "q": {
  5: ([W], ["verstedelijking", "verstedelijkingsgraad", "miljoenensteden", "diagram lezen"],
      "Met een staafdiagram bepalen of drie uitspraken over verstedelijking in werelddelen juist of onjuist zijn."),
  6: ([W], ["verstedelijkingsgraad", "verstedelijkingstempo", "verband", "diagram lezen"],
      "Het verband tussen verstedelijkingsgraad en verstedelijkingstempo geven en het werelddeel met het laagste tempo noemen."),
  7: ([W], ["urbanisatie", "selectieve migratie", "leeftijdsopbouw", "natuurlijke bevolkingsgroei", "redenering"],
      "Beredeneren waarom de leeftijdssamenstelling van migranten bijdraagt aan de snelle bevolkingsgroei van Lagos."),
  8: ([W], ["demografische transitie", "vruchtbaarheid", "sociaal-culturele factoren", "verstedelijking"],
      "Twee redenen geven waarom het lang duurt voordat vrouwen in de stad minder kinderen krijgen."),
 }},
"Marsonderzoek in Utah, Verenigde Staten": {
 "labels": {"b6": "bron 6: Marsonderzoek in Utah",
            "b7": "bron 7: satellietbeeld van de omgeving van het Mars Desert Research Station",
            "b8": "bron 8: klimaatdiagram Hanksville"},
 "desc": {"b6": "Twee foto's van onderzoekers in ruimtepakken in een rode rotswoestijn, en een kaartje met de locatie van het "
                "Mars Desert Research Station (MDRS) bij Hanksville in Utah, met de staten Nevada, Californië, Arizona en "
                "de plaatsen Salt Lake City, Las Vegas, Los Angeles en Phoenix; inzetkaart met de ligging in de Verenigde "
                "Staten.",
          "b7": "Satellietbeeld van een rood en grijs rotswoestijnlandschap met kale plateaus, steile hellingen en "
                "vertakte geulen/droge rivierbeddingen. Schaal 0 - 10 km.",
          "b8": "Klimaatdiagram van Hanksville met de temperatuur (°C, lijn) en neerslag (mm, staven) per maand. De "
                "temperatuur loopt op van ongeveer 0 °C in januari tot ongeveer 26 °C in juli; de neerslag is het hele "
                "jaar zeer gering (rond 10-20 mm per maand)."},
 "kaarten": [("us", [10])],
 "q": {
  9: ([A], ["gesteentekringloop", "sedimentgesteente", "zandsteen", "kalksteen", "fossielen"],
      "De hoofdgroep van zandsteen noemen en een ander gesteente uit die hoofdgroep met fossielen."),
  10: ([A], ["regenschaduw", "reliëf", "dalende lucht", "neerslag", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom in Utah nauwelijks neerslag valt."),
  11: ([A], ["stromend water", "erosiegeulen", "satellietbeeld lezen", "exogene processen"],
       "Op een satellietbeeld een aanwijzing voor stromend water in een woestijngebied aanwijzen."),
  12: ([A], ["chemische verwering", "mechanische verwering", "klimaatverandering", "klimaatdiagram lezen"],
       "De verweringsvormen bij het Mars Desert Research Station noemen en de klimaatverandering die de verandering verklaart."),
 }},
"Vulkanisme in Oceanië": {
 "labels": {"b9": "bron 9: Tonga en Tofua",
            "b10": "bron 10: drijvend puimsteen in de Stille Oceaan",
            "b11": "bron 11: het koraalrif van Great Barrier Reef, ten noordoosten van Australië"},
 "desc": {"b9": "Satellietfoto 'Bovenaanzicht Tofua' van een rond eiland met in het midden een grote caldera met een meer "
                "en een kleine kegel (schaal 0 - 2,3 km), en een kaartje 'Ligging Tofua' met Australië, Nieuw-Zeeland, "
                "Indonesië, Fiji en Tonga (schaal 0 - 1100 km).",
          "b10": "Twee foto's: een man met een groot stuk puimsteen en een zee bedekt met drijvend puimsteen. Kaart "
                 "'Verplaatsing van drijvend puimsteen na een onderzeese uitbarsting net ten noorden van Tofua tussen 6 en "
                 "8 augustus 2019' met actieve vulkanen, verkleurd water van 6 tot 8 augustus en de grote hoeveelheid "
                 "drijvend puimsteen op 8 t/m 14 augustus (oppervlakten van 167,2 km² tot 97,3 km²), die naar het "
                 "zuidwesten/westen drijft.",
          "b11": "Luchtfoto van het koraalrif van het Great Barrier Reef met turquoise ondiep water en de rand van het rif."},
 "kaarten": [("pt", [13]), ("kz", [15])],
 "q": {
  13: ([A], ["platentektoniek", "subductie", "caldera", "vulkanisme", "Pacifische plaat"],
       "De platen bij Tonga noemen, uitleggen hoe een caldera ontstaat en aangeven waaruit blijkt dat de vulkaan actief is."),
  14: ([A], ["stollingsgesteente", "puimsteen", "lava", "ontgassing", "explosieve eruptie"],
       "In twee stappen het ontstaan van de holtes en gaatjes in puimsteen beschrijven."),
  15: ([A], ["zeestromen", "oceanische circulatie", "Zuidequatoriale Stroom", "kaart lezen"],
       "De zeestroom noemen die het puimsteen naar het Great Barrier Reef brengt."),
  16: ([A], ["biodiversiteit", "koraalrif", "ecosysteem", "vulkanisme"],
       "Een mogelijk negatief en een mogelijk positief effect van drijvend puimsteen op de biodiversiteit van het koraalrif geven."),
 }},
"Waterschaarste in de caatinga": {
 "labels": {"b12": "bron 12: klimaatgrafieken van drie locaties in Brazilië",
            "b13": "bron 13: landschapszones in Brazilië",
            "b14": "bron 14: neerslag in Brazilië"},
 "desc": {"b12": "Drie klimaatgrafieken (a, b, c) met temperatuur (°C, lijn) en neerslag (mm, staven) per maand. a: "
                 "temperatuur rond 27 °C, neerslag van ongeveer 100-150 mm in december tot en met april en vrijwel droog "
                 "van juni tot en met oktober. b: temperatuur rond 27 °C, het hele jaar veel neerslag (ongeveer 150-360 mm "
                 "per maand). c: temperatuur rond 24 °C, veel neerslag van oktober tot en met april (tot ongeveer 280 mm) en "
                 "vrijwel droog van juni tot en met augustus.",
          "b13": "Kaart van Brazilië met de landschapszones selva, cerrado en caatinga en de plaatsen Manaus, Belém, "
                 "Fortaleza, Recife, Salvador, Porto Velho, Cuiabá, Brasília, Belo Horizonte, São Paulo, Rio de Janeiro "
                 "en Porto Alegre. Legenda: tropisch regenwoud, loof- en gemengd woud, grasland, (half-)open savanne, "
                 "cultuurgrond, moeras/mangrove, rivier.",
          "b14": "Kaart van Brazilië met de gemiddelde jaarlijkse neerslag in mm: minder dan 750, 750 - 1000, 1000 - 1500, "
                 "1500 - 2000, 2000 - 3000, 3000 of meer, en rivieren. Het binnenland van het noordoosten (rond Recife en "
                 "Salvador) krijgt minder dan 750 mm per jaar; het Amazonegebied 2000 mm of meer."},
 "kaarten": [("br", [17, 19]), ("kl", [18])],
 "q": {
  17: ([G], ["caatinga", "cerrado", "selva", "klimaatgrafiek lezen", "landschapszones"],
       "Drie klimaatgrafieken koppelen aan de landschapszones caatinga, cerrado en selva."),
  18: ([G, A], ["caatinga", "hogedrukgebied", "dalende lucht", "ITCZ", "oorzaak-gevolgrelatie"],
       "Met de overheersende luchtdruk uitleggen waarom de caatinga een periode met weinig neerslag heeft."),
  19: ([G], ["waterschaarste", "bevolkingsdruk", "irrigatie", "caatinga", "sociaalgeografische oorzaken"],
       "Twee sociaalgeografische oorzaken van waterschaarste in de caatinga geven."),
  20: ([G], ["ontbossing", "stuwmeer", "afstroming", "sedimentatie", "erosie"],
       "Aangeven hoe houtkap op korte en lange termijn het Sobradinho-stuwmeer beïnvloedt."),
 }},
"Ongelijkheid in Brazilië door de tijd heen": {
 "labels": {"b15": "bron 15: etnische samenstelling van de bevolking",
            "b16-17": "bron 16 en 17: sociaal-economische ongelijkheid en Human Development Index (HDI)"},
 "desc": {"b15": "Kaart van Brazilië met per deelstaat een cirkeldiagram van de samenstelling van de bevolking (blank, "
                 "gemengd, zwart, inheems, overigen); de grootte van de cirkel geeft het bevolkingsaantal in miljoen "
                 "inwoners in 2010 (1 tot 40).",
          "b16-17": "Twee kaarten van Brazilië naast elkaar. Bron 16 'Sociaal-economische ongelijkheid': inkomensverdeling "
                    "volgens de GINI-index per staat (schaal van 0 tot 1, censusgegevens 2010; 0,49 - 0,65, van 'eerlijk' "
                    "naar 'oneerlijk'; Brazilië gemiddeld 0,60). Bron 17 'Human Development Index (HDI)' per staat "
                    "(censusgegevens 2010; gemiddeld, hoog, zeer hoog; Brazilië gemiddeld 0,73, minimum 0,63 (Alagoas), "
                    "maximum 0,82 (FD Brasília)). In het noorden en noordoosten is de ongelijkheid groter en de HDI lager "
                    "dan in het zuiden en zuidoosten."},
 "q": {
  21: ([G, W], ["kolonialisme", "etnische diversiteit", "slavernij", "multiculturele samenleving", "redenering"],
       "Beredeneren dat in de koloniale periode de basis voor de multiculturele samenleving van Brazilië werd gelegd."),
  22: ([G], ["export van landbouwproducten", "grootgrondbezit", "sociale ongelijkheid", "redenering"],
       "Beredeneren dat de groei van de export rond 1900 de sociale ongelijkheid in Brazilië vergrootte."),
  23: ([G], ["industrialisatie", "favelas", "ruimtelijke segregatie", "ongelijkheid in de stad"],
       "Aangeven hoe de groeiende ongelijkheid zichtbaar werd in de ruimtelijke opbouw van de stad."),
  24: ([G], ["Gini-coëfficiënt", "HDI", "etnische diversiteit", "welvaartsverschillen", "kaart vergelijken"],
       "Met kaarten bepalen of twee uitspraken over etniciteit, ongelijkheid en HDI in Brazilië juist zijn."),
  25: ([G, W], ["export van grondstoffen", "grondstoffenprijzen", "eenzijdige economie", "argumenteren"],
       "Een argument voor en tegen de stelling geven dat Brazilië gebaat is bij een grotere mondiale vraag naar grondstoffen."),
 }},
"Het Honigcomplex in Nijmegen": {
 "labels": {"b18": "bron 18: het Honigcomplex in Nijmegen",
            "b19": "bron 19: Nijmegen met ontwikkelingsgebied Waalfront",
            "b20": "bron 20: straat in de wijk de Biezen met op de achtergrond het Honigcomplex",
            "b21": "bron 21: woningkenmerken van de wijk de Biezen in Nijmegen (2020)"},
 "desc": {"b18": "Foto van het oude Honigcomplex: een groot fabrieksgebouw aan de Waal.",
          "b19": "Kaart van Nijmegen met de Waal, het centrum, Weurt, Lent en de ligging van de luchtfoto 'Waalfront'. "
                 "Legenda: bebouwing, natuur/bosgebied, landbouwgebied, water, snelweg, doorgaande weg, spoorweg, station. "
                 "Daaronder een luchtfoto van het Waalfront aan de Waal met het Honigcomplex, de locatie van bron 20 en het "
                 "ontwikkelingsplan 'Waalfront' (omlijnd).",
          "b20": "Foto van een straat met rijtjeshuizen, geparkeerde auto's en bomen in de wijk de Biezen, met op de "
                 "achtergrond het Honigcomplex.",
          "b21": "Drie staafdiagrammen voor de wijk de Biezen (aantal woningen: 4.720). Woningmarkt huur/koop: sociale huur "
                 "ongeveer 2.300, particuliere huur ongeveer 800, koop ongeveer 1.400, onbekend ongeveer 50. Woningwaarde in "
                 "euro's: <150.000, 150.000-179.999, 180.000-219.999, 220.000-279.999, 280.000-364.999, >365.000, onbekend "
                 "(de meeste woningen tussen 180.000 en 280.000). Aantal woningen per bouwjaar: <1900, 1900-1945, "
                 "1946-1965, 1966-1985, 1986-1999, 2000-2009, 2010-heden, onbekend (veel woningen uit 1900-1945 en "
                 "2010-heden)."},
 "q": {
  26: ([L], ["vestigingsfactoren", "ligging aan het water", "transport", "overstromingsrisico"],
       "Twee redenen geven waarom de locatie van de Honigfabriek gunstig was en een risico van die locatie."),
  27: ([L], ["publiek-private samenwerking", "herstructurering", "smart city", "stedelijke transformatie"],
       "Bepalen of drie uitspraken over het ontwikkelingsplan Waalfront juist of onjuist zijn."),
  28: ([L], ["creatieve economie", "herbestemming", "oude bedrijventerreinen", "huurprijzen"],
       "Twee redenen geven waarom bij herontwikkeling van fabrieksterreinen vaak gekozen wordt voor de creatieve sector."),
  29: ([L], ["gentrificatie", "woningkenmerken", "sociale huur", "verdringing", "redenering"],
       "In drie stappen beredeneren waarom bewoners van de wijk de Biezen gentrificatie vrezen."),
 }},
"Ruimte voor de Rivier, 25 jaar later": {
 "labels": {"b22": "bron 22: Storm Ciara"},
 "desc": {"b22": "Foto van de gesloten Oosterscheldekering bij storm, met hoge golven en een persoon op de voorgrond."},
 "q": {
  30: ([L], ["Ruimte voor de Rivier", "hoogwater", "overstromingen", "waterbeleid"],
       "De aanleiding noemen voor het overheidsprogramma Ruimte voor de Rivier."),
  31: ([L], ["regiem", "klimaatverandering", "verstening", "piekafvoer", "oorzaak-gevolgrelatie"],
       "Uitleggen hoe klimaatverandering en menselijk handelen het regiem van rivieren onregelmatiger maken."),
  32: ([L], ["Tweede Deltacommissie", "integraal waterbeheer", "Deltaprogramma", "waterveiligheid"],
       "Twee adviezen van de Tweede Deltacommissie noemen die horen bij integraal waterbeleid."),
  33: ([L], ["stormvloedkering", "noordwesterstorm", "springtij", "rivierafvoer", "waterberging"],
       "Aangeven waarom stormvloedkeringen pas bij noordwestenwind dicht gaan en niet dagenlang dicht kunnen blijven."),
 }},
}
