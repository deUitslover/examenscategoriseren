# Annotaties (STAP 1B, 3-4) voor HAVO-AK-26-II-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/HAVO-AK-26-II-O.pdf havo-aardrijkskunde-2026-ii --ctx '19@>480'
#   python3 tools/ak_emit.py output/havo-aardrijkskunde-2026-ii tools/annotations/havo-aardrijkskunde-2026-ii.py
# --ctx 19@>480: de inleiding "Het is lastig om in favela's ..." geldt voor vraag 19 en 20
# (vraag 20 heeft geen eigen inleiding); "Gebruik bron 14." blijft in het vraagblok van 19.
SOURCE = "HAVO Aardrijkskunde 2026-II"
KPDF = "pdfs/HAVO-AK-26-II-K.pdf"

W = "Samenhangen en verschillen in de wereld"
A = "Samenhangen en verschillen op aarde"
G = "Gebiedskenmerken"
L = "Nationale en regionale vraagstukken"

# page = 0-based index in the -K.pdf
KAARTEN = {
    "pt": dict(page=9, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 2e editie, kaartblad 220), schaal 1: 90.000.000. Wereldkaart met de "
                    "lithosfeerplaten, plaatgrenzen (oceanische rug, subductiezone, transformbreuk), bewegingsrichting "
                    "van de platen, hotspots, aardbevingen en vulkanen. De kaart toont o.a. de oceanische rug tussen de "
                    "Antarctische en de Indisch-Australische plaat in het zuiden van de Indische Oceaan en de hotspot "
                    "bij de Kerguelen / Heard Island."),
    "kz": dict(page=10, slug="aarde-klimaatgebieden-en-zeestromen", title="Aarde Klimaatgebieden en zeestromen",
               desc="Aarde Klimaatgebieden en zeestromen (Alcarta 2e editie, kaartblad 224/225), schaal 1: 90.000.000. "
                    "Wereldkaart met de klimaatgebieden volgens Köppen (A-, B-, C-, D- en E-klimaten met subtypen) en de "
                    "warme en koude zeestromen. (In het kaartenkatern staat boven deze wereldkaart de titel 'Afrika "
                    "Klimaatgebieden en zeestromen'.) De kaart toont o.a. de koude Benguelastroom langs de kust van "
                    "Namibië, de klimaten in het zuiden van Afrika, het E-klimaat bij Heard Island en het Cf-klimaat in "
                    "Nederland."),
    "br": dict(page=5, slug="brazilie", title="Brazilië",
               desc="Brazilië (Grote Bosatlas 56e editie, kaartblad 210), schaal 1: 20.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen, wegen en grenzen. De kaart toont "
                    "o.a. de monding van de Amazone en de laaggelegen, geleidelijk aflopende kust in het noorden van "
                    "Brazilië, ten westen van Fortaleza."),
    "zn": dict(page=8, slug="zuid-nederland", title="Zuid-Nederland",
               desc="Zuid-Nederland (Grote Bosatlas 56e editie, kaartblad 22/23), schaal 1: 700.000. Topografische kaart "
                    "met bodemgebruik, rivieren, wegen en plaatsen. De kaart toont o.a. Zuid-Limburg met de "
                    "Geul, die vanuit België via Valkenburg naar de Maas stroomt."),
    "hb": dict(page=12, rotate=90, clip=(230, 70, 1150, 785), slug="nederland-actueel-hoogtebestand",
               title="Nederland Actueel hoogtebestand",
               desc="Nederland Actueel hoogtebestand (Alcarta 2e editie, kaartblad 17), schaal 1: 1.200.000. Kaart van "
                    "Nederland met de hoogte ten opzichte van NAP in kleuren (van diep onder NAP tot ruim boven NAP), "
                    "rivieren en de aangrenzende delen van België en Duitsland. De kaart toont o.a. het hoger gelegen, "
                    "heuvelachtige Zuid-Limburg met het Geuldal."),
}

EX = {
"Chili, Filipijnen en Spanje": {
 "labels": {"b1": "bron 1: Chili en Filipijnen, oud-koloniën van Spanje",
            "b2": "bron 2: gegevens van Chili, Filipijnen en Spanje, 2024",
            "b3": "bron 3: bevolkingsdiagrammen van Chili, Filipijnen en Spanje, 2024"},
 "desc": {"b1": "Wereldkaart 'Maximale uitbreiding van het Spaanse koloniale rijk (17e eeuw)' met in oranje Spanje, "
                "Midden-Amerika en het westen en zuiden van Zuid-Amerika, delen van Noord-Afrika en Europa, en "
                "Filipijnen.",
          "b3": "Drie bevolkingspiramides (mannen en vrouwen, % per leeftijdsgroep van 5 jaar, 0-4 tot 100+). Chili: "
                "smalle basis, breedst rond 30-39 jaar. Filipijnen: brede basis die naar boven toe smaller wordt. "
                "Spanje: smalle basis, breedst rond 40-54 jaar."},
 "q": {
  1: ([W], ["culturele diffusie", "globalisering", "migratie", "media en internet", "cultuurverschijnselen"],
      "Twee andere manieren geven waarop culturele verschijnselen tegenwoordig over de wereld verspreid worden."),
  2: ([W], ["kolonialisme", "vestigingskolonie", "exploitatiekolonie", "taal", "cultuurverschillen"],
      "Een reden waarom Spanjaarden zich niet in Filipijnen vestigden en een cultureel verschil met Chili geven."),
  3: ([W], ["beroepsbevolking", "verstedelijkingsgraad", "indicatoren", "tabel lezen", "verband"],
      "Het verband tussen beroepsbevolking en verstedelijkingsgraad en een uitzondering daarop met bron 2 geven."),
  4: ([W], ["arbeidsintensieve industrie", "loonkosten", "bevolkingspiramide", "beroepsbevolking", "dimensies"],
      "Een economisch en een demografisch argument geven waarom investeren in Filipijnen gunstiger is dan in Chili."),
 }},
"De geografie van steenkool": {
 "labels": {"b4": "bron 4: de geschiedenis van steenkoolgebruik",
            "b5": "bron 5: top 10 steenkool-producerende landen (in miljoen ton)",
            "b6": "bron 6: belangrijkste handelsstromen van steenkool in miljoen ton (2022)"},
 "desc": {"b6": "Kaart met pijlen van de belangrijkste handelsstromen van steenkool (miljoen ton, 2022). Grote "
                "exporteurs: Indonesië (465), Australië (344), Rusland (223), Verenigde Staten (77), Zuid-Afrika (67), "
                "Colombia (54), Canada (28) en Mongolië (14). Belangrijke bestemmingen zijn China, India, Japan, Zuid-"
                "Korea, de ASEAN-landen en Europa; Australië exporteert vooral naar Oost-Azië en de ASEAN-landen."},
 "q": {
  5: ([A], ["sedimentgesteente", "gesteentecyclus", "steenkool", "veen"],
      "Aangeven tot welke hoofdgroep van gesteenten steenkool behoort."),
  6: ([W], ["globalisering", "industrialisatie", "stoommachine", "transporttechnologie", "redenering"],
      "Beredeneren waarom het gebruik van steenkool het globaliseringsproces versneld heeft."),
  7: ([W], ["centrum-periferie", "handelsstromen", "grondstoffenexport", "energietransitie", "kaart lezen"],
      "Aangeven waarom Australië afwijkt van het centrum-periferiepatroon en waarom vraag naar steenkool in China en Europa verschilt."),
  8: ([W], ["opkomende economieën", "fossiele brandstoffen", "klimaatbeleid", "ontwikkeling", "argumenteren"],
      "Een argument voor en tegen de stelling geven dat opkomende landen recht hebben op fossiele brandstoffen."),
 }},
"Mawson Peak op Heard Island": {
 "labels": {"b7": "bron 7: vulkanisme op Heard Island",
            "b8": "bron 8: Heard Island met de vulkaan Mawson Peak op de achtergrond"},
 "desc": {"b7": "Kaart 'Ligging Heard Island' van de oceaanbodem in het zuiden van de Indische Oceaan met de "
                "Kerguelen-eilanden, Heard Island, de Kerguelenrug, de Zuidoost-Indische rug en het Zuid-Indisch "
                "Bekken, en een globe met de ligging van het kaartfragment tussen Afrika, Australië en Antarctica.",
          "b8": "Foto van de besneeuwde, brede vulkaan Mawson Peak met gletsjers, met op de voorgrond pinguïns aan de "
                "kust."},
 "q": {
  9: ([A], ["divergentie", "mid-oceanische rug", "hotspot", "mantelpluim", "platentektoniek"],
      "Aangeven waardoor de Zuidoost-Indische rug en de Kerguelenrug ontstaan zijn."),
  10: ([A], ["basalt", "stollingsgesteente", "viscositeit", "effusieve eruptie", "schildvulkaan"],
       "Het gesteente, de gesteentegroep en de viscositeit van de lava van Mawson Peak invullen."),
  11: ([A], ["klimaten volgens Köppen", "zeestromen", "toendraklimaat", "gematigd zeeklimaat", "atlaskaart"],
       "Het klimaat van Heard Island en van de Waddeneilanden noemen en het verschil verklaren."),
  12: ([A], ["fysische verwering", "vorstverwering", "toendraklimaat", "gesteente", "redenering in stappen"],
       "In twee stappen beschrijven hoe fysische verwering bijdraagt aan de afbraak van gesteenten op Heard Island."),
 },
 "kaarten": [("pt", [9]), ("kz", [11])]},
"De Namib-woestijn in het zuiden van Afrika": {
 "labels": {"b9": "bron 9: de Namib-woestijn",
            "b10": "bron 10: vier klimaatdiagrammen",
            "b11": "bron 11: de Namibische Zandzee"},
 "desc": {"b9": "Kaart 'Landschappen in het zuiden van Afrika' met Luanda, Walvisbaai, Lüderitz, Kaapstad, Johannesburg, "
                "Harare, de Namib, de Kalahari, de Oranjerivier, de Zambezi, het Malawimeer, de Miombo-savanne en "
                "Madagaskar. Legenda: moeras, (sub)tropisch regenwoud, (sub)tropisch droog loofbos, (sub)tropische "
                "savanne, (sub)tropisch bosland, mediterraan landschap, steppe en woestijn in hooggebergte, steppe, "
                "doornstruiksavanne, droog bosland, (half)woestijn. Schaal 0 - 350 - 700 km.",
          "b10": "Vier klimaatdiagrammen (a-d) met neerslag in mm (staven) en temperatuur in °C (lijn). a: neerslag vooral "
                 "in oktober-maart (tot ongeveer 140 mm), koelste maanden rond juni-juli. b: neerslag vooral in "
                 "november-maart (tot ongeveer 220 mm), vrijwel droog in de winter. c: vrijwel geen neerslag, weinig "
                 "temperatuurverschil. d: neerslag vooral in april-augustus (tot ongeveer 110 mm).",
          "b11": "Twee foto's 'De Sossusvlei omringd door zandduinen': mensen op de kam van een hoge rode zandduin, en "
                 "een witte, vlakke vallei met dode bomen aan de voet van een zandduin."},
 "q": {
  13: ([A], ["hogedrukgebied", "koude zeestroom", "Steenbokskeerkring", "woestijnklimaat", "atlaskaart"],
       "Twee oorzaken geven van het permanente hogedrukgebied boven de Namib-woestijn."),
  14: ([A], ["klimaatdiagram lezen", "zeestromen", "mediterraan klimaat", "savanneklimaat", "woestijnklimaat"],
       "Vier klimaatdiagrammen koppelen aan Harare, Johannesburg, Kaapstad en Walvisbaai."),
  15: ([A], ["verwering", "transport", "sedimentatie", "zeestromen", "duinvorming"],
       "De vijf stappen van het ontstaan van de Namibische Zandzee in de juiste volgorde zetten."),
  16: ([A], ["Sossusvlei", "zoutpan", "landschapsvormen", "foto lezen", "aride zone"],
       "Met de foto twee aanwijzingen geven dat er vroeger water stond in de Sossusvlei."),
 },
 "kaarten": [("kz", [13, 14])]},
"Brasília, de hoofdstad van Brazilië": {
 "labels": {"c1": "Inleiding bij vraag 19 en 20: de volkstelling in Sol Nascente",
            "b12": "bron 12: het centrum van Federal District Brasília",
            "b13": "bron 13: thematische kaarten van Brazilië",
            "b14": "bron 14: Sol Nascente, een favela in Brasília"},
 "desc": {"b12": "Kaart van het centrum van Brasília met het Lago Paranoá, het Nationaal park van Brasília en de "
                 "Botanische tuin. Legenda woonwijken: hoge klasse, middenklasse, lage klasse, favela; regeringswijken: "
                 "regeringswijk / openbare gebouwen, ambassadewijk; overige bebouwing: Central Business District, "
                 "onderwijs / ziekenhuis, industrieterrein, kazerne; park, bos: park, savanne, eucalyptusbos; "
                 "belangrijke gebouwen (1 Nationaal congres, 2 Hooggerechtshof, 3 Regeringspaleis, 4 Kathedraal, 5 "
                 "Nationaal theater, 6 Pantheon); verkeer. Inzetkaartje met de ligging van Brasília in Zuid-Amerika.",
          "b13": "Twee kaarten van Brazilië per deelstaat. 'Bruto regionaal product' per inwoner in euro's (2013): "
                 "minder dan 5000, 5000 - 7500, 7500 - 10000, 10000 - 15000, 15000 of meer; het hoogst in het "
                 "zuidoosten en in het Federaal District, het laagst in het noordoosten. 'Sociale ongelijkheid': "
                 "Gini-coëfficiënt (2003): minder dan 0,46, 0,46 - 0,48, 0,48 - 0,50, 0,50 - 0,52, 0,52 of meer. De "
                 "Gini-coëfficiënt wordt gebruikt om inkomensongelijkheid weer te geven: hoe groter het getal, hoe "
                 "ongelijker de verdeling.",
          "b14": "Luchtfoto van de dichtbebouwde wijk Sol Nascente met lage huizen, en een kaartje 'Ligging Sol Nascente "
                 "in het Federaal District Brasília' (schaal 0 - 15 - 30 km)."},
 "q": {
  17: ([G], ["hoofdstad", "ontsluiting binnenland", "regionale ongelijkheid", "nationale eenheid", "dimensies"],
       "Een economisch en een politiek doel geven van de bouw van Brasília landinwaarts."),
  18: ([G], ["welvaartsverschillen", "Gini-coëfficiënt", "schaalniveaus", "favelas", "kaart lezen"],
       "Met bronnen ongelijkheid binnen Brasília en op hoger schaalniveau aantonen en de hoge Gini-coëfficiënt verklaren."),
  19: ([G], ["favelas", "volkstelling", "informele sector", "demografische gegevens", "redenering"],
       "Beredeneren waarom het lastig is om in favela's betrouwbare demografische gegevens te verzamelen."),
  20: ([G], ["favelas", "volkstelling", "voorzieningen", "overheidsbeleid"],
       "Een reden geven waarom bewoners van Sol Nascente de volkstelling zagen als manier om de wijk te ontwikkelen."),
 },
 "links": {20: ["c1", "b14"]}},
"Mangroven in Brazilië": {
 "labels": {"b15": "bron 15: mangroven",
            "b16": "bron 16: mangroven aan de Braziliaanse kust",
            "b17": "bron 17: vier dwarsdoorsnedes van mangroven aan de Braziliaanse kust"},
 "desc": {"b15": "Twee foto's van mangroven met hun wortelstelsel boven het water.",
          "b16": "Kaart van de noordoostkust van Brazilië met de verspreiding van mangroven en vier ingezoomde "
                 "kaartfragmenten (1 tot en met 4) met een doorsnedelijn. Legenda: water, zandafzetting, "
                 "modderafzetting, mangroven, ouder gesteente. Schaal 0 - 160 - 320 km.",
          "b17": "Vier dwarsdoorsnedes (A-A', B-B', C-C', D-D') met ouder gesteente, zandafzetting, modderafzetting, "
                 "mangroven en water."},
 "q": {
  21: ([G, A], ["mangroven", "kusterosie", "zeespiegelstijging", "sedimentatie", "golfwerking"],
       "Twee manieren geven waarop mangroven de kust beschermen tegen erosie."),
  22: ([G], ["dwarsdoorsnede lezen", "kaart en doorsnede koppelen", "mangroven", "kustvormen"],
       "Vier kaartfragmenten van mangrovekusten koppelen aan de juiste dwarsdoorsnede."),
  23: ([G, A], ["mangroven", "sedimentaanvoer", "Amazone", "getijdenwerking", "watertemperatuur"],
       "Twee kenmerken van de kust in het noorden van Brazilië geven die gunstig zijn voor mangroven."),
  24: ([G], ["toerisme", "mangrovekust", "duurzaam gebruik", "kansen en bedreigingen", "redenering"],
       "Beredeneren waarom toerisme aan de noordkust een kans en een bedreiging is voor mangrovekusten."),
 },
 "kaarten": [("br", [23])]},
"Waterbeheer in het Geuldal": {
 "labels": {"b18": "bron 18: het Geuldal",
            "b19": "bron 19: schematische situatie Geuldal",
            "b20": "bron 20: zes verschillende maatregelen om de waterafvoer in het stroomgebied van de Geul te vertragen"},
 "desc": {"b18": "Foto van de Geul die zich in een glooiend, grazig landschap heeft ingesneden. Kaart 'Stroomgebied van de "
                 "Geul in Nederland' met de Geul en de begrenzing van het stroomgebied in "
                 "Zuid-Limburg, tussen Maastricht, Heerlen en Vaals.",
          "b19": "Blokdiagram van het Geuldal met een dal met meanderende beek, akkers en weilanden op de hellingen, "
                 "bosranden op de hellingen en het plateau, en de ondergrond in doorsnede.",
          "b20": "Schematische tekening van zes maatregelen van plateau tot dal, waarvan drie met een letter: a "
                 "aanplanten van bos op de helling, b aanleggen van terrassen / graften met struiken op een helling, c "
                 "een meanderende beek in een natuurlijk dal."},
 "q": {
  25: ([L], ["verval", "verhang", "regenrivier", "erosie", "stroomgebied van de Maas"],
       "Aangeven welke twee van vijf uitspraken over de Geul juist zijn."),
  26: ([L], ["klimaatverandering", "verdamping", "hevige buien", "piekafvoer", "oorzaak-gevolgrelatie"],
       "Uitleggen waardoor klimaatverandering de kans op hevige buien vergroot."),
  27: ([L], ["overstromingsrisico", "reliëf", "oppervlakkige afstroming", "infiltratie", "landgebruik"],
       "Met twee landschapskenmerken aangeven waarom de overstromingskans in het stroomgebied van de Geul groot is."),
  28: ([L], ["vasthouden", "infiltratie", "terrassen", "hermeandering", "vertragingstijd"],
       "Voor drie maatregelen aangeven hoe ze de waterafvoer in het stroomgebied van de Geul vertragen."),
 },
 "kaarten": [("zn", [25, 27]), ("hb", [25, 27])]},
"Winkelstad Alkmaar": {
 "labels": {"b21": "bron 21: winkelstad Alkmaar",
            "b22": "bron 22: winkelstraat ‘Laat’",
            "b23": "bron 23: regionale positie van Alkmaar"},
 "text": {"b23": "bron 23\nRegionale positie van Alkmaar"},
 "desc": {"b21": "Kaart 'Soorten winkels in Alkmaar' van de binnenstad (binnen de singels) en Overstad, met de straat "
                 "Laat. Legenda: dagelijkse winkels, modewinkels, woninginrichting en doe-het-zelfzaken, horeca, "
                 "cultuur en ontspanning, dienstverlening, ambachten, overige niet-dagelijkse winkels, leegstand. "
                 "Schaal 0 - 110 - 220 m.",
          "b22": "Twee foto's van de winkelstraat Laat: voor de transformatie een bestrate straat met veel geparkeerde "
                 "fietsen, na de transformatie een wandelgebied met bomen, groen en bankjes.",
          "b23": "Kaart van Noord-Holland met de winkelgebieden (rode cirkels, grootte naar "
                 "winkelvloeroppervlak) en concentraties grote winkels (blauwe ruiten) in o.a. Den Helder, Schagen, "
                 "Alkmaar, Heerhugowaard, Hoorn, Enkhuizen, Purmerend, Zaandam, Haarlem en Amsterdam, en de "
                 "belangrijkste wegen. Alkmaar heeft een van de grootste winkelgebieden in het noorden van de "
                 "provincie. Schaal 0 - 5 - 10 km."},
 "q": {
  29: ([L], ["historische binnenstad", "stadsplattegrond", "grachten", "ruimtelijke kenmerken", "kaart lezen"],
       "Twee ruimtelijke kenmerken geven waaraan je de historische binnenstad van Alkmaar herkent."),
  30: ([L], ["groeikern", "draagvlak", "drempelwaarde", "voorzieningenniveau", "redenering"],
       "Beredeneren waarom het aanwijzen van Alkmaar als groeikern de winkelfunctie van de binnenstad versterkte."),
  31: ([L], ["hittestress", "wateroverlast", "groenvoorziening", "klimaatadaptatie", "leefbaarheid"],
       "Twee manieren geven waarop groen in de Laat klimaatgevolgen vermindert en een negatief effect op leefbaarheid."),
  32: ([L], ["verzorgingsgebied", "reikwijdte", "regionaal schaalniveau", "bereikbaarheid", "kaart lezen"],
       "Met twee aanwijzingen uit de kaart aantonen dat Alkmaar profiteert van zijn regionale positie."),
 }},
}
