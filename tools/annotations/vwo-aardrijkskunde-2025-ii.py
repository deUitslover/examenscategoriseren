# Annotaties (STAP 1B, 3-4) voor VWO-AK-25-II-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/VWO-AK-25-II-O.pdf vwo-aardrijkskunde-2025-ii
# (p15 herhaalt de opgavenaam "De Andes in Chili en Argentinië" boven bron 11; ak_build.py
#  behandelt een pagina met dezelfde opgavenaam als voortzetting van die opgave)
#   python3 tools/ak_emit.py output/vwo-aardrijkskunde-2025-ii tools/annotations/vwo-aardrijkskunde-2025-ii.py
SOURCE = "VWO Aardrijkskunde 2025-II"
KPDF = "pdfs/VWO-AK-25-II-K.pdf"

S = "Samenhang en verscheidenheid in de wereld"
A = "De aarde als natuurlijk systeem; samenhangen en diversiteit"
G = "Afbakening en gebiedskenmerken (Zuid-Amerika)"
L = "Nationale en regionale vraagstukken"

KAARTEN = {
    "mo": dict(page=6, slug="midden-oosten-en-zuid-azie", title="Midden-Oosten en Zuid-Azië",
               desc="Midden-Oosten en Zuid-Azië (Grote Bosatlas 56e editie, kaartblad 130/131), schaal 1: 20.000.000. "
                    "Natuurkundige overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen en grenzen. De kaart "
                    "toont de ligging van Sri Lanka direct ten zuiden van India in de Indische Oceaan, aan de "
                    "scheepvaartroutes tussen het Midden-Oosten en Oost-Azië."),
    "mz": dict(page=7, slug="middellandse-zeegebied", title="Middellandse Zeegebied",
               desc="Middellandse Zeegebied (Grote Bosatlas 56e editie, kaartblad 98/99), schaal 1: 15.000.000. "
                    "Natuurkundige overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen en grenzen. De kaart "
                    "toont het kleine eiland Malta ten zuiden van Sicilië tussen Europa en Noord-Afrika, zonder "
                    "rivieren van betekenis."),
    "pt": dict(page=9, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Grote Bosatlas 56e editie, kaartblad 224), schaal 1: 90.000.000. "
                    "Wereldkaart met de lithosfeerplaten, plaatgrenzen en de bewegingsrichting van de platen. De kaart "
                    "toont dat de Afrikaanse plaat en de Euraziatische plaat in het Middellandse Zeegebied naar elkaar "
                    "toe bewegen."),
    "lw": dict(page=10, slug="aarde-luchtdruk-en-wind", title="Aarde Luchtdruk en wind",
               desc="Aarde Luchtdruk en wind (Alcarta 2e editie, kaartblad 228/229), schaal 1: 200.000.000. Vier "
                    "wereldkaarten (januari, maart, juli, september) met de gemiddelde luchtdruk op zeeniveau, "
                    "overheersende windrichtingen en de ligging van de ITCZ. De kaarten tonen dat boven het "
                    "Middellandse Zeegebied in de zomer hoge luchtdruk en in de winter lagere luchtdruk heerst."),
    "lz": dict(page=11, slug="aarde-landschapszones", title="Aarde Landschapszones",
               desc="Aarde Landschapszones (Alcarta 2e editie, kaartblad 232B), schaal 1: 90.000.000. Wereldkaart met "
                    "de landschapszones (polaire zone, boreale zone, gematigde zone, subtropische zone, (semi-)aride "
                    "zone, tropische zone) en hun vegetatietypen."),
    "za": dict(page=5, rotate=90, slug="zuid-amerika", title="Zuid-Amerika",
               desc="Zuid-Amerika (Grote Bosatlas 56e editie, kaartblad 202), schaal 1: 60.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, gebergten, plaatsen en grenzen. De kaart "
                    "toont het Andesgebergte langs de westkust, de Atacamawoestijn, het Amazonebekken met Manaus en de "
                    "ligging van Brazilië ten opzichte van de buurlanden."),
    "zl": dict(page=12, rotate=90, slug="zuid-amerika-landschappen", title="Zuid-Amerika Landschappen",
               desc="Zuid-Amerika Landschappen (Grote Bosatlas 56e editie, kaartblad 204), schaal 1: 25.000.000. "
                    "Kaart met de landschapstypen (o.a. tropisch regenwoud, savanne, woestijn, hooggebergte) en "
                    "landschapsvormen van Zuid-Amerika. De kaart toont de woestijn langs de kust van Noord-Chili en het "
                    "dunbevolkte regenwoud van het Amazonegebied naast het Andesgebergte."),
    "zn": dict(page=13, rotate=90, slug="zuid-amerika-natuur", title="Zuid-Amerika Natuur",
               desc="Zuid-Amerika Natuur (Grote Bosatlas 56e editie, kaartblad 206A en B, 206C en 208A), schaal 1: "
                    "90.000.000. Vier kaarten van Zuid-Amerika: tektoniek en vulkanisme, neerslag in januari, neerslag in "
                    "juli, en natuurlijke hulpbronnen en industrie (o.a. ertsen en mijnbouw). De kaarten tonen de zeer "
                    "lage neerslag in de Atacamawoestijn en de vele ertsvoorkomens in het Andesgebergte."),
    "nl": dict(page=8, rotate=90, slug="nederland", title="Nederland",
               desc="Nederland (Alcarta 2e editie, kaartblad 14A), schaal 1: 1.200.000. Kaart van Nederland met "
                    "provincies, plaatsen, rivieren, kanalen, dammen en waterkeringen. De kaart toont de Zuidwestelijke "
                    "Delta met de Oosterschelde, de havens van Rotterdam en Antwerpen, het IJsselmeer en de Afsluitdijk."),
}

EX = {
"De positie van Sri Lanka in het wereldsysteem": {
 "labels": {"b1": "bron 1: import en export van Sri Lanka (2021)",
            "b2": "bron 2: investeringen in Hambantota International Port"},
 "text": {"b1": "bron 1\nImport en export van Sri Lanka (2021)\n"
                "Top 5 import (totale waarde $21,9 miljard)\n"
                "Rang, importproducten, aandeel van de totale importwaarde; herkomstlanden, aandeel van de totale importwaarde:\n"
                "1 olie en olieproducten 16,8%; China 25%\n2 machines 16,3%; India 22,2%\n"
                "3 textiel 15,8%; Verenigde Arabische Emiraten 7%\n4 chemische producten 9,9%; Singapore 3,7%\n"
                "5 metalen 9,1%; Maleisië 3,6%\n"
                "Top 5 export (totale waarde $14,1 miljard)\n"
                "Rang, exportproducten, aandeel van de totale exportwaarde; exportbestemmingen, aandeel van de totale exportwaarde:\n"
                "1 textiel 43,5%; Verenigde Staten 22,8%\n2 koffie, thee en kruiden 15,1%; India 7,1%\n"
                "3 plastic en rubber 9,2%; Groot-Brittannië 6,8%\n4 bewerkte landbouwproducten 5,9%; Duitsland 6,2%\n"
                "5 machines 5,2%; Italië 4,3%"},
 "desc": {"b2": "Luchtfoto van de haven van Hambantota (in de PDF valt de foto deels over de tekst). Kaart 'Ligging "
                "Hambantota' van Sri Lanka met het district Hambantota in het zuiden; inzetkaart met de ligging in de "
                "Indische Oceaan ten zuiden van India. Legenda: district Hambantota, hoofdstad, provinciehoofdstad, "
                "stad >100.000 inwoners, stad <100.000 inwoners."},
 "q": {
  1: ([S], ["handelsbalans", "exportpakket", "economische kwetsbaarheid", "tabel lezen", "import en export"],
      "Met gegevens over import en export onderbouwen dat de handelsbalans negatief en het exportpakket kwetsbaar is."),
  2: ([S], ["kolonialisme", "wereldsysteem", "internationale arbeidsverdeling", "periferie", "plantagelandbouw"],
      "Beredeneren hoe de koloniale periode de basis legde voor de huidige positie van Sri Lanka in het wereldsysteem."),
  3: ([S], ["buitenlandse investeringen", "schuldenlast", "infrastructuur", "economische ontwikkeling", "argumenteren"],
      "Een argument voor en tegen geven dat de nieuwe haven de economische positie van Sri Lanka versterkt."),
  4: ([S], ["geopolitiek", "China", "India", "scheepvaartroutes", "invloedssfeer"],
      "Aangeven welk Aziatisch land zich bedreigd voelt door China in Sri Lanka en waarom de haven geopolitiek belangrijk is."),
 },
 "kaarten": [("mo", [4])]},
"Energietransitie in Sub-Sahara Afrika": {
 "labels": {"b3": "bron 3: energieverbruik",
            "b4": "bron 4: energiebalans",
            "b5": "bron 5: verstedelijkingsgraad",
            "b6": "bron 6: elektriciteitsverbruik",
            "b7": "bron 7: energietransitie in Sub-Sahara Afrika"},
 "desc": {"b3": "Wereldkaart van het energieverbruik in kilogram olie-equivalenten per inwoner (2018). Legenda: minder "
                "dan 500, 500 - 1000, 1000 - 2000, 2000 - 5000, 5000 of meer, geen gegevens.",
          "b4": "Wereldkaart van de energiebalans (2018): energietekort in procenten van het totale energieverbruik "
                "(0 - 30, 30 - 60, 60 - 90, 90 - 100) en energie-overschot in procenten van het totale energieverbruik "
                "(0 - 100, 100 of meer).",
          "b5": "Lijndiagram van de verstedelijkingsgraad (in %) van 1960 tot 2020 voor de Europese Unie (EU), "
                "Sub-Sahara Afrika (SSA), China (Ch) en de Verenigde Staten (VS). In China stijgt de "
                "verstedelijkingsgraad sterk tot ruim 60%, in Sub-Sahara Afrika geleidelijk tot ruim 40%.",
          "b6": "Lijndiagram van het elektriciteitsverbruik in kWh per inwoner (x 1.000) van 1965 tot 2020 voor de "
                "Europese Unie (EU), Sub-Sahara Afrika (SSA), China (Ch) en de Verenigde Staten (VS). Het verbruik in "
                "China stijgt sterk, in Sub-Sahara Afrika blijft het zeer laag.",
          "b7": "Foto: Zonnepanelen in een dorp in Nigeria."},
 "links": {9: ["b7"]},
 "q": {
  5: ([S], ["centrum-periferiepatroon", "energieverbruik", "energiebalans", "kaart vergelijken", "redeneren"],
      "Beredeneren waarom het centrum-periferiepatroon wel zichtbaar is op een kaart van energieverbruik maar niet van de energiebalans."),
  6: ([S], ["verstedelijking", "elektriciteitsverbruik", "industrialisatie", "informele sector", "diagram lezen"],
      "Aangeven hoe en waardoor verstedelijking in China en Sub-Sahara Afrika verschillend uitwerkt op het elektriciteitsverbruik."),
  7: ([S], ["energietransitie", "regionale ongelijkheid", "zonne-energie", "leapfrogging", "stad-plattelandverschillen"],
      "Beredeneren hoe de energietransitie de regionale ongelijkheid in Sub-Sahara Afrika kan verkleinen."),
  8: ([S], ["energietransitie", "luchtvervuiling", "kerosine", "leefomgeving", "gezondheid"],
      "Aangeven waarom de energietransitie lokaal kan bijdragen aan een gezondere leefomgeving."),
  9: ([S, A], ["bodemerosie", "ontbossing", "houtkap", "energietransitie", "oorzaak-gevolgrelatie"],
      "Uitleggen hoe de energietransitie bodemerosie kan tegengaan."),
 }},
"Rotsboog Azure Window in Malta": {
 "labels": {"b8": "bron 8: rotsboog Azure Window bij Malta ingestort"},
 "desc": {"b8": "Twee foto's: Rotsboog Azure Window vóór en ná het instorten, een kalkstenen rotsboog aan zee en "
                "dezelfde kust zonder boog."},
 "q": {
  10: ([A], ["platentektoniek", "convergentie", "Afrikaanse plaat", "Euraziatische plaat", "opheffing"],
       "Beschrijven hoe het eiland Malta door de beweging van de betrokken platen is ontstaan."),
  11: ([A], ["kusterosie", "golfwerking", "chemische verwering", "kalksteen", "exogene processen"],
       "Twee exogene processen vanuit zee beschrijven waardoor de rotsboog verzwakte en instortte."),
  12: ([A], ["luchtdruk", "lagedrukgebied", "mediterraan klimaat", "neerslag", "oorzaak-gevolgrelatie"],
       "Uitleggen hoe de verandering van de luchtdruk in herfst en winter tot veel neerslag in het Middellandse Zeegebied leidt."),
  13: ([A], ["waterschaarste", "kalksteen", "doorlatendheid", "verdamping", "Middellandse Zeegebied"],
       "Een kenmerk van kalksteen en een andere natuurlijke oorzaak geven van de waterschaarste op Malta."),
 },
 "kaarten": [("mz", [10, 13]), ("pt", [10]), ("lw", [12, 13])]},
"Landschapszones en geofactoren": {
 "labels": {"b9": "bron 9: foto's van vier landschapszones",
            "b10a": "bron 10a: klimaatgebieden in 1980 - 2016",
            "b10b": "bron 10b: klimaatgebieden in 2071 - 2100 (toekomst)"},
 "desc": {"b9": "Vier foto's van landschappen: een savanne met acacia's, een naaldbos, een kale steppe/halfwoestijn en "
                "een toendra met lage begroeiing.",
          "b10a": "Wereldkaart (gedraaid afgedrukt) van de klimaatgebieden volgens Köppen in 1980 - 2016. Legenda: "
                  "tropische klimaten (tropisch regenwoudklimaat (Af), savanneklimaat (Aw en As)); droge klimaten "
                  "(steppeklimaat (BS), woestijnklimaat (BW)); maritieme klimaten van de gematigde zone (met droge zomer "
                  "(Cs), neerslag in alle jaargetijden (Cf), met droge winters (Cw)); continentale klimaten (neerslag in "
                  "alle jaargetijden (Df), met een droge periode (Dw/Ds)); polaire klimaten (toendraklimaat (ET), "
                  "sneeuw- en hooggebergteklimaat (EF/EH)).",
          "b10b": "Wereldkaart (gedraaid afgedrukt) van de verwachte klimaatgebieden volgens Köppen in 2071 - 2100, "
                  "met dezelfde legenda als bron 10a."},
 "links": {17: ["b9"]},
 "q": {
  14: ([A], ["landschapszones", "vegetatie", "foto's interpreteren", "geofactoren"],
       "Bepalen van welke twee landschapszones geen foto is opgenomen."),
  15: ([A], ["Köppen", "klimaatgrenzen", "droogte-index", "temperatuur", "klimaatverandering", "kaart vergelijken"],
       "Aantonen waarom de grens tussen A- en B-klimaten minder verschuift door klimaatverandering dan grenzen op hogere breedten."),
  16: ([A], ["geofactoren", "reliëf", "klimaat", "stuwingsregen", "hoogte en temperatuur"],
       "Twee manieren geven waarop reliëf het klimaat beïnvloedt."),
  17: ([A], ["Antropoceen", "geofactoren", "mens als geofactor", "landschap als systeem"],
       "Drie argumenten geven waarom de mens als belangrijke geofactor gezien wordt."),
 },
 "kaarten": [("lz", [14])]},
"De Andes in Chili en Argentinië": {
 "labels": {"b11": "bron 11: ligging van de plaatsen Antofagasta (1), San Pedro de Atacama (2), Fuerte Esperanza (3)",
            "b12": "bron 12: klimaatgrafieken van de drie plaatsen in bron 11",
            "b13": "bron 13: kledingdump in de Atacamawoestijn"},
 "desc": {"b11": "Reliëfkaart van het zuidelijk deel van Zuid-Amerika (Chili en Argentinië) met de plaatsen "
                 "Antofagasta (1) aan de kust, San Pedro de Atacama (2) in de Andes en Fuerte Esperanza (3) in het "
                 "laagland ten oosten van de Andes.",
          "b12": "Drie klimaatgrafieken (a, b, c) met de gemiddelde maandneerslag (staafjes, mm) en de gemiddelde "
                 "maandtemperatuur (lijn, °C) van de drie plaatsen in bron 11.",
          "b13": "Foto van grote bergen gedumpte kleding in een kaal woestijnlandschap."},
 "links": {19: ["b11"], 22: ["b11"]},
 "q": {
  18: ([G, A], ["klimaatgrafiek lezen", "Andes", "regenschaduw", "woestijnklimaat", "kaart vergelijken"],
       "Drie plaatsen in Chili en Argentinië aan de juiste klimaatgrafiek koppelen."),
  19: ([G, A], ["vlakke subductie", "subductie", "aardbevingen", "hoogland", "dichtheid lithosfeer"],
       "Twee geologische verschillen tussen vlakke en normale subductie geven en een oorzaak van vlakke subductie."),
  20: ([G, A], ["Atacamawoestijn", "chemische verwering", "neerslag", "woestijnklimaat", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom gedumpte kleding in de Atacamawoestijn nauwelijks vergaat."),
  21: ([G, A], ["ertsen", "delfstoffen", "mijnbouw", "definitie", "grondstoffen"],
       "De definitie van een erts geven."),
  22: ([G, A], ["ertsvorming", "magma", "bauxiet", "tropische verwering", "Andes"],
       "Aangeven waardoor in de Andes ertsen ontstaan en waarom daar geen bauxiet gevormd wordt."),
 },
 "kaarten": [("za", [18, 21]), ("zn", [18, 20, 21]), ("zl", [20])]},
"Ontginning van het Amazonegebied": {
 "labels": {"b14": "bron 14: vrijhandel in het Amazonegebied"},
 "desc": {"b14": "Kaart 'Vrijhandel en transport in het Amazonegebied' met Manaus, Santarém, Barcarena, Belém, Itaqui, "
                 "Miritituba, Porto Velho en de wegen BR-174, BR-319, BR-230, BR-163, BR-364 en BR-010. Legenda: "
                 "geasfalteerde weg, onverharde weg, spoorweg, spoorweg in aanbouw, vaarweg, vaarweg in ontwikkeling, "
                 "stad, binnenhaven, zeehaven, vrijhandelszone Manaus, vrijhandelsgebieden."},
 "links": {27: ["b14"]},
 "q": {
  23: ([G], ["stereotypen", "beeldvorming", "industrialisatie", "vrijhandelszone", "economische dimensie"],
       "Een gegeven uit de bron noemen dat een economisch stereotiep beeld van Zuid-Amerika ontkracht."),
  24: ([G], ["bevolkingsgroei", "draagkracht", "Andes", "ontsluiting", "Amazonegebied", "kolonisatie"],
       "Beredeneren waarom bevolkingsgroei in de Andes aanleiding was om het Amazonegebied te ontsluiten."),
  25: ([G], ["bevaarbaarheid", "Amazone", "zeehaven", "transport", "rivierstelsel"],
       "Aangeven waardoor Manaus ver landinwaarts toch als zeehaven kan functioneren."),
  26: ([G], ["vrijhandelsgebieden", "infrastructuur", "regionale samenwerking", "schaalniveau", "kaart lezen"],
       "Met een kaart aantonen dat Brazilië economische ambities heeft op nationaal en continentaal schaalniveau."),
  27: ([G], ["regionale samenwerking", "bereikbaarheid", "dimensies", "Andes", "Zuid-Amerika"],
       "Twee redenen uit verschillende dimensies geven waarom de continentale ambities van Brazilië lastig zijn."),
 },
 "kaarten": [("za", [24, 26]), ("zl", [24])]},
"Stadsherstel Amsterdam": {
 "labels": {"b15": "bron 15: Stadsherstel Amsterdam",
            "b16": "bron 16: tramremise De Hallen vóór en ná de transformatie"},
 "desc": {"b15": "Foto: Korte Prinsengracht, Amsterdam 1955, een vervallen pand in de steigers.",
          "b16": "Twee foto's: de lege tramremise De Hallen vóór de transformatie en de drukke Foodhallen in De Hallen "
                 "ná de transformatie."},
 "links": {29: ["b15"]},
 "q": {
  28: ([L], ["binnenstad", "verval", "suburbanisatie", "citydistributie", "economische achteruitgang"],
       "Twee oorzaken geven van de economische achteruitgang van de Amsterdamse binnenstad in de jaren 50 en 60."),
  29: ([L], ["grachten dempen", "autoverkeer", "leefbaarheid", "stadsvernieuwing", "verkeersdruk"],
       "Aangeven waarom grachten werden gedempt en waarom dat leidde tot achteruitgang van de leefbaarheid."),
  30: ([L], ["herstructurering", "bottom-up", "burgerinitiatief", "stadsvernieuwing", "monumentenzorg"],
       "Aangeven waarin de werkwijze van Stadsherstel Amsterdam verschilt van gebruikelijke herstructurering."),
  31: ([L], ["gentrificatie", "draagvlak", "verdringing", "sociaaleconomisch proces", "leefbaarheid"],
       "De weerstand tegen de plannen voor De Hallen, het daardoor gestarte proces en het gevolg voor bewoners aangeven."),
 }},
"Stormvloedkeringen in Nederland": {
 "labels": {"b17": "bron 17: stormvloedkeringen",
            "b18": "bron 18: foto's van vier van de zeven stormvloedkeringen"},
 "desc": {"b17": "Kaart van Nederland met de zeven stormvloedkeringen: 1 = Ramspol, 2 = Maeslantkering, 3 = Hollandsche "
                 "IJsselkering, 4 = Haringvlietdam, 5 = Hartelkering, 6 = Kromme Nol, 7 = Oosterscheldekering. Legenda: "
                 "gebied beschermd door stormvloedkering, gebied beschermd door meerdere stormvloedkeringen, gebied "
                 "beschermd door primaire keringen, hoger gelegen gebieden, sluis in beheer bij Rijkswaterstaat, dam / "
                 "stormvloedkering in beheer bij Rijkswaterstaat.",
          "b18": "Vier foto's: Maeslantkering, Oosterscheldekering, Ramspol en Kromme Nol."},
 "links": {33: ["b17"]},
 "q": {
  32: ([L], ["stormvloedkeringen", "rivieroverstromingen 1995", "laag Nederland", "waterveiligheid", "kaart lezen"],
       "Bepalen op welke stormvloedkeringen twee uitspraken over aanleiding en beschermd gebied van toepassing zijn."),
  33: ([L], ["overstromingsrisico", "springtij", "noordwesterstorm", "piekafvoer", "Zuidwestelijke Delta"],
       "De drie natuurlijke omstandigheden geven die samen het overstromingsrisico in de Zuidwestelijke Delta vergroten."),
  34: ([L], ["stormvloedkeringen", "Deltawerken", "scheepvaart", "getijdewerking", "dimensies"],
       "Vanuit twee dimensies een reden geven om in de Zuidwestelijke Delta voor stormvloedkeringen te kiezen."),
  35: ([L], ["Afsluitdijk", "IJsselmeer", "zoetwatervoorraad", "verzilting", "drinkwater"],
       "Twee redenen geven waarom de Afsluitdijk een gesloten dam moet blijven."),
 },
 "kaarten": [("nl", [32, 34, 35])]},
}
