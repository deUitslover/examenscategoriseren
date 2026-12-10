# Annotaties (STAP 1B, 3-4) voor HAVO-AK-25-I-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/HAVO-AK-25-I-O.pdf havo-aardrijkskunde-2025-i \
#       --tail 22@290 --ctx '9@>504' --ctx '34@>516'
#   python3 tools/ak_emit.py output/havo-aardrijkskunde-2025-i tools/annotations/havo-aardrijkskunde-2025-i.py
# --tail 22@290: de antwoordtabel onder vraag 22 hoort bij vraag 22 (niet bij de inleiding van 23).
# --ctx 9@>504: de inleiding over druppelirrigatie in de Ningxia-vallei geldt voor vraag 9 en 10.
# --ctx 34@>516: de inleiding "De economie van Den Helder is kwetsbaar ..." geldt voor vraag 34 en 35.
SOURCE = "HAVO Aardrijkskunde 2025-I"
KPDF = "pdfs/HAVO-AK-25-I-K.pdf"

W = "Samenhangen en verschillen in de wereld"
A = "Samenhangen en verschillen op aarde"
G = "Gebiedskenmerken"
L = "Nationale en regionale vraagstukken"

# page = 0-based index in the -K.pdf
KAARTEN = {
    "lw": dict(page=11, slug="aarde-luchtdruk-en-wind", title="Aarde Luchtdruk en wind",
               desc="Aarde Luchtdruk en wind (Alcarta 2e editie, kaartblad 228/229), schaal 1: 180.000.000. Vier "
                    "wereldkaarten (januari, maart, juli, september) met de luchtdruk aan zeeniveau, hoge- en "
                    "lagedrukgebieden, overheersende windrichtingen en de ligging van de ITCZ, plus een schema van de "
                    "algemene luchtcirculatie. De kaarten tonen o.a. het subtropische hogedrukgebied boven Zuid-Europa in "
                    "juli, de westenwinden boven West-Europa en Nieuw-Zeeland en de passaatwinden boven de monding van de "
                    "Amazone."),
    "kz": dict(page=10, slug="aarde-klimaatgebieden-zeestromen", title="Aarde Klimaatgebieden / Zeestromen",
               desc="Aarde Klimaatgebieden / Zeestromen (Grote Bosatlas 56e editie, kaartblad 230), schaal 1: 90.000.000. "
                    "Wereldkaart met de klimaatgebieden volgens Köppen (A-, B-, C-, D- en E-klimaten met subtypen) en de "
                    "warme en koude zeestromen. De kaart toont o.a. de gematigde C-klimaten in West- en Zuid-Europa, de "
                    "warme Noord-Atlantische stroom voor de kust van West-Europa en het altijd natte gematigde klimaat van "
                    "Nieuw-Zeeland."),
    "oa": dict(page=4, slug="oost-azie", title="Oost-Azië",
               desc="Oost-Azië (Grote Bosatlas 56e editie, kaartblad 144/145), schaal 1: 17.500.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, gebergten, rivieren, plaatsen en grenzen. De kaart toont "
                    "o.a. de droge binnenlanden van China en de loop van de Huang He vanuit Ningxia stroomafwaarts naar de "
                    "dichtbevolkte Noord-Chinese Laagvlakte."),
    "pt": dict(page=9, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 2e editie, kaartblad 220A), schaal 1: 90.000.000. Wereldkaart met de "
                    "lithosfeerplaten, plaatgrenzen (oceanische rug, subductiezone, transformbreuk), bewegingsrichting van "
                    "de platen, hotspots, aardbevingen en vulkanen. De kaart toont o.a. de subductiezone ten oosten van "
                    "Nieuw-Zeeland tussen de Pacifische plaat en de Indisch-Australische plaat."),
    "br": dict(page=6, slug="brazilie", title="Brazilië",
               desc="Brazilië (Grote Bosatlas 56e editie, kaartblad 210), schaal 1: 20.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen, wegen en grenzen. De kaart toont "
                    "o.a. het lage, vlakke Amazonebekken en de brede, trechtervormige monding van de Amazone en de "
                    "Tocantins rond Ilha de Marajó en Belém."),
    "nr": dict(page=12, slug="nederland-relief", title="Nederland Reliëf", rotate=90,
               desc="Nederland Reliëf (Grote Bosatlas 56e editie, kaartblad 14), schaal 1: 1.200.000. Hoogtekaart van "
                    "Nederland met hoogtekleuren (van onder zeeniveau tot hoger dan 200 meter), rivieren en een "
                    "hoogteprofiel. De kaart toont o.a. de laaggelegen polders in het westen en noorden en de hoger "
                    "gelegen zandgronden met beken in het oosten en zuiden, zoals in Noord-Brabant."),
    "nn": dict(page=8, slug="noord-nederland", title="Noord-Nederland",
               desc="Noord-Nederland (Grote Bosatlas 56e editie, kaartblad 18/19), schaal 1: 600.000. Topografische kaart "
                    "met bodemgebruik (o.a. bebouwing, grasland, akkerbouw, bos, duinen, natuurgebied), wegen, "
                    "spoorwegen, vaarwegen en plaatsen. De kaart toont o.a. de ligging van Den Helder aan het Marsdiep "
                    "tegenover Texel, met de duinen en stranden langs de Noordzeekust."),
}

EX = {
"Migratie binnen en tussen macroregio's": {
 "labels": {"b1": "bron 1: migratiestromen binnen en tussen macroregio’s"},
 "desc": {"b1": "Wereldkaart 'De wereld in acht macroregio’s' met legenda: 1: Noord-Amerika, 2: Europa & Rusland, "
                "3: Latijns-Amerika, 4: Noord-Afrika & West-Azië, 5: Afrika ten zuiden van de Sahara, 6: Centraal-Azië "
                "& Zuid-Azië, 7: Oost-Azië & Zuidoost-Azië, 8: Oceanië. Daaronder een stroomdiagram 'Migratiestromen "
                "binnen en tussen de acht macroregio's (2020)' van vertrekgebied (boven) naar bestemmingsgebied "
                "(onder), waarin drie macroregio's met de letters A, B en C zijn aangegeven. Legenda: geen gegevens."},
 "q": {
  1: ([W], ["vluchtelingen", "migratiemotieven", "pushfactoren", "arbeidsmigratie", "macroregio"],
      "Het politieke motief voor migratie naar een buurland en een ander migratiemotief uit Afrika ten zuiden van de Sahara geven."),
  2: ([W], ["migratiestromen", "macroregio", "migratiesaldo", "diagram lezen"],
      "Drie macroregio's in een stroomdiagram van migratiestromen herkennen."),
  3: ([W], ["culturele diffusie", "kolonialisme", "handel", "internet", "globalisering"],
      "Twee historische oorzaken en een recente oorzaak van culturele diffusie geven."),
  4: ([W], ["arbeidsmigratie", "dimensies", "belangenconflict", "nationale identiteit", "redenering"],
      "Beredeneren dat in de discussie over arbeidsmigratie belangen uit twee dimensies botsen."),
 }},
"De geografie van de druiventeelt": {
 "labels": {"c1": "Inleiding bij vraag 9 en 10: druppelirrigatie in de Ningxia-vallei",
            "b2": "bron 2: mondiale druiventeelt",
            "b3": "bron 3: gebieden waar wijndruiven worden geteeld (wijngebieden)",
            "b4": "bron 4: de regio Ningxia in China",
            "b5": "bron 5: Chinese consumptie en productie"},
 "desc": {"b2": "Wereldkaart 'Landen met een grote druiventeelt' met per land een cirkeldiagram van de "
                "druiventeelt naar doel: consumptiedruiven, wijndruiven (incl. sappen) en druiven om te drogen (incl. "
                "rozijnen/krenten). Grote druiventeelt o.a. in Italië, Frankrijk, Spanje, Verenigde Staten, China, "
                "Turkije, Iran, Egypte, India, Chili, Argentinië, Zuid-Afrika en Australië.",
          "b3": "Wereldkaart met de wijngebieden en de 10 °C- en 20 °C-jaarisothermen, met de breedtegraden 50° N, "
                "30° N, evenaar, 30° Z en 50° Z. Legenda: wijngebied, 10 °C jaarisotherm, 20 °C jaarisotherm.",
          "b4": "Kaart van de Ningxia-vallei met hoogte in meters (1.000 - 1.500, 1.500 - 2.000, 2.000 - 3.000), het "
                "Helangebergte, de rivier de Huang He, de plaatsen Shizuishan en Yinchuan en de provinciegrens, met "
                "een kaartje van de ligging in China. Daaronder een foto 'Wijngaard in de Ningxia-vallei' met "
                "wijnranken voor kale bergen."},
 "q": {
  5: ([W], ["cultuurgebieden", "religie", "islam", "kaart lezen"],
      "Met een voorbeeld uit een kaart aantonen dat religie een rol speelt in de mondiale druiventeelt."),
  6: ([A], ["hogedrukgebied", "dalende lucht", "neerslag", "mediterraan klimaat", "oorzaak-gevolgrelatie"],
      "Met de overheersende luchtdruk uitleggen waarom in Zuid-Europa in de zomer weinig neerslag valt."),
  7: ([A], ["klimaten volgens Köppen", "C-klimaat", "westenwinden", "warme zeestroom", "maritiem klimaat"],
      "Het hoofdklimaat van wijngebieden noemen en aangeven waardoor West-Europa een mild klimaat heeft."),
  8: ([A], ["sedimentgesteente", "kalksteen", "graniet", "stollingsgesteente", "gesteentekringloop"],
      "De gesteentegroep van kalksteen noemen en aangeven hoe graniet ontstaat."),
  9: ([A], ["landdegradatie", "verzilting", "bodemerosie", "irrigatie", "druppelirrigatie"],
      "Aangeven welke vorm van landdegradatie op lokale schaal vermindert door druppelirrigatie."),
  10: ([A], ["irrigatie", "waterschaarste", "stroomafwaarts", "afwenteling", "schaalniveau"],
       "Beredeneren waarom druppelirrigatie in de Ningxia-vallei ook op hoger schaalniveau van belang is."),
  11: ([W], ["dimensies", "amerikanisering", "verwestersing", "bevolkingsgroei", "consumptie"],
       "Een sociaal-culturele en een demografische reden geven voor de gestegen wijnconsumptie in China."),
  12: ([W], ["centrum-periferie", "buitenlandse investeringen", "opkomst van China", "semi-periferie", "redenering"],
       "Met een voorbeeld beredeneren dat de oorspronkelijke centrum-periferieverhoudingen veranderen."),
  13: ([W], ["WTO", "wereldhandel", "handelsverdragen", "internationale veiligheid", "wederzijdse afhankelijkheid"],
       "De organisatie voor internationale handelsverdragen noemen en uitleggen hoe handel bijdraagt aan veiligheid."),
 },
 "links": {10: ["c1", "b4"]},
 "kaarten": [("lw", [6, 7]), ("kz", [7]), ("oa", [9])],
},
"De Taupo Vulkanische Zone in Nieuw-Zeeland": {
 "labels": {"b6": "bron 6: Taupo Vulkanische Zone",
            "b7": "bron 7: het vulkaaneiland White Island"},
 "text": {"b7": "bron 7\nHet vulkaaneiland White Island\nIn de negentiende eeuw en aan het begin van de twintigste eeuw "
                "werd op White Island zwavel gewonnen. Bij een zware uitbarsting in 1914 veranderde het uiterlijk van "
                "de vulkaan sterk en sinds die uitbarsting komt er zwavel in zee terecht. In 1930 werd de "
                "zwavelwinning gestopt. Later werd het eiland een toeristische trekpleister, maar toen bij een "
                "uitbarsting in 2019 tweeëntwintig toeristen om het leven kwamen, werd het eiland voor toeristen "
                "gesloten.\nLuchtfoto White Island\nVerlaten zwavelmijn op White Island"},
 "desc": {"b6": "Kaart van het Noordereiland van Nieuw-Zeeland met de Taupo Vulkanische Zone, de vulkanen Taupo en "
                "Ruapehu, White Island en een rij vulkanen in zee ten noordoosten van het eiland, met een kaartje van "
                "de ligging (Australië, Nieuw-Zeeland). Legenda: vulkaan, Taupo vulkaan, vulkanische zone.",
          "b7": "Luchtfoto van White Island: een vulkaaneiland met een krater die aan één kant open is naar de zee, "
                "met gele verkleuring in het zeewater. Foto van een verlaten zwavelmijn met gele zwavelafzettingen en "
                "rook."},
 "links": {15: ["b6"]},
 "q": {
  14: ([A], ["tektonische platen", "Pacifische plaat", "Indisch-Australische plaat", "convergente plaatgrens", "kaart lezen"],
       "De twee platen noemen die betrokken zijn bij het ontstaan van de Taupo Vulkanische Zone."),
  15: ([A], ["subductie", "magma", "vulkanisme", "convergente plaatgrens"],
       "In twee stappen het ontstaan van het vulkanisme in de Taupo Vulkanische Zone beschrijven."),
  16: ([A], ["westenwinden", "vulkanische as", "explosieve eruptie", "windrichting"],
       "Met de overheersende wind uitleggen waarom as op het Zuidereiland wijst op een zeer grote, explosieve uitbarsting."),
  17: ([A], ["explosieve eruptie", "grondwater", "viscositeit", "gasgehalte", "stratovulkaan"],
       "Twee oorzaken geven van het explosieve karakter van het vulkanisme op White Island."),
  18: ([A], ["krater", "neerslag", "afstroming", "gematigd zeeklimaat", "foto interpreteren"],
       "Aangeven waardoor sinds 1914 zwavel in zee komt en hoe het klimaat daaraan bijdraagt."),
 },
 "kaarten": [("pt", [14]), ("lw", [16]), ("kz", [18])],
},
"Porto Central, een nieuwe haven in Brazilië": {
 "labels": {"b8": "bron 8: Porto Central, een haven met Rotterdamse invloed in Brazilië",
            "b9": "bron 9: impressie van het toekomstige Porto Central",
            "b10": "bron 10: export van Brazilië in 2021",
            "b11": "bron 11: toekomstscenario’s voor de handel van Brazilië met andere landen"},
 "desc": {"b8": "Wereldkaart 'World Port Network Havenbedrijf Rotterdam' met de havens Port of Rotterdam / Moerdijk, "
                "Sohar, Kuala Tanjung, Pecém en Porto Central. Legenda: huidige netwerkhavens, toekomstige "
                "netwerkhavens.",
          "b9": "Luchtfoto-impressie van de toekomstige haven Porto Central aan de kust, met o.a. opslag ijzererts, "
                "overslag ijzererts, agribulk (soja, mais, kunstmest), overslag ruwe olie, overslag olieproducten, "
                "overslag vloeibaar aardgas, opslagtanks voor olie en gas, containerterminal, bevoorrading "
                "olie-/gaswinning, scheepswerf en reparatie, toekomstige terminals en industrie, gasgestookte "
                "elektriciteitscentrale, Export Processing Zone, magazijnen/verwerkingsindustrie en helikopterlandplaats. "
                "Schaal 0 - 500 - 1.000 m.",
          "b10": "Rechthoekdiagram 'Totale exportwaarde 290 miljard dollar': delfstoffen zoals ijzererts en aardolie "
                 "30,8%; landbouwproducten 18,2%; grondstoffen voor levensmiddelen 9,2%; voertuigen zoals auto's, "
                 "vrachtwagens en vliegtuigen 9,7%; diversen 8,9%; vlees en vis 6,9%; metaal 6,8%; chemische "
                 "producten 4,1%; hout- en papierpulp 3,3%; edelmetalen 2,9%.",
          "b11": "Assenkruis met vier scenario's. Verticale as: omvang van de export stijgt (boven) / omvang van de "
                 "export daalt (onder). Horizontale as: samenstelling van het exportpakket blijft gelijk (links) / "
                 "samenstelling van het exportpakket verandert (rechts). Scenario 1 linksboven, scenario 2 "
                 "rechtsboven, scenario 3 linksonder, scenario 4 rechtsonder."},
 "q": {
  19: ([G], ["vestigingsfactoren", "bereikbaarheid", "kerngebied", "zuidoost", "kaart lezen"],
       "Een argument geven voor investeren in Brazilië in plaats van Chili en een argument voor de locatie Porto Central."),
  20: ([G], ["grondstoffenexport", "biodiversiteit", "ontbossing", "mijnbouw", "redenering in stappen"],
       "In drie stappen beschrijven hoe Porto Central de biodiversiteit landinwaarts in Brazilië bedreigt."),
  21: ([G, W], ["toekomstscenario's", "exportpakket", "toegevoegde waarde", "grondstoffen", "recycling"],
       "Bij toekomstscenario's voor de handel van Brazilië redenen en ontwikkelingen geven."),
 }},
"Ilha de Marajó": {
 "labels": {"b12": "bron 12: satellietbeeld van Ilha de Marajó",
            "b13": "bron 13: drie foto’s gemaakt op de locaties aangegeven in bron 12",
            "b14": "bron 14: de Pororoca"},
 "desc": {"b12": "Satellietbeeld van Ilha de Marajó en de monding van de Amazone en de Tocantins, met Macapá, Belém en "
                 "de locaties 1, 2 en 3, en een kaartje met de ligging van het kaartfragment in Brazilië. Het water van "
                 "de rivieren is bruin gekleurd. Schaal 0 - 50 - 100 km.",
          "b13": "Drie foto's: foto a: een rivier tussen mangrovebossen met luchtwortels; foto b: dicht tropisch bos "
                 "langs een rivier; foto c: een open grasvlakte met enkele bomen en een waterbuffel, met een grote "
                 "stapelwolk.",
          "b14": "Foto 'Surfers op de Pororoca': surfers op een brede rivier met een reeks golven."},
 "q": {
  22: ([G], ["vegetatietypen", "selva", "cerrado", "mangrove", "foto interpreteren"],
       "Drie foto's koppelen aan locaties op een satellietbeeld en het vegetatietype noemen."),
  23: ([G], ["mangrove", "kusterosie", "stormvloed", "koolstofopslag"],
       "Twee andere negatieve gevolgen van het kappen van mangrovebossen geven."),
  24: ([G], ["sedimentatie", "sedimentafvoer", "satellietbeeld", "bodemerosie"],
       "Aangeven waaraan op een satellietbeeld te zien is dat de Amazone en de Tocantins veel sediment afvoeren."),
  25: ([G, A], ["getijden", "verhang", "trechtermonding", "passaat", "Amazone"],
       "Drie oorzaken geven waardoor de vloedstroom ver landinwaarts in de Amazone en de Tocantins reikt."),
 },
 "kaarten": [("br", [25]), ("lw", [25])],
},
"Droogtebestrijding in Nederland": {
 "labels": {"b15": "bron 15: ‘draaiknoppen’ droogtebestrijding",
            "b16": "bron 16: klimaatadaptieve maatregelen bij de inrichting van een gebied",
            "b17": "bron 17: waterschappen in Nederland (2024)"},
 "text": {"b15": "bron 15\n‘Draaiknoppen’ droogtebestrijding\nDroogte is een toenemend probleem in Nederland. Voor de "
                 "waterschappen en Rijkswaterstaat zijn er vier zogenaamde draaiknoppen waarmee de gevolgen van droogte "
                 "bestreden kunnen worden.\nBehalve het bestrijden van de droogte hebben de waterschappen en "
                 "Rijkswaterstaat ook nog andere (wettelijke) taken. Vijf voorbeelden van deze taken zijn:\n"
                 "a Afvalwater zuiveren.\nb De veiligheidsnorm van de Afsluitdijk vaststellen.\n"
                 "c De kwaliteit van het zwemwater controleren.\nd De stormvloedkeringen onderhouden.\n"
                 "e De waterstand in sloten regelen met gemalen en sluizen."},
 "desc": {"b15": "Blokdiagram van een landschap met zon, wolken, akkers, een rivier en bebouwing, met vier "
                 "draaiknoppen: minder verdampen, meer infiltreren, minder onttrekken en minder afvoeren.",
          "b16": "Blokdiagram van een landelijk gebied met een beek en een dorp, met de maatregelen: regenpijpen "
                 "loskoppelen van het riool, stuwen, landbouw aangepast aan hogere grondwaterstanden, "
                 "buffergebieden, meandering, beschaduwing, ruimte voor de beek en bodemverbetering.",
          "b17": "Kaart van Nederland met de 21 waterschappen. Legenda: 1 Noorderzijlvest, 2 Fryslân, 3 Hunze en Aa's, "
                 "4 Drents Overijsselse Delta, 5 Vechtstromen, 6 Vallei en Veluwe, 7 Rijn en IJssel, 8 De Stichtse "
                 "Rijnlanden, 9 Amstel, Gooi en Vecht, 10 Hollands Noorderkwartier, 11 Rijnland, 12 Delfland, "
                 "13 Schieland en Krimpenerwaard, 14 Rivierenland, 15 Hollandse Delta, 16 Scheldestromen, "
                 "17 Brabantse Delta, 18 De Dommel, 19 Aa en Maas, 20 Limburg, 21 Zuiderzeeland."},
 "q": {
  26: ([L], ["waterschappen", "Rijkswaterstaat", "waterbeheer", "taakverdeling"],
       "Bij vijf wettelijke taken aangeven of ze bij de waterschappen of bij Rijkswaterstaat horen."),
  27: ([L], ["infiltratie", "afvoer", "droogte", "klimaatadaptatie"],
       "Aangeven bij welke twee draaiknoppen voor droogtebestrijding het loskoppelen van regenpijpen past."),
  28: ([L], ["neerslagregiem", "KNMI-scenario's", "vasthouden", "waterberging", "klimaatadaptatie"],
       "In twee stappen met een voorbeeld beschrijven hoe de inrichting van het landschap rekening houdt met het veranderende neerslagregiem."),
  29: ([L], ["integraal waterbeheer", "buffergebieden", "meandering", "biodiversiteit", "klimaatadaptatie"],
       "Voor twee klimaatadaptieve maatregelen aangeven waarom ze passen bij integraal waterbeheer."),
  30: ([L], ["waterschappen", "reliëf", "beekdal", "hogere zandgronden", "kaart lezen"],
       "Met een blokdiagram en kaarten bepalen welk waterschap de klimaatadaptieve maatregelen heeft gemaakt."),
 },
 "kaarten": [("nr", [30])],
},
"Den Helder": {
 "labels": {"c1": "Inleiding bij vraag 34 en 35: de economie van Den Helder",
            "b18": "bron 18: Den Helder",
            "b19": "bron 19: Golfstroombuurt, Huisduinen en Jeruzalem"},
 "text": {"b19": "bron 19\nGolfstroombuurt, Huisduinen en Jeruzalem\n"
                 "Tabel (twee meest voorkomende bouwperioden | % hoge inkomens (2017) | % sociale huur (2018) | "
                 "leeftijd (2019)):\n"
                 "Golfstroombuurt: 1945-1959: 56,1%, na 2001: 40,0% | 9% | 57% | 65+: 30,6%, 20-64: 51,9%, 0-19: 17,5%\n"
                 "Huisduinen: 1931-1944: 27,6%, na 2001: 11,9% | 33% | 7% | 65+: 29,9%, 20-64: 50,6%, 0-19: 19,5%\n"
                 "Jeruzalem: 1945-1959: 88,2%, 1991-2000: 8,9% | 6% | 67% | 65+: 19,5%, 20-64: 56,3%, 0-19: 24,2%\n"
                 "Luchtfoto van een deel van de gemeente Den Helder"},
 "desc": {"b18": "Luchtfoto/kaart van Den Helder met het Marsdiep, de Noordzee, het IJsselmeer, het Centrum, de "
                 "Marinehaven, Fort Erfprins, Fort Dirksz Admiraal, Huisduinen, Jeruzalem, Golfstroombuurt en Nieuw Den "
                 "Helder. Schaal 0 - 500 - 1.000 m.",
          "b19": "Luchtfoto van Huisduinen, Jeruzalem en de Golfstroombuurt met op de achtergrond Texel."},
 "links": {35: ["c1", "b18", "b19"]},
 "q": {
  31: ([L], ["wederopbouwwijk", "herstructurering", "bewonerskenmerken", "buurtprofiel", "tabel lezen"],
       "Bij drie uitspraken over buurten in Den Helder aangeven of ze juist of onjuist zijn."),
  32: ([L], ["demografische krimp", "herstructurering", "segregatie", "koopwoningen"],
       "Aangeven waaruit blijkt dat rekening is gehouden met krimp en waarom de transformatie tot segregatie kan leiden."),
  33: ([L], ["drempelwaarde", "demografische krimp", "voorzieningenniveau", "leefbaarheid", "oorzaak-gevolgrelatie"],
       "Met het begrip drempelwaarde uitleggen waarom krimp een risico is voor de leefbaarheid."),
  34: ([L], ["eenzijdige economie", "werkgelegenheid", "kwetsbaarheid", "Koninklijke Marine"],
       "Aangeven waardoor de economie van Den Helder kwetsbaar is."),
  35: ([L], ["toerisme", "cultureel erfgoed", "belevingseconomie", "kaart lezen"],
       "Twee kenmerken van Den Helder geven die kunnen bijdragen aan het versterken van toerisme."),
 },
 "kaarten": [("nn", [34])],
},
}
