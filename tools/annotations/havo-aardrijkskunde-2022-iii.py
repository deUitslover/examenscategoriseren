# Annotaties (STAP 1B, 3-4) voor HAVO-AK-22-III-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/HAVO-AK-22-III-O.pdf havo-aardrijkskunde-2022-iii
#   (daarna in ...-inzoomen-op-leiden-bron24.png de voettekstlijn onder het kader wit maken
#    en de grijze onderrand van het kader doortrekken, zie PR)
#   python3 tools/ak_emit.py output/havo-aardrijkskunde-2022-iii tools/annotations/havo-aardrijkskunde-2022-iii.py
SOURCE = "HAVO Aardrijkskunde 2022-III"
KPDF = "pdfs/HAVO-AK-22-III-K.pdf"

W = "Samenhangen en verschillen in de wereld"
A = "Samenhangen en verschillen op aarde"
G = "Gebiedskenmerken"
L = "Nationale en regionale vraagstukken"

# page = 0-based index in the -K.pdf
KAARTEN = {
    "mo": dict(page=4, slug="midden-oosten-en-zuid-azie", title="Midden-Oosten en Zuid-Azië",
               desc="Midden-Oosten en Zuid-Azië (Grote Bosatlas 55e editie, kaartblad 148/149), schaal 1: 18.000.000. "
                    "Natuurkundige overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen naar inwonertal, "
                    "verkeer, olie- en gasvelden en grenzen. De kaart toont o.a. de ligging van Jedda aan de Rode Zee, vlak "
                    "bij Mekka, in het westen van Saudi-Arabië."),
    "zo": dict(page=5, slug="zuidoost-azie", title="Zuidoost-Azië",
               desc="Zuidoost-Azië (Grote Bosatlas 55e editie, kaartblad 158/159), schaal 1: 16.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen, verkeer en grenzen. De kaart toont "
                    "o.a. het reliëf van het eiland Luzon (Filipijnen), met Manilla aan de westkant en Legazpi aan de "
                    "oostkant van de gebergten."),
    "ab": dict(page=11, slug="afrika-bodemgebruik-en-natuurlijke-hulpbronnen",
               title="Afrika Bodemgebruik en natuurlijke hulpbronnen",
               desc="Afrika Bodemgebruik en natuurlijke hulpbronnen (Grote Bosatlas 55e editie, kaartblad 188A), schaal "
                    "1: 40.000.000. Kaart van Afrika met het bodemgebruik (o.a. woestijn, extensieve veeteelt, "
                    "zelfvoorzieningslandbouw, akkerbouw, bos) en natuurlijke hulpbronnen (delfstoffen). De kaart toont "
                    "o.a. de overgang van de Sahara naar de gebieden met meer begroeiing in de Sahel en het overheersende "
                    "bodemgebruik in Sudan."),
    "kz": dict(page=10, slug="aarde-klimaatgebieden-zeestromen", title="Aarde Klimaatgebieden / Zeestromen",
               desc="Aarde Klimaatgebieden / Zeestromen (Grote Bosatlas 55e editie, kaartblad 244), schaal 1: 90.000.000. "
                    "Wereldkaart met de klimaatgebieden volgens Köppen (A-, B-, C-, D- en E-klimaten met subtypen, o.a. "
                    "Af tropisch regenwoudklimaat en Aw savanneklimaat), warme en koude zeestromen en een inzetkaart over de "
                    "oceanische circulatie. De kaart toont o.a. de klimaten van de Sahel en van de cerrado en de selva in "
                    "Brazilië."),
    "zn": dict(page=9, slug="zuid-nederland", title="Zuid-Nederland",
               desc="Zuid-Nederland (Grote Bosatlas 55e editie, kaartblad 24/25), schaal 1: 600.000. Topografische kaart "
                    "met bodemgebruik (o.a. akkerbouw, grasland, bos, natuur, woongebied, industrie- of haventerrein), "
                    "rivieren en kanalen, rivieren met sluis, dijken, wegen, spoorwegen en plaatsen. De kaart toont o.a. "
                    "de Maas met de stuwen tussen Roermond en Lith, Grave, Megen en het Maas-Waalkanaal bij Nijmegen."),
    "mn": dict(page=8, slug="midden-nederland", title="Midden-Nederland",
               desc="Midden-Nederland (Grote Bosatlas 55e editie, kaartblad 22/23), schaal 1: 700.000. Topografische kaart "
                    "met bodemgebruik (o.a. akkerbouw, glastuinbouw, grasland, bos, natuur, woongebied, industrie- of "
                    "haventerrein), wegen, spoorwegen, vliegvelden en plaatsen. De kaart toont o.a. de ligging van "
                    "Leiden in de Randstad, tussen Den Haag en Amsterdam, dicht bij de kust en bij Schiphol."),
}

EX = {
"Medicijnen uit India": {
 "labels": {"b1": "bron 1: de ontwikkeling van de farmaceutische industrie in India",
            "b2": "bron 2: cartoon over het veranderde beeld in Groot-Brittannië ten opzichte van China en India"},
 "desc": {"b2": "Cartoon in twee delen. a 'Groot-Brittannië in de jaren 50': een vader zegt aan tafel tegen zijn kinderen "
                "\"Zorg dat je je bord leeg eet. Er zijn kinderen die sterven van de honger in China en India!\" "
                "b 'Groot-Brittannië tegenwoordig': een vader zegt tegen zijn kind achter de computer \"Zorg dat je je "
                "huiswerk af hebt. Er zijn kinderen aan het studeren in China en India!\""},
 "q": {
  1: ([W], ["kolonialisme", "centrum-periferie", "exploitatiekolonie", "afzetmarkt", "wereldsysteem"],
      "Beschrijven dat de vestiging van een Brits bedrijf in Brits-Indië in 1924 past bij de toenmalige centrum-periferieverhoudingen."),
  2: ([W], ["demografische transitie", "geboortecijfer", "sterftecijfer", "bevolkingsgroei", "leeftijdsopbouw"],
      "Twee demografische verschillen geven tussen Groot-Brittannië en India in de jaren 50."),
  3: ([W], ["global shift", "opkomst van China", "kenniseconomie", "semi-periferie", "cartoon interpreteren"],
      "In drie stappen beschrijven welke verandering in de verhouding tussen India en Groot-Brittannië een cartoon laat zien."),
  4: ([W], ["kolonialisme", "kennisoverdracht", "lingua franca", "farmaceutische industrie", "redenering"],
      "Beredeneren dat de koloniale relatie met Groot-Brittannië heeft bijgedragen aan de grote farmaceutische industrie van India."),
 }},
"De hoogste gebouwen ter wereld": {
 "labels": {"b3": "bron 3: de hoogste gebouwen ter wereld",
            "b4": "bron 4: de zes hoogste gebouwen ter wereld in 2017"},
 "desc": {"b3": "Staafdiagram met de hoogte (in meters, 0-1000) van de hoogste gebouwen ter wereld per jaar van bouw, 1885 "
                "tot 2018, gekleurd naar werelddeel. Legenda: Noord-Amerika, Azië en Oceanië, Europa, Zuid-Amerika, China, "
                "Midden-Oosten. Genoemde gebouwen: Home Insurance Building 55 m Chicago (1885), Singer Building 186 m New "
                "York (1908), Chrysler Building 319 m New York (1930), Empire State Building 381 m New York (1931), World "
                "Trade Center 417 m New York (1973), Willis Tower 442 m Chicago (1974), Petronas Twin Towers 452 m Kuala "
                "Lumpur (1998), Taipei 101 508 m Taipei (2004), Burj Khalifa 828 m Dubai (2010), Makkah Royal Clock Tower "
                "601 m Mekka (2012), One World Trade Center 541 m New York (2014), Jedda Tower 1000 m (2018). Tot ongeveer "
                "1990 staan vooral gebouwen in Noord-Amerika, daarna vooral in Azië, China en het Midden-Oosten.",
          "b4": "Foto's van de zes hoogste gebouwen ter wereld in 2017 met hoogteschaal (200-800 m): Burj Khalifa 828 m "
                "(Dubai), Shanghai Tower 632 m (Shanghai), Makkah Royal Clock Tower 601 m (Mekka), Ping An Center 599 m "
                "(Shenzhen), Lotte World Tower 555 m (Seoul), One WTC 541 m (New York)."},
 "kaarten": [("mo", [7])],
 "q": {
  5: ([W], ["global shift", "mondialisering", "spreidingspatroon", "diagram lezen", "centrum-periferie"],
      "Het spreidingspatroon van de hoogste gebouwen voor en na 1990 aangeven en benoemen hoe deze verschuiving heet."),
  6: ([W], ["Europa", "historische binnensteden", "grondprijzen", "prestige", "economische groei"],
      "Twee redenen geven waarom er weinig Europese steden in de lijst met hoogste gebouwen staan."),
  7: ([W], ["aardolie", "kapitaal", "centrumregio", "schaalniveaus", "kaart lezen"],
      "Aangeven waarom Saudi-Arabië op mondiale schaal en Jedda op nationale schaal een voorspelbare locatie voor het hoogste gebouw is."),
 }},
"De Filipijnse vulkaan Mayon": {
 "labels": {"b5": "bron 5: de Mayon",
            "b6": "bron 6: klimaatgrafiek van Legazpi",
            "b7": "bron 7: Zuidoost-Azië tektoniek en vulkanisme",
            "b8": "bron 8: Zuidoost-Azië klimaat"},
 "desc": {"b5": "Foto van de stad Legazpi met op de achtergrond de kegelvormige vulkaan Mayon.",
          "b6": "Klimaatgrafiek van Legazpi met temperatuur (°C, lijn, rond 26-28 °C) en neerslag (mm, staven) per maand. "
                "Het hele jaar valt veel neerslag, met de meeste neerslag in november, december en januari (tot ruim 400 "
                "mm) en de minste in april/mei.",
          "b7": "Kaart van Zuidoost-Azië met tektoniek en vulkanisme: de Euraziatische plaat, Sundaplaat, Filipijnse plaat, "
                "Carolinenplaat, Pacifische plaat, Indische plaat en Australische plaat, plaatgrenzen (o.a. "
                "subductiezones), bewegingsrichting van de platen (pijlen), actieve vulkanen, aardbevingshaarden en "
                "gebieden met hoge aardbevingsactiviteit. Schaal 1 : 28.000.000.",
          "b8": "Kaart van Zuidoost-Azië met de gemiddelde jaarlijkse neerslag (in mm), overheersende windrichtingen en "
                "klimaatgrafieken van een groot aantal plaatsen, o.a. op de Filipijnen. Schaal 1: 28.000.000."},
 "kaarten": [("zo", [11])],
 "q": {
  8: ([A], ["viscositeit", "stratovulkaan", "explosieve eruptie", "magma", "kegelvorm"],
      "Een kenmerk van het magma geven waardoor de kegelvorm van de Mayon ontstaat en het eruptietype noemen."),
  9: ([A], ["subductie", "aardbevingen", "smelten van gesteente", "vulkanisme", "convergente plaatgrens"],
      "Uitleggen waarom aardbevingen direct langs een subductiezone ontstaan en vulkanen pas verder ervan af."),
  10: ([A], ["vulkaanuitbarsting", "evacuatie", "monitoring", "risicobeheersing"],
       "Twee oorzaken geven waardoor bij de uitbarsting van de Mayon in 2018 weinig slachtoffers vielen."),
  11: ([A], ["moesson", "stuwingsregen", "loefzijde", "regenschaduw", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom in Legazpi in januari meer neerslag valt dan in Manilla."),
 }},
"Het bestrijden van landdegradatie in Sudan": {
 "labels": {"b9": "bron 9: luchtdruk en winden in januari en in juli",
            "b10": "bron 10: de groene muur",
            "b11": "bron 11: veel bewoners van de Sahel gebruiken sprokkelhout voor de voedselbereiding"},
 "desc": {"b9": "Twee wereldkaarten 'Luchtdruk en winden in januari' en 'Luchtdruk en winden in juli' met gebieden met hoge "
                "en lage luchtdruk (H en L), isobaren, bestendige en veranderlijke winden en de ligging van de ITCZ. Legenda: "
                "gebied met hoge luchtdruk, gebied met lage luchtdruk, isobaar (luchtdruk in hectopascal), bestendige wind, "
                "veranderlijke wind, plaatselijke wind, gebied met voortdurend opstijgende luchtbewegingen.",
          "b10": "Foto van nieuwe aanplant van de groene muur: een man tussen rijen jonge planten op droge grond.",
          "b11": "Foto van een groep vrouwen die bundels sprokkelhout op het hoofd dragen over een kale, droge vlakte."},
 "kaarten": [("ab", [12]), ("kz", [12])],
 "q": {
  12: ([A], ["landschapszones", "Sahel", "aride zone", "savanne", "extensieve veeteelt", "kaart lezen"],
       "Aangeven tussen welke twee landschapszones de Sahel ligt en welk bodemgebruik daar overheerst."),
  13: ([A], ["ITCZ", "lagedrukgebied", "stijgende lucht", "condensatie", "oorzaak-gevolgrelatie"],
       "Uitleggen waardoor in Khartoum van juli tot en met september neerslag valt."),
  14: ([A], ["verwoestijning", "bodemerosie", "verzilting", "irrigatie", "landdegradatie"],
       "Aangeven hoe de groene muur verwoestijning tegengaat en welke andere vorm van landdegradatie kan toenemen."),
  15: ([A], ["ontbossing", "brandhout", "duurzaam landgebruik", "zonne-energie", "redenering"],
       "Beredeneren dat zonnepanelen in dorpen in de Sahel de vegetatie kunnen beschermen."),
 }},
"Migratie in Brazilië": {
 "labels": {"b12-13": "bron 12 en 13: Brazilië stedelijke bevolking en Brazilië gezondheidszorg",
            "b14": "bron 14: Brazilië bevolkingsdichtheid",
            "b15": "bron 15: Brazilië migratie",
            "b16": "bron 16: Brazilië sociale ongelijkheid"},
 "desc": {"b12-13": "Twee kaarten van Brazilië per deelstaat naast elkaar (schaal 1 : 60.000.000). Bron 12 'Brazilië "
                    "stedelijke bevolking': percentage van de bevolking dat in steden woont (2010): minder dan 75, 75 - 80, "
                    "80 - 85, 85 - 90, 90 of meer; het hoogst in het zuidoosten. Bron 13 'Brazilië gezondheidszorg': aantal ziekenhuisbedden per "
                    "10000 inwoners (2010): minder dan 7,5, 7,5 - 9,0, 9,0 - 10,5, 10,5 - 12,0, 12,0 of meer; ook het hoogst in het zuidoosten en het "
                    "centrum-zuiden.",
          "b14": "Kaart van Brazilië per deelstaat met de bevolkingsdichtheid (inwoners per km², 0 - 5 tot 100 of meer, met "
                 "het getal per deelstaat) en de agglomeraties naar inwonertal (5 miljoen of meer, 2 - 5 miljoen, 1 - 2 "
                 "miljoen). Schaal 1:40.000.000.",
          "b15": "Kaart van Brazilië per deelstaat met het gemiddeld jaarlijks migratiesaldo per 1000 inwoners (2005-2010): "
                 "vestigingsoverschot (6 of meer, 3 - 6, 0 - 3) of vertrekoverschot (0 - 3, 3 of meer), en pijlen voor de "
                 "belangrijkste migratiestromen (50 000 - 100 000, 100 000 - 200 000, 200 000 of meer; aantal gemigreerde "
                 "inwoners, 2010). Rondônia heeft een vestigingsoverschot van 3 - 6. De grootste stromen lopen van het "
                 "noordoosten naar het zuidoosten. Schaal 1:40.000.000.",
          "b16": "Kaart van Brazilië per deelstaat met de Gini-coëfficiënt (2003): minder dan 0,46, 0,46 - 0,48, 0,48 - 0,50, 0,50 - 0,52, 0,52 of meer. "
                 "Toelichting: de Gini-coëfficiënt wordt gebruikt om inkomensongelijkheid weer te geven; hoe groter het "
                 "getal, hoe ongelijker de verdeling. Schaal 1 : 60.000.000."},
 "q": {
  16: ([G], ["verstedelijkingsgraad", "voorzieningenniveau", "gezondheidszorg", "kaart vergelijken", "oorzaak-gevolgrelatie"],
       "Het ruimtelijk verband tussen de stedelijke bevolking en de gezondheidszorg in Brazilië uitleggen."),
  17: ([G], ["vestigingsoverschot", "geboortecijfer", "selectieve migratie", "leeftijdsopbouw", "Amazonegebied"],
       "Uitleggen hoe een hoog vestigingsoverschot in Rondônia tot een hoog geboortecijfer kan leiden en een andere oorzaak geven."),
  18: ([G], ["Gini-coëfficiënt", "inkomensongelijkheid", "bevolkingsdichtheid", "kaart vergelijken"],
       "Met kaarten de dichtbevolkte regio met de kleinste inkomensongelijkheid bepalen en de hoge ongelijkheid in Amazonas verklaren."),
  19: ([G], ["favelas", "informele sector", "migranten", "migratienetwerken", "sociaal-culturele dimensie"],
       "Een economische en een sociaal-culturele reden geven waarom veel migranten in favelas wonen."),
 }},
"De cerrado en de selva": {
 "labels": {"b17": "bron 17: de cerrado"},
 "desc": {"b17": "Foto 'Landbouw in de cerrado': uitgestrekte, vlakke groene akkers met een zandweg en enkele losse bomen."},
 "kaarten": [("kz", [20])],
 "q": {
  20: ([G, A], ["klimaten van Köppen", "savanneklimaat", "tropisch regenwoudklimaat", "ITCZ", "hogedrukgebied"],
       "Het overheersende klimaat van de cerrado en de selva noemen en het verschil verklaren."),
  21: ([G], ["soja", "export van landbouwproducten", "mijnbouw", "bosbouw", "ontbossing"],
       "Het voedingsgewas noemen dat het landschap van cerrado en selva het meest verandert en een andere primaire activiteit."),
  22: ([G], ["biodiversiteit", "ontbossing", "monocultuur", "handel", "cerrado"],
       "In twee stappen beschrijven hoe de handel in voedingsgewassen de biodiversiteit in de cerrado en de selva doet afnemen."),
  23: ([G], ["ontbossing", "landroof", "natuurbescherming", "beleid", "vraag naar grondstoffen"],
       "Een oorzaak geven waardoor de oorspronkelijke vegetatie sneller verdwijnt en een manier om dit te vertragen."),
 }},
"Stuwen in de Maas": {
 "labels": {"b18": "bron 18: stuwen in het Nederlandse deel van de Maas",
            "b19": "bron 19: deel van het stroomgebied van de Maas",
            "b20": "bron 20: binnenvaartschip vaart tegen stuw bij Grave",
            "b21": "bron 21: debiet bij Megen tussen 24 december 2016 en 2 januari 2017"},
 "desc": {"b18": "Lengteprofiel van de Maas van de Grensmaas tot voorbij Lith met de stuwen bij Linne (20,80 m), Roermond "
                 "(16,75 m), Belfeld (14,00 m), Sambeek (11,10 m), Grave (7,85 m; beschadigde stuw, 4,85 m +NAP) en Lith "
                 "(3,50 m) en het NAP-niveau. Legenda: waterpeil 1.000 m³/sec en waterpeil 250 m³/sec in ongestuwde rivier, "
                 "stuwpeil (in meters), stuw, wegstromend water na aanvaring.",
          "b19": "Kaart van een deel van het stroomgebied van de Maas met de Waal, Nijmegen, Weurt, Megen, Lith, Oss, Grave, "
                 "Heumen, het Maas-Waalkanaal, Sambeek, Helmond, Eindhoven, Venlo, Belfeld, Roermond en Linne. Legenda: "
                 "rivier, stuw, plaats. Schaal 0 - 18 km.",
          "b20": "Luchtfoto van de beschadigde stuw bij Grave: een stalen stuwconstructie over de Maas.",
          "b21": "Lijngrafiek van het debiet van de Maas bij Megen (m³/s, 0-600) van 25 december 2016 tot 2 januari 2017. Het "
                 "debiet schommelt rond 100 m³/s; op 30 december is er een korte piek (1) tot ongeveer 520 m³/s en kort "
                 "daarna een tweede, lagere piek (2) van ongeveer 240 m³/s, waarna het debiet weer daalt."},
 "kaarten": [("zn", [26])],
 "q": {
  24: ([L], ["stuw", "bevaarbaarheid", "lage afvoer", "lengteprofiel lezen", "redenering"],
       "Met een gegeven uit een lengteprofiel beredeneren waarom de Maas in de zomer stuwen nodig heeft."),
  25: ([L], ["stuw", "waterstand", "stroomopwaarts", "verhang", "oorzaak-gevolgrelatie"],
       "Uitleggen welke gevolgen de aanvaring met de stuw bij Grave had voor de waterstand stroomopwaarts."),
  26: ([L], ["debiet", "piekafvoer", "stuw", "Maas-Waalkanaal", "grafiek lezen"],
       "Verklaren waardoor twee pieken in de waterafvoer van de Maas bij Megen ontstonden na de aanvaring."),
  27: ([L], ["Ruimte voor de Rivier", "zomerbed", "binnendijks", "kribverlaging", "hoogwatergeul"],
       "Het programma na de overstromingen van 1995 noemen en een maatregel in het zomerbed en binnendijks geven."),
 }},
"Inzoomen op Leiden": {
 "labels": {"b22": "bron 22: de woonaantrekkelijkheidsindex van 2020",
            "b23": "bron 23: steden met historische stadskern",
            "b24": "bron 24: herstructurering van het stationsgebied"},
 "desc": {"b23": "Kaart van Nederland met steden met meer dan 25000 inwoners en steden met een historische stadskern "
                 "(o.a. Leiden, Haarlem, Amsterdam, Utrecht, Amersfoort, 's-Hertogenbosch, Nijmegen, Den Haag). Toelichting: "
                 "De historische kern was voor 1700 al aanwezig. Stadsmuur, stadsgracht, marktplein en een dicht net van "
                 "nauwe straten waren toen de kenmerken. Veel daarvan is nu verdwenen.",
          "b24": "Foto 'Stationsgebied in aanbouw', een 'Artist's impression stationsgebied' en een 'Plattegrond van Leiden' "
                 "met het stationsgebied, het Bio Science Park, de historische binnenstad omringd door grachten/singels, "
                 "snelwegen en spoorwegen. Legenda: stationsgebied, park, bedrijventerrein, andere bebouwing, water, "
                 "snelweg, spoorweg. Schaal 0 - 1200 m."},
 "kaarten": [("mn", [29])],
 "q": {
  28: ([L], ["historische stadskern", "stadsgracht", "stedelijke ontwikkeling", "kaart lezen", "groeikern"],
       "Aan het stroomstelsel van het water laten zien dat Leiden uit een historische kern ontstond en drie steden zonder historische kern noemen."),
  29: ([L], ["ligging", "Randstad", "bereikbaarheid", "woonaantrekkelijkheid", "kaart lezen"],
       "Twee liggingskenmerken van Leiden geven die de stad aantrekkelijk maken om te wonen."),
  30: ([L], ["leefbaarheid", "functiemenging", "sociale veiligheid", "stedelijke transformatie", "redenering"],
       "Beredeneren dat een combinatie van wonen, werken en recreëren de leefbaarheid in het stationsgebied bevordert."),
  31: ([L], ["duurzame stad", "openbare ruimte", "groen", "fietsvoorzieningen", "herinrichting"],
       "Twee maatregelen in het stationsgebied noemen die Leiden duurzamer maken."),
 }},
}
