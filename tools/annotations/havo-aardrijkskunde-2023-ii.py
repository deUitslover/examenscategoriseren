# Annotaties (STAP 1B, 3-4) voor HAVO-AK-23-II-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/HAVO-AK-23-II-O.pdf havo-aardrijkskunde-2023-ii
#   python3 tools/ak_emit.py output/havo-aardrijkskunde-2023-ii tools/annotations/havo-aardrijkskunde-2023-ii.py
SOURCE = "HAVO Aardrijkskunde 2023-II"
KPDF = "pdfs/HAVO-AK-23-II-K.pdf"

W = "Samenhangen en verschillen in de wereld"
A = "Samenhangen en verschillen op aarde"
G = "Gebiedskenmerken"
L = "Nationale en regionale vraagstukken"

# page = 0-based index in the -K.pdf; rotate=90: map printed sideways on the sheet
KAARTEN = {
    "ld": dict(page=11, slug="aarde-luchtdruk-en-wind", title="Aarde Luchtdruk en wind",
               desc="Aarde Luchtdruk en wind (Alcarta 2e editie, kaartblad 228/229), schaal 1: 200.000.000. Vier "
                    "wereldkaarten van de luchtdruk en de overheersende winden in januari, maart, juli en september (hoge- "
                    "en lagedrukgebieden, isobaren, windrichting en windkracht, ligging van de ITCZ), met "
                    "luchtdrukdiagrammen en een schema van de algemene luchtcirculatie. De kaarten tonen o.a. het "
                    "hogedrukgebied boven het zuidwesten van de Verenigde Staten en de windrichting boven Japan en Taiwan "
                    "in de zomer."),
    "vs": dict(page=6, slug="verenigde-staten-en-mexico", title="Verenigde Staten en Mexico",
               desc="Verenigde Staten en Mexico (Grote Bosatlas 56e editie, kaartblad 186/187), schaal 1: 12.000.000. "
                    "Natuurkundige overzichtskaart met hoogte- en dieptekleuren, gebergten, rivieren, plaatsen en grenzen. "
                    "De kaart toont o.a. de Sierra Nevada en de bekkens ten oosten ervan in Californië en Nevada, waaronder "
                    "Death Valley."),
    "pt": dict(page=9, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 2e editie, kaartblad 220A), schaal 1: 90.000.000. Wereldkaart met de "
                    "lithosfeerplaten, plaatgrenzen (oceanische rug, subductie, transformbreuk), bewegingsrichting van de "
                    "platen, aardbevingen en vulkanen. De kaart toont o.a. de subductie van de Pacifische plaat onder de "
                    "Filipijnse plaat ten zuiden van Japan, bij de Bonin-eilanden."),
    "kz": dict(page=10, slug="aarde-klimaatgebieden-en-zeestromen", title="Aarde Klimaatgebieden en zeestromen",
               desc="Aarde Klimaatgebieden en zeestromen (Alcarta 2e editie, kaartblad 224/225), schaal 1: 90.000.000. "
                    "Wereldkaart met de klimaatgebieden volgens Köppen (A-, B-, C-, D- en E-klimaten met subtypen), warme "
                    "en koude zeestromen en temperaturen. De kaart toont o.a. de klimaten van Japan (Sapporo, Tokyo), "
                    "Taiwan en de Bonin-eilanden."),
    "am": dict(page=13, slug="amazonie-ontbossing", title="Amazonië Ontbossing", clip=(0, 0, 712, 805),
               desc="Amazonië Ontbossing (Alcarta 2e editie, kaartblad 211E), schaal 1: 16.000.000. Kaart van het "
                    "Amazonegebied met natuurlandschappen (bos zonder beschermde status, beschermd bos, moeras, "
                    "struiksavanne, steppe/hooggebergte, indianenreservaat), landbouwgebieden (landbouwgrond sinds "
                    "generaties, kolonisatie van landbouwgrond door houtkap sinds 1980, sojateelt, grootschalige "
                    "veeteelt), mijnbouw, industrie, waterkrachtcentrales en grenzen. De kaart toont o.a. de kolonisatie "
                    "van landbouwgrond en de sojateelt in Mato Grosso rond Sinop."),
    "za": dict(page=12, slug="zuid-amerika-klimaat-en-oorspronkelijke-plantengroei-en-landschappen",
               title="Zuid-Amerika Klimaat en oorspronkelijke plantengroei en landschappen",
               desc="Zuid-Amerika Klimaat (Alcarta 1e editie, kaartblad 199D) en oorspronkelijke plantengroei en "
                    "landschappen (Alcarta 2e editie, kaartblad 198), schaal 1: 65.000.000. Twee kaarten van de neerslag "
                    "en temperatuur in januari en juli, en een kaart van de oorspronkelijke plantengroei en landschappen "
                    "(o.a. tropisch regenwoud, savanne, droog bos en struikgewas, mangrove, gebergtevegetatie). De kaarten "
                    "tonen o.a. de landschappen langs de kust van Brazilië van noord naar zuid."),
    "br": dict(page=5, slug="brazilie", title="Brazilië",
               desc="Brazilië (Grote Bosatlas 56e editie, kaartblad 210), schaal 1: 20.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen en grenzen. De kaart toont o.a. de "
                    "grote fysisch-geografische deelgebieden, zoals het Amazonelaagland, het Hoogland van Guyana en het "
                    "Hoogland van Brazilië (met de Chapada Diamantina in Bahia)."),
    "mn": dict(page=8, slug="midden-nederland", title="Midden-Nederland",
               desc="Midden-Nederland (Grote Bosatlas 56e editie, kaartblad 20/21), schaal 1: 600.000. Topografische kaart "
                    "met bodemgebruik, rivieren met stuwen en sluizen, wegen, spoorwegen en plaatsen. De kaart toont o.a. "
                    "de splitsing van de Rijn in Waal, Pannerdensch Kanaal, Neder-Rijn/Lek en IJssel, de stuwen in de "
                    "Neder-Rijn en de Lek, en de ligging van Ede tussen de Veluwe en de Randstad."),
    "nl": dict(page=7, rotate=90, slug="nederland", title="Nederland",
               desc="Nederland (Alcarta 2e editie, kaartblad 14A). Staatkundige kaart van Nederland met provincies, "
                    "plaatsen naar inwonertal, spoorwegen, autosnelwegen en belangrijke waterwegen. De kaart toont o.a. "
                    "de centrale ligging van Ede in Nederland en de verbindingen met de grote steden."),
}

EX = {
"Mondiale handel in plastic afval": {
 "labels": {"b1": "bron 1: mondiale handel in plastic afval",
            "b2": "bron 2: gedumpt plastic afval in Azië"},
 "desc": {"b1": "Twee diagrammen 'Import en export van plastic afval' van 2016 tot eind 2018 in ton per maand (x 1.000). "
                "Export (gestapeld): Verenigde Staten (VS), Japan (J), Duitsland (D), Verenigd Koninkrijk (VK), Hongkong (H) "
                "en overige landen; de totale export daalt van ongeveer 1.000 naar ongeveer 400-500 ton (x 1.000) per maand "
                "na 2017. Import: China daalt van ongeveer 600-700 naar bijna 0 na 2017; Vietnam (V), Thailand (T) en "
                "Maleisië (M) stijgen in 2017-2018.",
          "b2": "Foto van een jongen met een zak tussen een grote vuilnisbelt met plastic afval, met hoge gebouwen op de "
                "achtergrond."},
 "q": {
  1: ([W], ["dimensies", "afvalhandel", "recycling", "milieuwetgeving", "vrijhandel"],
      "Vanuit de economische en de politieke dimensie een reden geven voor de toename van de handel in plastic afval."),
  2: ([W], ["opkomst van China", "milieuvervuiling", "importverbod", "welvaart", "afvalhandel"],
      "Nog twee redenen geven waarom China de import van plastic afval verbood."),
  3: ([W], ["centrum-periferie", "afvalhandel", "diagram lezen", "export en import"],
      "Bij drie uitspraken over de handel in plastic afval aangeven of ze juist of onjuist zijn."),
  4: ([W], ["afwenteling in ruimte", "afwenteling in tijd", "schaalniveaus", "milieuvervuiling", "afvalhandel"],
      "Aangeven dat bij de handel in plastic afval afwenteling op twee schaalniveaus en in de tijd plaatsvindt."),
 }},
"Bevolking en economische groei in India en Groot-Brittannië": {
 "labels": {"b3": "bron 3: bevolkingsdiagrammen van India en Groot-Brittannië",
            "b4": "bron 4: demografische druk en economische ontwikkeling"},
 "desc": {"b3": "Vier bevolkingsdiagrammen (mannen links, vrouwen rechts, leeftijdsgroepen 0-4 tot 100+, in %): India 1970 "
                "(brede basis, piramidevorm), India 2022 (smallere basis, de grootste groepen tussen 10 en 25 jaar), "
                "Groot-Brittannië 1970 en Groot-Brittannië 2022 (vrijwel rechthoekig, veel ouderen).",
          "b4": "Lijngrafiek 'De demografisch druk in Groot-Brittannië en India tussen 1950 en 2100 (verwachting)' (40-85). "
                "India: stijgt tot ongeveer 81 rond 1965 en daalt daarna tot ongeveer 46 rond 2040, daarna verwachte "
                "stijging tot ongeveer 69 in 2100. Groot-Brittannië: schommelt tussen ongeveer 50 en 60 tot 2015, daarna "
                "verwachte stijging tot ongeveer 82 in 2100."},
 "q": {
  5: ([W], ["wereldsysteem", "centrum", "semi-periferie", "leeftijdsopbouw", "bevolkingsdiagram lezen"],
      "Met de bevolkingsdiagrammen aangeven welke positie India en Groot-Brittannië in het wereldsysteem innemen."),
  6: ([W], ["demografische druk", "demografische transitie", "geboortecijfer", "vergrijzing", "grafiek lezen"],
      "De oorzaak geven van de dalende demografische druk in India tussen 1970 en 2020 en de stijgende druk na 2050."),
  7: ([W], ["kolonialisme", "arbeidsmigratie", "vergrijzing", "migratienetwerken", "redenering"],
      "Beredeneren dat de historische band tussen Groot-Brittannië en India kan helpen bij de economische problemen door vergrijzing."),
  8: ([W], ["economische ontwikkeling", "onderwijsniveau", "infrastructuur", "good governance", "stelling beargumenteren"],
      "Met twee niet-demografische argumenten een standpunt innemen over de economische uitgangspositie van India."),
 }},
"Death Valley": {
 "labels": {"b5": "bron 5: Badwater Basin in Death Valley",
            "b6": "bron 6: schematische doorsnede Death Valley van west naar oost",
            "b7": "bron 7: een puinwaaier aan de rand van Badwater Basin"},
 "text": {"b5": "bron 5\nBadwater Basin in Death Valley\nIn het zuidwesten van de Verenigde Staten ligt Death Valley National "
                "Park. Dit park is een van de heetste en droogste plekken ter wereld. In de zomer van 2020 werd er een "
                "temperatuur van 54,5 °C gemeten. In Death Valley National Park bevindt zich ook het laagste punt van "
                "Noord-Amerika: Badwater Basin. Dit bekken ligt 85,5 meter onder de zeespiegel.\nBadwater Basin",
          "b7": "bron 7\nEen puinwaaier aan de rand van Badwater Basin\nIn Badwater Basin ligt een puinwaaier met een breedte "
                "van ongeveer vier kilometer. Deze puinwaaier heeft een oppervlakte van ongeveer 10 km² en er loopt een "
                "weg omheen."},
 "desc": {"b5": "Hoogtekaart van Californië en omgeving met San Francisco, Los Angeles, de Sierra Nevada, het Great Basin en "
                "Death Valley. Legenda hoogte in meters: onder zeeniveau, 0 - 200, 200 - 500, 500 - 1.000, 1.000 - 2.000, "
                "2.000 - 3.000, hoger dan 3.000. Schaal 0-140-280 km. Daaronder een foto van Badwater Basin met een bord "
                "'Badwater Basin 282 feet / 85,5 meters below sea level' en een witte zoutvlakte.",
          "b6": "Schematische doorsnede van Death Valley van west naar oost: tussen de Sierra Nevada (west) en een hoger "
                "gebied in het oosten ligt een dalend blok begrensd door twee breuken (pijlen geven de beweging langs de "
                "breuken aan), opgevuld met sedimentlagen.",
          "b7": "Luchtfoto van een grote, waaiervormige puinwaaier aan de voet van een gebergte, met een weg eromheen en "
                "de witte zoutvlakte van Badwater Basin op de voorgrond."},
 "kaarten": [("ld", [10]), ("vs", [10])],
 "q": {
  9: ([A], ["slenk", "breuken", "rek", "horst en slenk", "endogene processen"],
      "In drie stappen beschrijven hoe Death Valley zo laag is komen te liggen."),
  10: ([A], ["hogedrukgebied", "regenschaduw", "lijzijde", "aride klimaat", "kaart lezen"],
       "Twee oorzaken geven waardoor in Death Valley weinig neerslag valt."),
  11: ([A], ["verzilting", "landdegradatie", "verdamping", "zoutvlakte"],
       "Benoemen welke vorm van landdegradatie aan de kleur van het oppervlak in Death Valley te zien is."),
  12: ([A], ["puinwaaier", "verwering", "erosie", "transport", "sedimentatie", "exogene processen"],
       "Met drie exogene processen beschrijven hoe de puinwaaier bij Badwater Basin is ontstaan."),
 }},
"Fukutoku een nieuw Japans eiland": {
 "labels": {"b8": "bron 8: nieuw Japans eiland ontstaan door onderzeese vulkaanuitbarsting",
            "b9": "bron 9: klimaatdiagrammen van Saporro (Japan), Taipei (Taiwan), Titizima (op de Bonin-eilanden) en Tokyo (Japan)"},
 "desc": {"b8": "Foto van een vulkaanuitbarsting in zee met een grote wolk van stoom en as. Kaart van Oost-Azië en de Grote "
                "Oceaan met Sapporo, Tokyo, Taipei, Manila, de Japanse Zee, de Bonin-eilanden en Fukutoku ten zuiden "
                "daarvan. Schaal 0-500-1.000 km.",
          "b9": "Vier klimaatdiagrammen a, b, c en d met neerslag (mm, staven) en temperatuur (°C, lijn). a: koude winter "
                "(rond of onder 0 °C) en warme zomer, neerslag het hele jaar; b: het hele jaar warm met weinig verschil "
                "tussen zomer en winter, neerslag het hele jaar; c: warm, zachte winter, de meeste neerslag in mei - "
                "september; d: koele winter en warme zomer, de meeste neerslag in augustus - september."},
 "kaarten": [("pt", [13]), ("ld", [14]), ("kz", [15])],
 "q": {
  13: ([A], ["subductie", "convergente plaatgrens", "Pacifische plaat", "Filipijnse plaat", "magma", "onderzeese vulkaan"],
       "In twee stappen met de namen van de platen beschrijven hoe het vulkanische eiland Fukutoku is ontstaan."),
  14: ([A], ["windrichting", "aswolk", "vulkaanuitbarsting", "luchtdruk en wind", "kaart lezen"],
       "Met de windrichting bepalen welke luchthaven het meeste last had van de aswolk van Fukutoku."),
  15: ([A], ["klimaatdiagram lezen", "klimaten volgens Köppen", "breedteligging", "zeestromen", "moesson"],
       "Vier klimaatdiagrammen koppelen aan Sapporo, Taipei, Titizima en Tokyo."),
  16: ([A], ["erosie", "verwering", "gesteente", "zeespiegelstijging", "vulkanisch eiland"],
       "Twee factoren geven die bepalen of een vulkanisch eiland als Fukutoku weer onder de zeespiegel verdwijnt."),
 }},
"De plaats Sinop in Mato Grosso": {
 "labels": {"b10": "bron 10: verstedelijking in Brazilië",
            "b11": "bron 11: Sinop",
            "b12": "bron 12: opbouw van de stad Sinop"},
 "desc": {"b10": "Kaart van Brazilië met de verstedelijkingsgraad per regio in 2010 (90% of meer, 80 - 90%, 70 - 80%) en "
                 "agglomeraties naar inwonertal (meer dan 250.000, 500.000, 1.000.000, 5.000.000), o.a. Manaus, Fortaleza, "
                 "Brasília, Sinop, Rio de Janeiro, São Paulo en Porto Alegre. De letters a (noorden, Amazonegebied), b "
                 "(Centraal-West, bij Sinop), c (zuidoosten) en d (zuiden) staan in de kaart. Schaal 0-350-700 km.",
          "b11": "Luchtfoto 'Sinop in 1974': een kleine nederzetting met open plekken in het tropisch regenwoud langs de weg "
                 "BR-163 (legenda: BR-163 = federale snelweg).",
          "b12": "Kaart van de opbouw van de stad Sinop met grond gereserveerd voor bebouwing in 1988, bebouwing in 2011, "
                 "bebouwing in 2018, openbaar groen, de federale snelweg BR-163 en hoofdverkeerswegen, en symbolen voor "
                 "zakencentrum, agrarische benodigdheden en advies, soja-opslag en transport, afdeling van de federale "
                 "universiteit, ziekenhuis, vliegveld, gated community, sociale woningbouw, favela en de uitsnede van de "
                 "foto in bron 11. Schaal 0-1-2 km."},
 "kaarten": [("am", [17, 18])],
 "q": {
  17: ([G], ["kolonisatie", "ontbossing", "economisch kerngebied", "grootschalige landbouw", "kaart lezen"],
       "Vier gebieden in Brazilië koppelen aan de juiste beschrijving van hun ontginning en economische ontwikkeling."),
  18: ([G], ["verstedelijkingstempo", "kolonisatie", "landbouwfrontier", "werkgelegenheid", "migratie"],
       "Beredeneren waarom het verstedelijkingstempo in Mato Grosso de laatste decennia zo hoog is."),
  19: ([G, W], ["sojateelt", "veevoer", "vleesconsumptie", "dienstencentrum", "logistiek knooppunt"],
       "Aangeven dat de groei van Mato Grosso samenhangt met de mondiale vleesconsumptie en welke functie Sinop daarbij vervult."),
  20: ([G], ["ruimtelijke segregatie", "gated communities", "favelas", "migratie", "economische groei"],
       "Beredeneren dat de economische groei van Sinop leidde tot meer ruimtelijke segregatie."),
 }},
"Landschappen langs de kust van Brazilië": {
 "labels": {"b13": "bron 13: foto's van vier landschappen",
            "b14-15": "bron 14 en 15: locaties van de vier landschappen op de foto's in bron 13 en klimaatdiagram van een van de vier locaties in bron 14",
            "b16-17": "bron 16 en 17: Zuid-Amerika, temperatuur en neerslag in januari en in juli",
            "b18": "bron 18: vegetatie ten zuiden van de Allerheiligenbaai (deelstaat Bahia)"},
 "text": {"b14-15": "bron 14\nLocaties van de vier landschappen op de foto’s in bron 13\nbron 15\nKlimaatdiagram van een van "
                    "de vier locaties in bron 14",
          "b16-17": "bron 16\nZuid-Amerika, temperatuur en neerslag in januari\nbron 17\nZuid-Amerika, temperatuur en "
                    "neerslag in juli"},
 "desc": {"b13": "Vier foto's van landschappen: a een open, grazige vlakte met verspreide struiken en bomen; b beboste "
                 "heuvels en bergen met een stadje in het dal; c een plateau met steile rotswanden en tafelbergen; d een "
                 "dicht bos dat tot in het water staat langs een brede rivier.",
          "b14-15": "Bron 14: kaart van Brazilië met vier genummerde locaties langs of dicht bij de kust: 1 in het noorden "
                    "(bij de monding van de Amazone), 2 in het oosten, 3 in het zuidoosten en 4 in het zuiden. Schaal "
                    "0-600-1200 km. Bron 15: klimaatdiagram met neerslag (mm, staven) en temperatuur (°C, lijn, rond "
                    "20 °C met een iets koelere periode in juni - augustus); de meeste neerslag valt in december - "
                    "januari, de minste in juni - augustus.",
          "b16-17": "Twee kaarten van Zuid-Amerika met de neerslag in mm (minder dan 25, 25 - 50, 50 - 100, 100 - 200, "
                    "200 - 300, 300 of meer) en isothermen, in januari (bron 16) en in juli (bron 17), met o.a. Caracas, "
                    "Bogotá, Paramaribo, Manaus, Belém, Recife, Salvador, Brasília, Rio de Janeiro, Asunción, Porto Alegre, "
                    "Buenos Aires, Santiago, La Paz, Lima en Guayaquil, de evenaar en de Steenbokskeerkring. In januari "
                    "valt in het grootste deel van Brazilië veel neerslag; in juli is het binnenland en het zuidoosten "
                    "droog en valt de meeste neerslag in het noorden.",
          "b18": "Foto van een bos met bomen op hoge, vertakte steltwortels in modderige, natte grond langs de kust."},
 "kaarten": [("za", [21]), ("br", [23])],
 "q": {
  21: ([G], ["landschapszones", "selva", "cerrado", "mangrove", "foto interpreteren", "kaart lezen"],
       "Vier foto's van Braziliaanse landschappen koppelen aan de juiste locaties op de kaart."),
  22: ([G, A], ["klimaatdiagram lezen", "neerslagverdeling", "temperatuur", "breedteligging", "kaart vergelijken"],
       "Bepalen bij welke locatie het klimaatdiagram hoort en voor twee andere locaties uitleggen waarom ze er niet bij horen."),
  23: ([G], ["Hoogland van Brazilië", "fysisch-geografische deelgebieden", "plateau", "kaart lezen"],
       "Aangeven van welk groter fysisch-geografisch deelgebied in Brazilië de Chapada Diamantina deel uitmaakt."),
  24: ([G], ["mangrove", "kustbeheer", "kusterosie", "stormvloed", "vegetatie"],
       "De naam van de kustvegetatie geven en een voordeel ervan voor het kustbeheer in Brazilië."),
 }},
"De Gelderse Poort": {
 "labels": {"b19": "bron 19: de Gelderse Poort",
            "b20": "bron 20: inrichtingsplan Rijnwaardense uiterwaarden"},
 "desc": {"b19": "Hoogtekaart van de Gelderse Poort met de hoogte t.o.v. NAP (meer dan 15 meter, 12 meter, 9 meter, 7 meter "
                 "en lager), met Nijmegen, Montferland, de IJsselkop, de Pannerdensche Kop en de Rijnwaardense uiterwaarden. "
                 "Inzetkaart 'ligging kaartfragment' van Nederland. Schaal 0-1,6-3,2 km.",
          "b20": "Kaart van het inrichtingsplan van de Rijnwaardense uiterwaarden ten noorden van de Rijn, bij Pannerden, "
                 "Herwen en Millingen. Legenda: waterecotopen (rivier en nevengeulen diep en ondiep zomerbed, zandoever, "
                 "diep water dieper dan 5 m, matig diep water 1,5 - 5 m, ondiep water 0 - 1,5 m), landecotopen (drassige "
                 "ruigte, moeras, dynamische ruigte, zachthoutooibos, uiterwaardgrasland, stroomdalgrasland, poelen), "
                 "overig (akker, bedrijfsterrein, solitair bomen, heg, hoogwatervluchtplaats, pannerdensche overlaat) en "
                 "recreatie (fietsroutenetwerk, trekpont, uitzichtpunt, observatieplek, kamperen, parkeerplaats). Schaal "
                 "0-500-1.000 m."},
 "kaarten": [("mn", [28])],
 "q": {
  25: ([L], ["waterscheiding", "benedenloop", "verval", "stuwwal", "hoogtekaart lezen"],
       "Bij drie uitspraken over de Gelderse Poort aangeven of ze juist of onjuist zijn."),
  26: ([L], ["regiem", "klimaatverandering", "neerslagintensiteit", "droogte", "oorzaak-gevolgrelatie"],
       "Uitleggen dat klimaatverandering tot een onregelmatiger regiem van de Rijn leidt."),
  27: ([L], ["rivierbedverruiming", "uiterwaardvergraving", "dijkverlegging", "nevengeul", "Ruimte voor de Rivier"],
       "Twee andere vormen van rivierbedverruiming geven en een reden waarom de uiterwaard aan de noordkant is vergraven."),
  28: ([L], ["stuw", "hoogwater", "afvoeren", "waterverdeling", "IJsselmeerpeil", "scheepvaart"],
       "Aangeven waarom de stuwen in de Neder-Rijn en de Lek bij hoogwater open en normaal dicht zijn."),
 }},
"De Enka in Ede": {
 "labels": {"b21": "bron 21: ENKA",
            "b22": "bron 22: leeftijdsopbouw in de wijk De Enka en in de gemeente Ede (2021)",
            "b23": "bron 23: Food Valley"},
 "desc": {"b21": "Foto van een gerenoveerd fabrieksgebouw met een hoge schoorsteen. Kaart 'Ligging De Enka in Ede' met "
                 "bebouwing, De Enka, bosgebied / heide (De Veluwe), snelweg (A12, A30), regionale weg, spoorlijn en "
                 "station Ede-Wageningen; De Enka ligt bij het station, naast World Food Valley, met richtingen naar "
                 "Amersfoort, Arnhem en Veenendaal/Utrecht. Inzetkaart 'ligging kaartfragment' van Nederland. Schaal "
                 "0-800-1600 m.",
          "b22": "Twee bevolkingsdiagrammen (mannen links, vrouwen rechts, leeftijdsgroepen 0-4 tot 100+) voor 2021: wijk "
                 "De Enka (aantal personen x 10) met veel jonge kinderen (0-9 jaar) en volwassenen van 25-44 jaar en weinig "
                 "ouderen; gemeente Ede (aantal personen x 100) met een evenwichtiger opbouw en veel 50-64-jarigen.",
          "b23": "Artist's impression van Food Valley: een bosrijke omgeving met nieuwe gebouwen."},
 "kaarten": [("mn", [29]), ("nl", [29])],
 "q": {
  29: ([L], ["bereikbaarheid", "centrale ligging", "schaalniveaus", "woonmilieu", "kaart lezen"],
       "Een reden op nationaal schaalniveau geven waarom Ede aantrekkelijk is om te wonen en een reden op lokaal schaalniveau voor De Enka."),
  30: ([L], ["binnenlandse migratie", "afzetmarkt", "arbeidsmarkt", "huizenprijzen", "actoren"],
       "Een argument van ondernemers en een argument van inwoners geven over de komst van Randstedelingen naar Ede."),
  31: ([L], ["woningkenmerken", "bewonerskenmerken", "leeftijdsopbouw", "selectieve migratie", "bevolkingsdiagram lezen"],
       "In drie stappen beschrijven hoe het verschil in demografische opbouw tussen De Enka en de gemeente Ede is ontstaan."),
  32: ([L], ["triple helix", "kenniseconomie", "Food Valley", "samenwerking", "innovatie"],
       "Het begrip voor samenwerking tussen overheid, bedrijven en kennisinstellingen geven en een voordeel voor bedrijven."),
 }},
}
