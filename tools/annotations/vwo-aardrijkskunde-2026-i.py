# Annotaties (STAP 1B, 3-4) voor VWO-AK-26-I-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/VWO-AK-26-I-O.pdf vwo-aardrijkskunde-2026-i --bron-at 1:1
# (p1: bron 1 staat in een kader zonder kop "bron 1"; --bron-at maakt er bron 1 van)
#   python3 tools/ak_emit.py output/vwo-aardrijkskunde-2026-i tools/annotations/vwo-aardrijkskunde-2026-i.py
SOURCE = "VWO Aardrijkskunde 2026-I"
KPDF = "pdfs/VWO-AK-26-I-K.pdf"

S = "Samenhang en verscheidenheid in de wereld"
A = "De aarde als natuurlijk systeem; samenhangen en diversiteit"
G = "Afbakening en gebiedskenmerken (Zuid-Amerika)"
L = "Nationale en regionale vraagstukken"

KAARTEN = {
    "ny": dict(page=12, slug="193a-c-new-york-bevolking", title="New York Bevolking (193A-C)",
               desc="New York Bevolking (Grote Bosatlas 56e editie, kaartblad 193A-C). Drie kaarten: A. New York, "
                    "verspreiding van bevolkingsgroepen (1: 600.000), met de counties (o.a. Kings County, Queens County, "
                    "Bronx County, Richmond County) en de etnische samenstelling van de bevolking: wit (75% of meer), "
                    "overwegend wit (50-75%), zwart (75% of meer), overwegend zwart (50-75%), overwegend Aziatisch "
                    "(50-75%), gemengd (geen enkele groep 50% of meer), grote witte / zwarte / Aziatische minderheid "
                    "(25% of meer); zwart = 'mensen met voorouders uit sub-sahara Afrika'. B. New York, Hispanic "
                    "bevolking (percentage per wijk). C. New York (1: 300.000): zakencentrum, overig kantoor- en "
                    "winkelgebied, woongebied, industrie- en verkeersterrein, luchthaven, park/bos, niet-stedelijk "
                    "gebied. De kaarten tonen dat bevolkingsgroepen sterk geconcentreerd en gescheiden van elkaar wonen."),
    "ne": dict(page=6, rotate=90, slug="noord-europa", title="Noord-Europa",
               desc="Noord-Europa (Grote Bosatlas 56e editie, kaartblad 94), schaal 1: 17.500.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen, spoorlijnen en grenzen. De kaart "
                    "toont het Scandinavisch Hoogland langs de grens van Noorwegen en Zweden, het lager gelegen land "
                    "richting de Botnische Golf, en de ligging van Kiruna, Luleå en Narvik."),
    "kz": dict(page=10, slug="aarde-klimaatgebieden-en-zeestromen", title="Aarde Klimaatgebieden en zeestromen",
               desc="Aarde Klimaatgebieden en zeestromen (Grote Bosatlas 56e editie, kaartblad 230), schaal 1: "
                    "90.000.000. Wereldkaart met de klimaatgebieden volgens Köppen en de warme en koude zeestromen. De "
                    "kaart toont de warme Noord-Atlantische Stroom langs de kust van Noorwegen."),
    "ee": dict(page=11, rotate=90, slug="80a-f-europa-economie", title="Europa Economie (80A t/m 80F)",
               desc="Europa Economie (Grote Bosatlas 56e editie, kaartblad 80A t/m 80F). Zes kaarten van Europa per "
                    "regio of per land: A. landbouw, B. industrie en C. diensten (percentage van de beroepsbevolking "
                    "per sector, 2014), D. bruto binnenlands product per inwoner gecorrigeerd naar koopkracht (EU = 100, "
                    "2013), E. werkloosheid (2014) en F. arbeidsparticipatie vrouwen (2014). De kaarten tonen de "
                    "economische kenmerken van Noord-Scandinavië (Lapland) in vergelijking met de rest van Europa."),
    "pt": dict(page=9, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Grote Bosatlas 56e editie, kaartblad 224), schaal 1: 90.000.000. "
                    "Wereldkaart met de lithosfeerplaten, de soorten plaatgrenzen, de bewegingsrichting van de platen "
                    "en de ouderdom van de oceanische aardkorst. De kaart toont de Indische plaat die naar het noorden "
                    "beweegt tegen de Euraziatische plaat, en dat de oceaanbodem jonger is naarmate hij dichter bij een "
                    "mid-oceanische rug ligt."),
    "zan": dict(page=4, rotate=90, slug="zuid-amerika-natuurkundig", title="Zuid-Amerika Natuurkundig",
                desc="Zuid-Amerika Natuurkundig (Grote Bosatlas 56e editie, kaartblad 202). Natuurkundige kaart met "
                     "hoogte- en dieptekleuren, rivieren, gebergten, plaatsen en grenzen. De kaart toont het "
                     "Andesgebergte, het Amazonelaagland met de rivieren Ucayali, Marañon en Amazone, het hoogland van "
                     "Bolivia en de Pan-American Highway."),
    "zas": dict(page=5, rotate=90, slug="zuid-amerika-staatkundig", title="Zuid-Amerika Staatkundig",
                desc="Zuid-Amerika Staatkundig (Grote Bosatlas 56e editie, kaartblad 203), schaal 1: 25.000.000. "
                     "Staatkundige kaart met landen, hoofdsteden, grote steden, wegen en spoorwegen. De kaart toont de "
                     "landen in het westen van Zuid-Amerika (Colombia, Ecuador, Peru, Bolivia, Chili) en de "
                     "verbindingen over land vanuit Venezuela."),
    "zn": dict(page=8, slug="zuid-nederland", title="Zuid-Nederland",
               desc="Zuid-Nederland (Grote Bosatlas 56e editie, kaartblad 22/23), schaal 1: 700.000. Kaart met "
                    "bodemgebruik, plaatsen, wegen, dammen en waterkeringen. De kaart toont het Grevelingenmeer achter "
                    "de gesloten Brouwersdam en de Oosterschelde achter de open Oosterscheldekering, waar het getij "
                    "nog in en uit stroomt."),
}

EX = {
"De marathon van New York": {
 "labels": {"b1": "bron 1: de route van de New York City Marathon door de vijf stadsdelen",
            "b2": "bron 2: finish van de New York City Marathon"},
 "text": {"b1": "bron 1\nDe route van de New York City Marathon door de vijf stadsdelen\n"
                "De New York City Marathon is een jaarlijks terugkerend hardloopevenement in New York. Elk jaar doen "
                "ruim 55.000 deelnemers uit meer dan 100 landen mee. Elke deelnemer die de finish bereikt, heeft "
                "42,195 kilometer afgelegd. De eerste New York City Marathon werd in 1970 georganiseerd. Om het "
                "tweehonderdjarig bestaan van de Verenigde Staten in 1976 te vieren, werd een route door alle vijf de "
                "stadsdelen van New York uitgestippeld. Sindsdien is de route niet meer gewijzigd.\n"
                "Kaartje van de route van START op Staten Island via Brooklyn, Queens, Manhattan en The Bronx naar de "
                "FINISH in Central Park.\n"
                "De vijf stadsdelen van New York\nKaart met legenda: 1 Manhattan (New York County), 2 Brooklyn (Kings "
                "County), 3 Queens, 4 The Bronx, 5 Staten Island (Richmond County)."},
 "note": {"b1": "⚠️ CONTROLEREN: in de PDF staat boven deze bron geen kop \"bron 1\"; op basis van \"Bij deze opgave "
                "horen de bronnen 1 en 2\" en de inhoud als bron 1 behandeld."},
 "desc": {"b2": "Foto van de finish van de marathon in Central Park, Manhattan, met hardlopers en wolkenkrabbers op de "
                "achtergrond."},
 "q": {
  1: ([S], ["kosmopolitisch", "wereldstad", "stereotypen", "beeldvorming", "Manhattan"],
      "Aangeven waarom de marathon kosmopolitisch is en waarom de finish in Manhattan het stereotiepe beeld van New York versterkt."),
  2: ([S], ["etnische samenstelling", "stadsdelen", "secundaire sector", "kaart lezen", "New York"],
      "Vijf uitspraken over etnische samenstelling, economie en ligging koppelen aan de stadsdelen van New York."),
  3: ([S], ["ruimtelijke segregatie", "schaalniveaus", "etniciteit", "wereldstad", "redeneren"],
      "Beredeneren dat er in New York op verschillende schaalniveaus ruimtelijke segregatie is."),
  4: ([S], ["wereldsteden", "dimensies", "mondiale functie", "Los Angeles", "Washington DC"],
      "Aangeven vanuit welke dimensies New York, Los Angeles en Washington DC een wereldstad zijn."),
 },
 "kaarten": [("ny", [2, 3])]},
"Het leefgebied van de Sami": {
 "labels": {"b3": "bron 3: leefgebied van de Sami",
            "b4a": "bron 4a: rendieren van de Sami in de herfst, Zweden",
            "b4b": "bron 4b: hondensledetocht in de winter, Zweden",
            "b5": "bron 5: ijzerertsmijn van Kiruna",
            "b6": "bron 6: zeldzame aardmetalen in het leefgebied van de Sami"},
 "desc": {"b3": "Kaart 'Aan de Sami toegekende weidegronden' van Noorwegen, Zweden en Finland. Legenda: weidegronden "
                "lente / herfst, weidegronden zomer, weidegronden winter, weidegronden heel het jaar, Zweedse "
                "graasrechten in Noorwegen, grens leefgebied Sami.",
          "b4a": "Foto van een kudde rendieren op de toendra in de herfst.",
          "b4b": "Foto van toeristen op een hondenslee in een besneeuwd landschap.",
          "b5": "Kaartje 'Spoorlijn Narvik Kiruna Luleå' (Noorse Zee, Botnische Golf, Noorwegen, Zweden, Finland). "
                "Dwarsdoorsnede 'Winning van de Kiruna-ertsen' met de ijzerertsverwerkingsfabriek, het schuin "
                "aflopende ertslichaam, de mijnbouwschacht, de spoorlijn naar Narvik, het oude transportband op 1045 m "
                "en de nieuwe transportband op 1365 m diepte.",
          "b6": "Schema 'Ontstaan van winbare zeldzame aardmetalen' in vier fasen. Legenda: bodem, deels verweerd, "
                "volledig verweerd, onverweerd moedergesteente, zeldzame aardmetalen."},
 "q": {
  5: ([S], ["traditionele levenswijze", "rendierhouderij", "weidegronden", "kaart lezen", "Sami"],
      "Een aanwijzing uit de kaart geven dat bij het toekennen van weidegronden rekening is gehouden met de levenswijze van de Sami."),
  6: ([A], ["klimaatfactor", "hoogteligging", "sneeuwbedekking", "zomer- en winterweidegronden", "reliëf"],
      "Met een klimaatfactor aantonen waarom onderscheid is gemaakt tussen zomer- en winterweidegronden."),
  7: ([A], ["toendra", "landdegradatie", "permafrost", "toerisme", "oorzaak-gevolgrelatie"],
      "Uitleggen waardoor de toendra juist in de zomer gevoelig is voor landdegradatie."),
  8: ([A], ["gesteentecyclus", "stollingsgesteente", "opheffing", "erosie", "endogene en exogene processen"],
      "Aangeven door welk proces het ijzererts ontstond en door welke processen het aan het aardoppervlak kwam."),
  9: ([A], ["warme zeestroom", "Noord-Atlantische Stroom", "ijsvrije haven", "klimaat", "oorzaak-gevolgrelatie"],
      "Uitleggen waardoor vanuit Noorse havens het hele jaar ijzererts getransporteerd kan worden."),
  10: ([A], ["chemische verwering", "tropisch klimaat", "zeldzame aardmetalen", "klimaatverandering", "schema lezen"],
       "In twee stappen aantonen met de vorming van zeldzame aardmetalen dat Lapland ooit een ander klimaat had."),
  11: ([S], ["centrum-periferie", "dienstensector", "bevolkingsdichtheid", "perifeer gebied", "kaart lezen"],
       "Een economisch centrumkenmerk en een demografisch periferiekenmerk van Lapland geven."),
  12: ([S], ["concurrentie om de ruimte", "actoren", "belangen", "dimensies", "schaalniveaus"],
       "Met de bronnen aantonen dat er in Lapland concurrentie om de ruimte is tussen actoren op verschillende schaalniveaus."),
 },
 "kaarten": [("ne", [6, 9, 11]), ("kz", [9]), ("ee", [11])]},
"De Indische plaat": {
 "labels": {"b7": "bron 7: plaatgrenzen nabij Zuid-Azië",
            "b8": "bron 8: beweging van de Indische plaat",
            "b9": "bron 9: de Mount Everest",
            "b10": "bron 10: dwarsdoorsnede van de Mount Everest en omgeving"},
 "desc": {"b7": "Satellietkaart van Zuid-Azië en de Indische Oceaan met plaatgrenzen en de locaties a, b en c. Legenda "
                "plaatgrenzen: divergent, transform, convergent, onbekend.",
          "b8": "Kaart van de verschuiving van India van 70 miljoen jaar geleden tot nu: posities 70, 55, 38 en 10 "
                "miljoen jaar geleden, de evenaar, de Himalaya en de Indische plaat.",
          "b9": "Foto van de Mount Everest met een schematische doorsnede van Mount Everest, Changtse en Changzheng.",
          "b10": "Dwarsdoorsnede (zuid-noord) van Lhotse-Nuptse, Mount Everest, Changtse en Changzheng, hoogte in km. "
                 "Legenda: kalksteen, Yellow Band (marmer), schisten (metamorf gesteente), migmatiet (metamorf "
                 "gesteente), graniet, gneis (metamorf gesteente)."},
 "q": {
  13: ([A], ["ouderdom oceaanbodem", "mid-oceanische rug", "divergentie", "plaatgrenzen", "kaart lezen"],
       "Drie locaties in de Indische Oceaan op volgorde van ouderdom van de aardkorst zetten."),
  14: ([A], ["slab pull", "Indische plaat", "continentale botsing", "subductie", "plaatbeweging"],
       "De kracht achter de snelle beweging van de Indische plaat en de oorzaak van de vertraging aangeven."),
  15: ([A], ["kalksteen", "marmer", "metamorfose", "afzettingsmilieu", "gesteentecyclus"],
       "In drie stappen het ontstaan van marmer beschrijven, beginnend bij het afzettingsmilieu van kalksteen."),
  16: ([A], ["dwarsdoorsnede lezen", "gesteentelagen", "erosie", "Yellow Band", "oorzaak-gevolgrelatie"],
       "Uitleggen waardoor de Yellow Band op sommige toppen wel en op de Lhotse-Nuptse niet zichtbaar is."),
 },
 "kaarten": [("pt", [13, 14])]},
"Fysische geografie van Peru": {
 "labels": {"b11": "bron 11: natuurkundige overzichtskaart Peru",
            "b12": "bron 12: klimaatdiagrammen van vier plaatsen uit bron 11",
            "b13": "bron 13: Zuid-Amerika, temperatuur en neerslag",
            "b14": "bron 14: het Pacaya-Samiria-reservaat"},
 "desc": {"b11": "Natuurkundige kaart van Peru met hoogtekleuren, de Grote Oceaan, rivieren en plaatsen (o.a. "
                 "Iquitos, Trujillo, Cusco, Arequipa) en de ligging van het Pacaya-Samiria-reservaat.",
          "b12": "Vier klimaatdiagrammen (a, b, c, d) met maandneerslag (staafjes, mm) en maandtemperatuur (lijn, °C).",
          "b13": "Twee kaarten van Zuid-Amerika (in januari en in juli) met neerslag en temperatuur.",
          "b14": "Satellietbeeld van de meanderende rivieren Marañon en Ucayali in een groen laagland."},
 "q": {
  17: ([G], ["klimaatdiagram lezen", "hoogteligging", "Andes", "kustwoestijn", "tropisch regenwoudklimaat"],
       "Vier Peruaanse steden aan het juiste klimaatdiagram koppelen."),
  18: ([G, A], ["voorlandbekken", "fossiele brandstoffen", "sedimentatie", "plooiingsgebergte", "Andes"],
       "In drie stappen het ontstaan van fossiele energiebronnen in het voorlandbekken van Peru beschrijven."),
  19: ([G, A], ["bovenloop en benedenloop", "meanders", "schaalniveau", "Amazone", "rivierstelsel"],
       "Een benedenloopkenmerk van de Ucayali geven en een argument waarom die ook tot de bovenloop kan horen."),
  20: ([G, A], ["El Niño", "passaatwinden", "neerslag", "Amazonegebied", "oorzaak-gevolgrelatie"],
       "Uitleggen waardoor er tijdens El Niño minder neerslag valt in het Pacaya-Samiria-reservaat."),
 },
 "kaarten": [("zan", [19])]},
"Migratie vanuit Venezuela": {
 "labels": {"b15": "bron 15: miljoenen Venezolanen gaan naar het buitenland",
            "b16": "bron 16: Venezolanen in Latijns-Amerika (mei 2022)"},
 "desc": {"b16": "Kaart van Latijns-Amerika met het aantal Venezolanen per land (mei 2022). Legenda aantal "
                 "Venezolanen: 1.000.000 en meer, 400.000 - 1.000.000, 100.000 - 400.000, 100.000 en minder, geen "
                 "gegevens."},
 "q": {
  21: ([G], ["neoliberalisme", "socialisme", "handelsbalans", "Gini-coëfficiënt", "begrippen toepassen"],
       "Vier zinnen uit een tekst over Venezuela koppelen aan het juiste begrip."),
  22: ([G], ["emigratie", "politieke dimensie", "economische dimensie", "remittances", "Venezuela"],
       "Een politieke en een economische reden geven waarom de Venezolaanse regering weinig deed tegen emigratie."),
  23: ([G], ["migratie", "pullfactoren", "taal", "bereikbaarheid", "Pan-American Highway"],
       "Redenen geven waarom veel Venezolanen naar het westen van Zuid-Amerika migreerden en waarom Bolivia een uitzondering is."),
  24: ([G, S], ["selectieve migratie", "hoogopgeleiden", "migratiekosten", "Spanje"],
       "Aangeven waarom de migratie van Venezolanen naar Spanje selectief is."),
 },
 "kaarten": [("zas", [23]), ("zan", [23])]},
"Bebouwing aan de Nederlandse kust": {
 "labels": {"b17": "bron 17: bebouwing op het strand",
            "b18": "bron 18: het westelijk deel van Schouwen-Duiveland"},
 "desc": {"b17": "Foto van een rij strandhuisjes op het strand aan de voet van de duinen.",
          "b18": "Kaart van het westelijk deel van Schouwen-Duiveland met Brouwersdam, Scharendijke, Renesse, "
                 "Burgh-Haamstede, Roggenplaat, Zierikzee en de Oosterscheldekering. Legenda: natuur, bebouwing, "
                 "duinen, strand, agrarisch gebied, zandplaat, kwelder / schor, wegen. Schaal 0 - 1,5 - 3 km."},
 "q": {
  25: ([L], ["basiskustlijn", "zandsuppletie", "dynamisch kustbeheer", "Rijkswaterstaat", "kustverdediging"],
       "De maatregel geven die Rijkswaterstaat neemt als de kustlijn landinwaarts verschuift."),
  26: ([L], ["duinvorming", "zandtransport", "waterkering", "strandbebouwing", "oorzaak-gevolgrelatie"],
       "Uitleggen hoe bebouwing op het strand de waterkerende functie van de duinen kan bedreigen."),
  27: ([L], ["zeestromen", "getijdenstroom", "strandveiligheid", "kustprocessen", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom strandtoerisme ten noorden van Renesse veiliger is dan ten westen van Burgh-Haamstede."),
  28: ([L], ["zandplaten", "getijdewerking", "sedimentatie", "Oosterscheldekering", "Deltawerken"],
       "In drie stappen beschrijven waardoor in de Oosterschelde nog wel nieuwe zandplaten ontstaan."),
 },
 "kaarten": [("zn", [28])]},
"De stad als gezonde leefomgeving": {
 "labels": {"b19": "bron 19: levensverwachting in Utrecht",
            "b20": "bron 20: de grens tussen Overvecht-Zuid (wijk Overvecht) en Tuindorp (wijk Noordoost)",
            "b21": "bron 21: de stad als gezonde leefomgeving",
            "b22": "bron 22: samenwerken aan een gezonde leefomgeving (VNG)"},
 "desc": {"b19": "Kaart 'Levensverwachting per wijk in Utrecht, 2022': Vleuten-De Meern 83,3; Leidsche Rijn 80,7; "
                 "West 82,2; Noordwest 80,3; Overvecht 78,6; Noordoost 83,7; Binnenstad 82,3; Oost 81,8; Zuidwest "
                 "78,9; Zuid 82,9.",
          "b20": "Luchtfoto van de spoorlijn als grens tussen de hoogbouw van Overvecht-Zuid en de laagbouw van "
                 "Tuindorp.",
          "b21": "Infographic 'De stad als gezonde leefomgeving - Gezondheidswinst door beschermen én bevorderen' met "
                 "de doelen beschermen (milieunormen) en bevorderen (bewegen, ontspannen, ontmoeten).",
          "b22": "Illustratie van een wijk met genummerde maatregelen in de leefomgeving: 1 verkeersveiligheid; 2 brede "
                 "en veilige (snel)fiets- en voetpaden; 3 oriëntatie vanuit woning op de straat (veilige "
                 "leefomgeving); 4 toegankelijke ontmoetingsplekken (buurthuis, publieke bankjes); 5 kwalitatief "
                 "hoogwaardig groen met wateropvang; 6 bouwen met CO₂ absorberend materiaal; 7 ruimte voor sport en "
                 "spel (speeltuin/beweegplein); 8 bescherming tegen schadelijke verkeerseffecten (geluid, lucht, geur); "
                 "9 rookvrije woonomgeving (inclusief haardvuur); 10 faciliteren en stimuleren elektrisch vervoer; 11 "
                 "gezond binnenmilieu in woningen en schoolgebouwen; 12 schone en veilige leefomgeving; 13 openbare "
                 "ruimte die uitnodigt om te lopen; 14 nabijheid van voorzieningen; 15 voorzieningen op begane grond; "
                 "16 beweegvriendelijke openbare ruimte en toegankelijke gebouwen; 17 groene daken; 18 rustige "
                 "verblijfplek bij de woning; 19 volksmoestuin/stadslandbouw; 20 gezonde schoolomgeving; 21 lokale "
                 "(digitale) steunpunten; 22 stimuleren en faciliteren maatschappelijke initiatieven; 23 goed "
                 "bereikbare OV-voorzieningen; 24 fruitbomen langs de straat; 25 monitoring indicatoren gezonde "
                 "leefomgeving."},
 "q": {
  29: ([L], ["levensverwachting", "sociaaleconomische status", "wijkverschillen", "economische dimensie", "leefbaarheid"],
       "Vanuit de economische dimensie beredeneren waarom de levensverwachting tussen wijken sterk kan verschillen."),
  30: ([L], ["sociale cohesie", "leefbaarheid", "ontmoetingsplekken", "overlast", "stadslandbouw"],
       "Aangeven waarom speelplekken en stadslandbouw de sociale cohesie versterken maar ook de leefbaarheid kunnen bedreigen."),
  31: ([L], ["klimaatadaptatie", "hittestress", "wateropvang", "groene daken", "stedelijk groen"],
       "Twee manieren geven waarop groen in de stad de gevolgen van klimaatverandering beperkt."),
  32: ([L], ["energietransitie", "windturbines", "zonneparken", "ruimtelijke inrichting", "landelijk gebied"],
       "Een gevolg van de energietransitie voor de ruimtelijke inrichting van landelijke gebieden geven."),
  33: ([L], ["herstructurering", "schaalniveau", "ruimtelijke analyse", "gemengde wijken", "gezondheid"],
       "Beredeneren waarom ruimtelijke analyses in geherstructureerde wijken beter op een ander schaalniveau kunnen."),
 }},
}
