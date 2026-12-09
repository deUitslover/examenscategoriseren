# Annotaties (STAP 1B, 3-4) voor HAVO-AK-21-II-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/HAVO-AK-21-II-O.pdf havo-aardrijkskunde-2021-ii --tail 25@392
#   (--tail 25@392: de antwoordtabel onder vraag 25 hoort bij vraag 25)
#   python3 tools/ak_emit.py output/havo-aardrijkskunde-2021-ii tools/annotations/havo-aardrijkskunde-2021-ii.py
SOURCE = "HAVO Aardrijkskunde 2021-II"
KPDF = "pdfs/HAVO-AK-21-II-K.pdf"

W = "Samenhangen en verschillen in de wereld"
A = "Samenhangen en verschillen op aarde"
G = "Gebiedskenmerken"
L = "Nationale en regionale vraagstukken"

# page = 0-based index in the -K.pdf; rotate=90: map printed sideways on the sheet
KAARTEN = {
    "af": dict(page=4, rotate=90, slug="afrika", title="Afrika",
               desc="Afrika (Alcarta 1e editie, kaartblad 130), schaal 1: 36.000.000, staatkundige overzichtskaart met landen, hoofdsteden, "
                    "plaatsen, rivieren, verkeer en grenzen. De kaart toont o.a. de ligging van Botswana in zuidelijk Afrika, "
                    "zonder kust, tussen Zuid-Afrika, Namibië, Zambia en Zimbabwe."),
    "we": dict(page=11, slug="wereld-economie", title="Wereld Economie",
               desc="Wereld Economie (Grote Bosatlas 55e editie, kaartblad 259), vier wereldkaarten, schaal 1: 200.000.000: "
                    "bruto nationaal product, politieke en economische risico's, eenzijdig afhankelijk: uitvoer naar product, "
                    "en eenzijdig afhankelijk: uitvoer naar bestemming. De kaarten tonen o.a. welke landen voor hun export "
                    "sterk afhankelijk zijn van één product of één afnemend land."),
    "kol": dict(page=10, slug="wereld-kolonien-in-1914", title="Wereld Koloniën in 1914",
                desc="Wereld Koloniën in 1914 (Alcarta 1e editie, kaartblad 254A), schaal 1: 160.000.000. Legenda o.a.: "
                     "Britse Rijk (moederland, koloniën, dominions), koloniën en invloedssferen van andere koloniale "
                     "mogendheden (o.a. Frankrijk, Duitsland, Nederland, Portugal, België, Spanje, Italië, Verenigde Staten, "
                     "Japan, Rusland) en onafhankelijke landen. De kaart toont welke gebieden in 1914 koloniën waren van "
                     "welke Europese landen, zoals de Britse koloniën in zuidelijk Afrika en India."),
    "kl": dict(page=9, slug="aarde-klimaat", title="Aarde Klimaat",
               desc="Aarde Klimaat (Grote Bosatlas 55e editie, kaartblad 240A-D), schaal 1: 200.000.000. Vier kaarten: "
                    "temperatuur en neerslag in januari en in juli (neerslag in mm, isothermen) en luchtdruk en winden in januari "
                    "en in juli. Legenda luchtdruk en winden: gebied met hoge luchtdruk, gebied met lage luchtdruk, isobaar "
                    "(hPa), bestendige wind, veranderlijke wind, plaatselijke wind, gebied met veelvuldig optredende windstilte "
                    "(stiltegordel). De kaarten tonen o.a. de ligging van de luchtdrukgebieden, de passaten en de verschuiving "
                    "van de luchtdrukgebieden tussen januari en juli."),
    "sc": dict(page=5, slug="scandinavie", title="Scandinavië",
               desc="Scandinavië (Alcarta 1e editie, kaartblad 114C), schaal 1: 7.000.000. Natuurkundige overzichtskaart met "
                    "hoogte- en dieptekleuren, gletsjers, rivieren, meren, plaatsen, verkeer en grenzen. De kaart toont o.a. "
                    "het Skandinavisch Hoogland langs de grens van Noorwegen en Zweden en de ligging van Jokkmokk ten noorden "
                    "van de poolcirkel."),
    "br": dict(page=6, slug="brazilie", title="Brazilië",
               desc="Brazilië (Grote Bosatlas 55e editie, kaartblad 228), schaal 1: 20.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, stuwdammen en stuwmeren, deelstaten, "
                    "plaatsen, wegen, nationale parken en grenzen. De kaart toont o.a. het Amazonebekken, het Hoogland van "
                    "Brazilië en het droge noordoosten (caatinga)."),
    "nn": dict(page=8, slug="noord-nederland", title="Noord-Nederland",
               desc="Noord-Nederland (Grote Bosatlas 55e editie, kaartblad 20/21), schaal 1: 600.000. Topografische kaart "
                    "met bodemgebruik (o.a. akkerbouw, grasland, bos, woongebied, bedrijventerrein), wegen, spoorwegen, "
                    "kanalen, provincie- en gemeentegrenzen en plaatsen. De kaart toont o.a. de steden Groningen en Assen, "
                    "de grens tussen de provincies Groningen en Drenthe en de spoorlijn en snelweg tussen beide steden."),
}

EX = {
"Globalisering van Nike": {
 "labels": {"b1": "bron 1: Nike Inc.",
            "b2": "bron 2: groeidoelstellingen van Nike voor 2020 (opgesteld in 2015)",
            "b3": "bron 3: winkel met ontwerpstudio in Berlijn"},
 "desc": {"b1": "Kaart: Globalisering van Nike. Wereldkaart met de top 10 landen met de meeste arbeiders voor Nike. "
                "Legenda (arbeiders, fabrieken): 1 Vietnam 312.667, 65; 2 China 249.655, 195; 3 Indonesië 168.167, 40; "
                "4 Sri Lanka 32.224, 23; 5 Thailand 31.163, 35; 6 India 28.195, 25; 7 Brazilië 22.592, 55; "
                "8 Bangladesh 21.567, 4; 9 Mexico 18.515, 25; 10 Honduras 17.252, 10.",
          "b2": "Staafdiagram met de omzet in miljarden dollars ($) in 2015 en de doelstelling voor 2020 (geschatte waarde), "
                "met de relatieve groei 2015-2020: verkoop via winkeliers 30,6 → 50 (+63%); directe verkoop 6,6 → 16 (+142%); "
                "verkoop in Noord-Amerika 13,7 → 20 (+46%); verkoop via internet 1 → 7 (+600%); verkoop damesartikelen "
                "5,7 → 11 (+93%); verkoop in China 3,1 → 6,5 (+110%); verkoop hardloopartikelen 4,9 → 7,5 (+52%).",
          "b3": "Foto van een Nike-winkel met ontwerpstudio ('Customize with Nike') in Berlijn."},
 "q": {
  1: ([W], ["wereldsysteem", "semi-periferie", "lage lonen", "productieketen", "offshoring"],
      "Aangeven welke positie in het wereldsysteem de landen met veel Nike-arbeiders hebben en waarom de productie daar plaatsvindt."),
  2: ([W], ["uitbesteden", "onderaannemers", "arbeidsomstandigheden", "multinationale onderneming", "productieketen"],
      "Twee argumenten geven die de kritiek op het uitbesteden van productie aan onderaannemers onderbouwen."),
  3: ([W], ["globalisering", "technologische innovatie", "vrijhandel", "internetverkoop", "diagram lezen"],
      "Met een diagram voorbeelden geven van hoe Nike inspeelt op technologische innovatie en toenemende vrijhandel."),
  4: ([W], ["culturele globalisering", "individualisering", "amerikanisering", "consumptie", "redenering"],
      "Beredeneren dat zelf schoenen ontwerpen een vorm van culturele globalisering en van individualisering is."),
 }},
"Botswana in trek: migratie": {
 "labels": {"b4": "bron 4: Botswana: Afrikaanse oase van rust en welvaart",
            "b5": "bron 5: ontwikkeling in het aantal emigranten en immigranten in Botswana",
            "b6": "bron 6: ontwikkeling van het bbp per inwoner van enkele landen in het zuiden van Afrika"},
 "text": {"b5": "bron 5\nOntwikkeling in het aantal emigranten en immigranten in Botswana\n"
                "emigranten uit Botswana naar land van bestemming (1990 | 2000 | 2010 | 2017): totaal 26.037 | 26.393 | 47.041 | 80.103\n"
                "Zuid-Afrika: 18.470 | 17.332 | 35.926 | 69.160\n"
                "Zimbabwe: 2.945 | 4.012 | 3.705 | 3.286\n"
                "Verenigd Koninkrijk: 1.955 | 1.975 | 3.128 | 2.880\n"
                "Australië: 153 | 650 | 1.140 | 1.360\n"
                "Zambia: 469 | 111 | 918 | 962\n"
                "Namibië: 975 | 865 | 658 | 610\n"
                "immigranten in Botswana naar land van herkomst (1990 | 2000 | 2010 | 2017): totaal 27.510 | 57.064 | 120.912 | 166.430\n"
                "Zuid-Afrika: 5.780 | 13.860 | 28.048 | 38.607\n"
                "Zimbabwe: 4.905 | 11.763 | 23.803 | 32.764\n"
                "Zambia: 1.991 | 4.773 | 9.659 | 13.295\n"
                "India: 1.967 | 3.032 | 7.165 | 9.861\n"
                "Verenigd Koninkrijk: 3.289 | 993 | 6.220 | 8.561\n"
                "Malawi: 713 | 1.709 | 3.459 | 4.761"},
 "desc": {"b6": "Lijngrafiek van het bbp per inwoner ($) van 1980 tot 2017 voor Zuid-Afrika, Botswana, Namibië, Swaziland, "
                "Angola, Zambia, Lesotho, Zimbabwe, Mozambique en Malawi. Zuid-Afrika en Botswana hebben rond 2015 het "
                "hoogste bbp per inwoner (ruim 7.000 dollar)."},
 "kaarten": [("af", [6, 7]), ("we", [6]), ("kol", [7])],
 "q": {
  5: ([W], ["migratie", "globalisering", "communicatiemiddelen", "welvaartsgroei", "bevolkingsgroei"],
      "Twee oorzaken geven waardoor het aantal migranten wereldwijd toeneemt."),
  6: ([W], ["landlocked", "dimensies", "uitgangspositie", "economische ontwikkeling", "kaart lezen"],
      "Vanuit twee dimensies redenen geven waarom de uitgangspositie van Botswana voor economische ontwikkeling ongunstig is."),
  7: ([W], ["migratie", "vestigingsland", "kolonialisme", "afstand", "taal", "kaart lezen"],
      "Twee niet-economische redenen voor de keuze van een vestigingsland noemen met een passend land uit de migratietabel."),
  8: ([W], ["migratiesaldo", "pullfactoren", "welvaartsverschillen", "bbp per inwoner", "regionale migratie"],
      "Het land noemen waarmee Botswana een negatief migratiesaldo heeft en dit verklaren met welvaartsverschillen."),
 }},
"Hawaii, eilandenketen in het midden van de Grote Oceaan": {
 "labels": {"b7": "bron 7: de eilandenketen Hawaii",
            "b8": "bron 8: ontstaan van de eilandenketen Hawaii",
            "b9": "bron 9: het sterrenobservatorium op de top van Mauna Kea",
            "b10": "bron 10: gemiddelde jaarlijkse neerslag op Hawaii"},
 "desc": {"b7": "Kaart: Het eiland Hawaii (schaal 1 : 1.500.000) met de vulkanen Mauna Kea, Mauna Loa en Kilauea, plaatsen "
                "en wegen. Legenda: vulkanisme (schildvulkaan, krater met hoogte in meters, caldera, spleetvormig "
                "eruptiekanaal/rift, lavastroom: basalt, lavadeken), bodemgebruik (akkerbouw, suikerrietplantage, koffie, "
                "noten, weide) en vegetatie (kreupelhout, regenwoud, rotsen/woeste grond).",
          "b8": "Doorsnede (NW-ZO) van het ontstaan van de eilandenketen Hawaii met de eilanden Nihoa, Kauai, Oahu, Molokai, "
                "Maui en Hawaii, de lithosfeer, asthenosfeer en een mantelpluim onder Hawaii. Legenda: beweging van de "
                "Pacifische plaat (ca. 10 cm/jaar); moment van ontstaan van de eilanden op de hotspot (in mln. jaren "
                "geleden): 5,6 - 4,9; 3,4; 1,8; 1,3; 0,7 - 0.",
          "b9": "Foto van de sterrenobservatoria op de kale top van Mauna Kea.",
          "b10": "Kaart van de eilanden van Hawaii (Nihoa, Kauai, Oahu, Molokai, Lanai, Maui, Kahoolawe, Hawaii) met de "
                 "gemiddelde jaarlijkse neerslag. Legenda: gemiddelde jaarlijkse neerslag (in mm): 0 - 500, 500 - 1.000, "
                 "1.000 - 1.500, 1.500 - 2.000, 2.000 - 3.000, 3.000 - 4.000, 4.000 - 5.000, 5.000 en meer."},
 "kaarten": [("kl", [11])],
 "q": {
  9: ([A], ["vulkanisme", "schildvulkaan", "effusieve eruptie", "basalt", "hotspot"],
      "De drie begrippen kiezen die van toepassing zijn op het vulkanisme op Hawaii."),
  10: ([A], ["hotspot", "plaatbeweging", "Pacifische plaat", "vulkanisme", "slapende vulkaan"],
       "Beschrijven hoe de actieve vulkanen Mauna Loa en Kilauea door plaatbeweging van de hotspot af slapende vulkanen worden."),
  11: ([A], ["passaat", "stuwingsregen", "loefzijde", "neerslagpatroon", "kaart lezen"],
       "In twee stappen het ontstaan van het neerslagpatroon op Hawaii beschrijven met de passaat en stuwingsregen."),
  12: ([A], ["chemische verwering", "mechanische verwering", "temperatuur", "neerslag", "hoogteligging"],
       "De vorm van verwering op de lagere hellingen van Hawaii noemen en verklaren waarom die verschilt van die op de toppen."),
 }},
"Sarek National Park in Zweden": {
 "labels": {"b11a": "bron 11a: Sarek National Park in Zweden",
            "b11b": "bron 11b: Sarek National Park met de Rapavallei",
            "b12": "bron 12: klimaatgebieden in Europa (volgens Köppen)",
            "b13": "bron 13: klimaat Scandinavië"},
 "desc": {"b11a": "Foto van de Rapavallei: een breed dal met een vlechtende rivier tussen bergen.",
          "b11b": "Hoogtekaart van Sarek National Park met de Rapavallei, de berg Sarek (2.089 m), het meer Akkajaure en de grens "
                  "tussen Noorwegen en Zweden, met een inzetkaart van de ligging in Scandinavië. Legenda: hoogte in meters "
                  "(0 - 200, 200 - 500, 500 - 1.000, 1.000 - 1.500, hoger dan 1.500), water, gletsjers en sneeuw, grens "
                  "National Park, landsgrens.",
          "b12": "Kaart van de klimaatgebieden in Europa volgens Köppen (schaal 1 : 40.000.000) met o.a. maritieme, "
                 "boreale (Df), polaire (ET) en droge klimaten.",
          "b13": "Kaart: Klimaat Scandinavië (schaal 1 : 15.000.000) met de gemiddelde jaarlijkse neerslag in mm (minder dan "
                 "500, 500 - 750, 750 - 1000, 1000 - 1500, 1500 - 2000, 2000 - 3000, 3000 mm of meer), januari-isothermen en "
                 "juli-isothermen."},
 "kaarten": [("sc", [13, 14]), ("kl", [14])],
 "q": {
  13: ([A], ["klimaten van Köppen", "toendraklimaat", "boreaal klimaat", "geofactor", "hoogteligging", "kaart lezen"],
       "De twee klimaten in Noord-Zweden noemen, de geofactor die het verschil veroorzaakt en het klimaat van Sarek National Park."),
  14: ([A], ["neerslag", "regenschaduw", "lijzijde", "aflandige wind", "hogedrukgebied"],
       "Twee oorzaken geven waardoor in het noorden van Zweden weinig neerslag valt."),
  15: ([A], ["glaciale erosie", "gletsjers", "U-dal", "erosie"],
       "Aangeven door welke vorm van erosie de Rapavallei zo breed is geworden."),
  16: ([A], ["sedimenttransport", "smeltwater", "afvoer", "seizoenen", "oorzaak-gevolgrelatie"],
       "Uitleggen in welk seizoen de Rapa het meeste sediment afvoert."),
 }},
"Brazilië als BRIC-land": {
 "labels": {"b14": "bron 14: import, export en samenstelling van de beroepsbevolking van de BRIC-landen (2017)",
            "b15": "bron 15: top 10 landen met hoogste bnp in miljarden dollar ($), 2017"},
 "text": {"b14": "bron 14\nImport, export en samenstelling van de beroepsbevolking van de BRIC-landen (2017)\n"
                 "Tabel met de kolommen Brazilië | Rusland | India | China.\n"
                 "top 4 exportproducten: Brazilië: sojabonen, ijzer, ruwe suiker, ruwe aardolie | Rusland: ruwe aardolie, "
                 "bewerkte aardolie, gas, steenkool | India: diamanten, bewerkte aardolie, geneesmiddelen, sieraden | "
                 "China: computers, videoapparatuur, telefoons, microchips\n"
                 "top 4 exportbestemmingen: Brazilië: land X, land Y, Argentinië, Nederland | Rusland: China, Nederland, "
                 "Duitsland, Wit-Rusland | India: Verenigde Staten, VAE¹⁾, Hongkong, China | China: Verenigde Staten, "
                 "Hongkong, Japan, Duitsland\n"
                 "top 4 importproducten: Brazilië: bewerkte aardolie, voertuigonderdelen, geneesmiddelen, auto's | Rusland: "
                 "auto's, auto-onderdelen, geneesmiddelen, computers | India: ruwe aardolie, goud, diamanten, steenkool | "
                 "China: ruwe aardolie, microchips, goud, auto's\n"
                 "top 4 importlanden: Brazilië: China, Verenigde Staten, Duitsland, Argentinië | Rusland: China, Duitsland, "
                 "Wit-Rusland, Italië | India: China, Verenigde Staten, VAE¹⁾, Saudi-Arabië | China: Verenigde Staten, "
                 "Zuid-Korea, Japan, Duitsland\n"
                 "verdeling beroepsbevolking: Brazilië: primaire sector 15%, secundaire sector 22%, tertiaire sector 63% | "
                 "Rusland: 10%, 28%, 62% | India: 47%, 25%, 28% | China: 35%, 29%, 36%\n"
                 "demografie: Brazilië: 209 miljoen inwoners, vruchtbaarheidscijfer 1,73 | Rusland: 144 miljoen, 1,75 | "
                 "India: 1.339 miljoen, 2,33 | China: 1.386 miljoen, 1,62\n"
                 "noot 1 Verenigde Arabische Emiraten",
          "b15": "bron 15\nTop 10 landen met hoogste bnp in miljarden dollar ($), 2017\n"
                 "1 China 23.120\n2 Verenigde Staten van Amerika 19.360\n3 India 9.447\n4 Japan 5.405\n5 Duitsland 4.150\n"
                 "6 Rusland 4.000\n7 Indonesië 3.243\n8 Brazilië 3.219\n9 Verenigd Koninkrijk 2.880\n10 Frankrijk 2.826\n"
                 "Staafdiagram met het bnp per land."},
 "q": {
  17: ([G, W], ["BRIC-landen", "opkomende economie", "bevolkingsomvang", "economische groei", "indicatoren"],
       "Een economisch en een demografisch kenmerk noemen dat de BRIC-landen gemeenschappelijk hebben."),
  18: ([G], ["exportbestemmingen", "handelspartners", "China", "tabel lezen", "positie in de wereld"],
       "Met een tabel de twee belangrijkste exportlanden van Brazilië benoemen."),
  19: ([G, W], ["centrum-periferie", "exportproducten", "grondstoffen", "beroepsbevolking", "tabel lezen"],
       "Met een tabel een perifeer en een centrumkenmerk van Brazilië geven."),
  20: ([G], ["bnp", "economische groei", "bevolkingsgroei", "grondstoffen", "argumenteren"],
       "Beargumenteren dat Brazilië in 2040 bij de vijf landen met het hoogste bnp kan horen en een tegenargument geven."),
 }},
"Het wereldkampioenschap voetbal in Brazilië": {
 "labels": {"b16": "bron 16: de speelsteden tijdens het wereldkampioenschap voetbal in 2014",
            "b17a": "bron 17a: temperatuur en neerslag Zuid-Amerika in januari",
            "b17b": "bron 17b: temperatuur en neerslag Zuid-Amerika in juli",
            "b18": "bron 18: mascotte van het wereldkampioenschap voetbal in 2014: het driebandgordeldier"},
 "desc": {"b16": "Kaart van Brazilië met de speelsteden Manaus, Fortaleza, Natal, Recife, Salvador, Cuiabá, Brasília, "
                 "Belo Horizonte, São Paulo, Rio de Janeiro, Curitiba en Porto Alegre.",
          "b17a": "Kaart van Zuid-Amerika (schaal 1 : 60.000.000) met de neerslag in januari in mm (minder dan 25, 25 - 50, "
                  "50 - 100, 100 - 200, 200 - 300, 300 of meer) en isothermen.",
          "b17b": "Kaart van Zuid-Amerika (schaal 1 : 60.000.000) met de neerslag in juli in mm (minder dan 25, 25 - 50, "
                  "50 - 100, 100 - 200, 200 - 300, 300 of meer) en isothermen.",
          "b18": "Afbeeldingen van de mascotte, een foto van een driebandgordeldier en een kaartje van Brazilië met het "
                 "leefgebied van het driebandgordeldier in het noordoosten van Brazilië."},
 "kaarten": [("kl", [22, 23]), ("br", [24])],
 "q": {
  21: ([G], ["beeldvorming", "stereotype", "culturele dimensie", "regenwoud", "dimensie natuur"],
       "Een ander cultureel stereotype en een stereotype vanuit de dimensie natuur van Brazilië geven."),
  22: ([G, A], ["droge periode", "hogedrukgebied", "ITCZ", "dalende lucht", "oorzaak-gevolgrelatie"],
       "Het ontstaan van de droge periode in Brazilië in juni en juli uitleggen met een hogedrukgebied."),
  23: ([G], ["klimaat", "temperatuur", "winter zuidelijk halfrond", "klimaatkaart lezen", "Amazonegebied"],
       "Het gunstige klimaatkenmerk van de wk-periode noemen en de speelstad met de minst gunstige omstandigheden."),
  24: ([G], ["caatinga", "cerrado", "biodiversiteit", "landbouwontginning", "oorzaak-gevolgrelatie"],
       "Uitleggen waardoor in het leefgebied van het driebandgordeldier diersoorten met uitsterven bedreigd worden."),
 }},
"De Zuidwestelijke Delta": {
 "labels": {"b19": "bron 19: drie omschrijvingen van overheidsinstanties die zich bezighouden met integraal waterbeheer",
            "b20": "bron 20: Deltaprogramma in de Zuidwestelijke Delta",
            "b21a-21b": "bron 21a en 21b: veiligheid per dijkring en bevolking per dijkring",
            "b21c": "bron 21c: economische waarde per dijkring"},
 "desc": {"b20": "Kaart van de Zuidwestelijke Delta (schaal 1 : 650.000) met de Nieuwe Waterweg, het Haringvliet, de "
                 "Grevelingen, het Volkerak, de Oosterschelde, het Veerse Meer en de Westerschelde. Legenda: projecten "
                 "(Hoogwaterbeschermingsprogramma, Tweede Hoogwaterbeschermingsprogramma, Programma Herstel "
                 "steenbekledingen en Vooroeverbestortingen), gerealiseerd, dijk; o.a. Dijkversterking Spui-Oost. "
                 "Stand van zaken op 1 januari 2017.",
          "b21a-21b": "Twee kaarten van Nederland per dijkring (schaal 1 : 4.000.000). 21a Veiligheid per dijkring: kans op "
                      "overstroming per jaar (1 op 10.000, 1 op 4.000, 1 op 2.000, 1 op 1.250), hoge grond. 21b Bevolking per "
                      "dijkring: aantal inwoners per ha (0 - 5, 5 - 10, 10 - 20, 20 - 30, 30 of meer), hoge grond.",
          "b21c": "Kaart van Nederland per dijkring (schaal 1 : 4.000.000): waarde per dijkringgebied in 1000 euro per hectare "
                  "(minder dan 150, 150 - 300, 300 - 450, 450 - 600, 600 of meer), hoge grond."},
 "q": {
  25: ([L], ["Rijkswaterstaat", "Tweede Deltacommissie", "waterschappen", "schaalniveau", "waterbeheer"],
       "Omschrijvingen koppelen aan Rijkswaterstaat, de Tweede Deltacommissie en het waterschap en hun hoogste schaalniveau."),
  26: ([L], ["noordwesterstorm", "stormvloed", "opstuwing", "waterstand", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom bij langdurige noordwesterstormen de waterstand in Haringvliet, Grevelingen en Volkerak stijgt."),
  27: ([L], ["Westerschelde", "open zeearm", "waterkering", "Deltaprogramma", "integraal waterbeheer"],
       "Aangeven waarom juist langs de Westerschelde veel waterveiligheidsprojecten nodig zijn."),
  28: ([L], ["overstromingskans", "dijkringen", "risicobenadering", "economische waarde", "argumenten voor en tegen"],
       "De overstromingskansen van de Zuidwestelijke Delta en de Randstad geven en het verschil beargumenteren."),
 }},
"Transities in de gemeente Groningen": {
 "labels": {"b22": "bron 22: het Zernike Science Park, energietransitie in de gemeente Groningen",
            "b23": "bron 23: doorfietsroutenetwerk Groningen-Assen"},
 "desc": {"b22": "Foto van gebouwen op het Zernike Science Park.",
          "b23": "Kaart van het doorfietsroutenetwerk tussen Groningen en Assen met o.a. Winsum, Bedum, Zuidhorn, Ten Boer, "
                 "Tolbert, Leek, Harkstede, Roden, Eelde-Paterswolde, Groningen Airport Eelde, Hoogezand-Sappemeer, "
                 "Zuidlaren, Vries, Norg, Veenhuizen, Rolde, Smilde en Beilen. Legenda: spoorlijn, doorfietsroute, "
                 "geplande doorfietsroute, bebouwing, water, station, dorp/stad, luchthaven; fietssnelweg tussen Groningen "
                 "en Assen."},
 "kaarten": [("nn", [32])],
 "q": {
  29: ([L], ["smart city", "duurzame stad", "energietransitie", "slimme energienetwerken", "fietsbeleid"],
       "Met bronnen een voorbeeld geven waaruit blijkt dat Groningen een smart city en een sustainable city wil worden."),
  30: ([L], ["clustering", "science park", "kenniseconomie", "energietransitie", "agglomeratievoordelen"],
       "Aangeven waarom de clustering van bedrijven en onderzoeksinstellingen op het Zernike Science Park gunstig is."),
  31: ([L], ["verzorgingsgebied", "reikwijdte", "bereikbaarheid", "fietsroutes", "voorzieningen"],
       "Beredeneren dat de verzorgingsgebieden van voorzieningen in Groningen groter worden door doorfietsroutes."),
  32: ([L], ["politieke dimensie", "bestuurlijke samenwerking", "fietssnelweg", "forensen", "ruimtelijke ordening"],
       "Een politieke reden geven waarom de aanleg van de fietssnelweg Groningen-Assen lang duurt en waarom die minder prioriteit heeft."),
 }},
}
