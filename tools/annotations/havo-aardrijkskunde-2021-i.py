# Annotaties (STAP 1B, 3-4) voor HAVO-AK-21-I-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/HAVO-AK-21-I-O.pdf havo-aardrijkskunde-2021-i --bron-at 3:3 --tail 3@525
#   (--bron-at 3:3: de kop "bron 3 − Diagrammen ..." staat op één regel met een niet-vet
#    streepje en wordt anders niet als bronkop herkend; --tail 3@525: de antwoordtabel
#    onder vraag 3 hoort bij vraag 3)
#   python3 tools/ak_emit.py output/havo-aardrijkskunde-2021-i tools/annotations/havo-aardrijkskunde-2021-i.py
SOURCE = "HAVO Aardrijkskunde 2021-I"
KPDF = "pdfs/HAVO-AK-21-I-K.pdf"

W = "Samenhangen en verschillen in de wereld"
A = "Samenhangen en verschillen op aarde"
G = "Gebiedskenmerken"
L = "Nationale en regionale vraagstukken"

# page = 0-based index in the -K.pdf
KAARTEN = {
    "lz": dict(page=10, slug="aarde-landschapszones", title="Aarde Landschapszones",
               desc="Aarde Landschapszones (Alcarta 1e editie, kaartblad 230B), schaal 1: 90.000.000. Legenda: polaire zone "
                    "(ijswoestijn; toendra en arctische woestijn), boreale zone (boreaal naaldbos), gematigde zone (zomergroen "
                    "bos), subtropische zone (struikgewas; subtropisch vochtig bos), semi-aride en aride zone (o.a. steppe; "
                    "woestijn en halfwoestijn), tropische zone (droge savanne; vochtige savanne; tropisch regenwoud), "
                    "hotspots van biodiversiteit en weerstations. De wereldkaart toont de zes landschapszones op aarde."),
    "pt": dict(page=7, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 1e editie, kaartblad 218A), schaal 1: 90.000.000. Legenda o.a.: plaatgrenzen "
                    "(oceanische rug, trog/subductie, transforme plaatgrens, slenk), beweging van platen met richting en snelheid, "
                    "aardbevingen en vulkanen. De wereldkaart toont de tektonische platen met hun namen, zoals de Pacifische plaat "
                    "en de Noord-Amerikaanse plaat, en de soorten plaatgrenzen."),
    "kz": dict(page=8, slug="aarde-klimaatgebieden-zeestromen", title="Aarde Klimaatgebieden / Zeestromen",
               desc="Aarde Klimaatgebieden / Zeestromen (Alcarta 1e editie, kaartblad 222B), schaal 1: 90.000.000. Legenda: "
                    "klimaatgebieden volgens Köppen/Geiger: poolklimaten (EF, EH, ET), continentale klimaten (Dw, Df), maritieme "
                    "klimaten (Cw, Cs, Cf), droge klimaten (BS, BW), tropische klimaten (Aw, Af); zeestromen in de winter "
                    "(noordelijk halfrond): warm, koel, koud, met snelheid in zeemijlen per 24 uur en bestendigheid in procenten; "
                    "pakijs in de winter; weerstations. De kaart toont de klimaatgebieden en de zeestromen op aarde."),
    "kl": dict(page=9, slug="aarde-klimaat", title="Aarde Klimaat",
               desc="Aarde Klimaat (Grote Bosatlas 55e editie, kaartblad 240A-D), schaal 1: 200.000.000. Vier kaarten: "
                    "temperatuur en neerslag in januari en in juli (neerslag in mm, isothermen) en luchtdruk en winden in januari "
                    "en in juli. Legenda luchtdruk en winden: gebied met hoge luchtdruk, gebied met lage luchtdruk, isobaar "
                    "(hPa), bestendige wind, veranderlijke wind, plaatselijke wind, gebied met veelvuldig optredende windstilte "
                    "(stiltegordel). De kaarten tonen o.a. de ligging van de luchtdrukgebieden, de passaten en de verschuiving "
                    "van de lagedrukgordel rond de evenaar tussen januari en juli."),
    "vs": dict(page=5, slug="verenigde-staten", title="Verenigde Staten",
               desc="Verenigde Staten (Grote Bosatlas 55e editie, kaartblad 204/205), schaal 1: 17.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, meren, plaatsen, verkeer en grenzen. De kaart toont "
                    "o.a. de Sierra Nevada, het Great Basin en de kust van California."),
    "br": dict(page=4, slug="brazilie", title="Brazilië",
               desc="Brazilië (Grote Bosatlas 55e editie, kaartblad 226), schaal 1: 20.000.000. Natuurkundige overzichtskaart "
                    "met hoogte- en dieptekleuren, rivieren (met waterval of stroomversnelling), stuwdammen en stuwmeren, "
                    "deelstaten, plaatsen, wegen en grenzen. De kaart toont o.a. het Amazonebekken met de Amazone en de "
                    "Rio Negro bij Manaus, het Hoogland van Brazilië en de deelstaat Mato Grosso."),
    "sg": dict(page=11, slug="aarde-stroomgebieden-en-oceanen", title="Aarde Stroomgebieden en oceanen",
               desc="Aarde Stroomgebieden en oceanen (Alcarta 1e editie, kaartblad 220A), schaal 1: 90.000.000, met een "
                    "diagram van het debiet van grote rivieren. Legenda o.a.: stroomgebieden per oceaan, waterscheidingen, "
                    "afvoerloze gebieden en meetstations. De kaart toont de stroomgebieden van de grote rivieren, waaronder "
                    "het zeer grote stroomgebied van de Amazone."),
    "bg": dict(page=12, slug="nederland-bodemgebruik-1900-en-2012", title="Nederland Bodemgebruik 1900 en 2012",
               desc="Nederland Bodemgebruik 1900 en 2012 (Alcarta 1e editie, kaartblad 24/25), twee kaarten, schaal 1: 1.500.000. "
                    "Legenda o.a.: bebouwing, akkerland, grasland, loofbos, naaldbos, heide en hoogveen, rietmoeras, water, "
                    "stuifzanden en zandplaten. De kaarten laten zien dat tussen 1900 en 2012 de bebouwing en het bos zijn "
                    "toegenomen en de heide en moerassen grotendeels zijn verdwenen."),
    "rvdr": dict(page=13, slug="nederland-ruimte-voor-de-rivier", title="Nederland Ruimte voor de Rivier",
                 desc="Nederland Ruimte voor de Rivier (Grote Bosatlas 55e editie, kaartblad 42A), schaal 1: 750.000. Legenda: "
                      "basispakket, alternatieven, aanvullende maatregelen en depots: nieuw te graven hoogwatergeul, "
                      "zomerbedverlaging, kribverlaging en langsdammen, ontpoldering, plangebied dijkverbetering, "
                      "uiterwaardvergraving, berging, dijkverlegging, obstakelverwijdering. De kaart toont de maatregelen van "
                      "het programma Ruimte voor de Rivier langs Rijn, Waal, IJssel, Lek en Maas."),
}

EX = {
"Burkina Faso, Frankrijk en Vietnam": {
 "labels": {"b1": "bron 1: Burkina Faso en Vietnam: voormalige koloniën van Frankrijk",
            "b2": "bron 2: indicatoren van Burkina Faso, Frankrijk en Vietnam",
            "b3": "bron 3: diagrammen van Burkina Faso, Frankrijk en Vietnam"},
 "text": {"b2": "bron 2\nIndicatoren van Burkina Faso, Frankrijk en Vietnam\n"
                "Tabel met de kolommen Burkina Faso | Frankrijk | Vietnam.\n"
                "belangrijkste exportproducten in % van de totale exportwaarde (2017): "
                "Burkina Faso: edelstenen en edelmetalen: 78,5%, katoen: 8,3%, ertsen: 5,8% | "
                "Frankrijk: auto's: 19,6%, machines: 19,6%, medicijnen: 6% | "
                "Vietnam: elektronica: 44%, textiel: 10,9%, schoenen: 8%\n"
                "belangrijkste exportbestemmingen in % van de totale exportwaarde (2017): "
                "Burkina Faso: Zwitserland: 44,9%, India: 15,6%, Zuid-Afrika 11,3% | "
                "Frankrijk: Duitsland: 14,8%, Spanje: 7,7%, Italië: 7,5% | "
                "Vietnam: Verenigde Staten: 20,1%, China: 14,5%, Japan: 8%\n"
                "urbanisatietempo (2015-2020): Burkina Faso 5,29% | Frankrijk 0,76% | Vietnam 2,59%"},
 "desc": {"b1": "Wereldkaart met de ligging van Frankrijk, Burkina Faso en Vietnam.",
          "b3": "Drie cirkeldiagrammen van de verdeling van de beroepsbevolking (2017) over de primaire, secundaire en "
                "tertiaire sector (diagram 1: 15%, 33%, 52%; diagram 2: 31%, 24%, 45%; diagram 3: 2%, 20%, 78%) en drie "
                "bevolkingspiramides van de leeftijdsopbouw in 2017 (diagram 4, 5 en 6), zonder landnamen."},
 "q": {
  1: ([W], ["wereldsysteem", "semi-periferie", "centrum-periferie", "exportproducten", "industrialisatie"],
      "Met indicatoren aangeven waaruit blijkt dat Vietnam een andere positie in het wereldsysteem heeft gekregen dan Burkina Faso."),
  2: ([W], ["kolonialisme", "exploitatiekolonie", "officiële taal", "culturele identiteit", "etnische groep"],
      "Beredeneren waarom door de kolonisatie Frans de officiële taal werd in Burkina Faso, maar niet in Vietnam."),
  3: ([W], ["beroepsbevolking", "sectorstructuur", "leeftijdsopbouw", "bevolkingspiramide", "diagram lezen", "demografische transitie"],
      "Cirkeldiagrammen van de beroepsbevolking en bevolkingspiramides koppelen aan Burkina Faso, Frankrijk en Vietnam."),
  4: ([W], ["globalisering", "ligging", "landlocked", "zeehaven", "wereldhandel"],
      "Twee oorzaken geven waardoor de ligging van Burkina Faso in de globaliserende wereld minder gunstig is dan die van Vietnam."),
 }},
"Globalisering in de bosbouw": {
 "labels": {"b4": "bron 4: afwenteling",
            "b5": "bron 5: jaarlijkse verandering in bosgebied (1990-2015)"},
 "desc": {"b5": "Wereldkaart met per land de jaarlijkse verandering in bosgebied tussen 1990 en 2015. Legenda: netto-aanwinst "
                "in km²/jaar (500 - 2.500, 2.500 - 5.000, meer dan 5.000), netto-verlies in km²/jaar (500 - 2.500, "
                "2.500 - 5.000, meer dan 5.000), weinig verandering."},
 "kaarten": [("lz", [5])],
 "q": {
  5: ([A], ["landschapszones", "aride zone", "polaire zone", "bosgroei", "kaart lezen"],
      "De twee landschapszones zonder bos noemen en uitleggen waardoor daar geen bos groeit."),
  6: ([W], ["centrum-periferie", "ruimtelijke afwenteling", "ontbossing", "kaart lezen", "wereldsysteem"],
      "Aangeven dat een kaart van bosverandering een centrum-periferiepatroon toont, maar ruimtelijke afwenteling niet aantoont."),
  7: ([W], ["BRIC-landen", "bosgebied", "ontbossing", "kaart lezen"],
      "Op een kaart het BRIC-land aanwijzen waar de ontwikkeling in bosgebied tegengesteld is aan die in de andere drie."),
  8: ([W, A], ["ontbossing", "dimensies", "economische dimensie", "politieke dimensie", "sociaal-culturele dimensie", "Afrika"],
      "Een economische, een politieke en een sociaal-culturele reden geven voor de grootschalige ontbossing in Afrika."),
 }},
"Goudkoorts in California": {
 "labels": {"b6": "bron 6: Goudkoorts in California vanaf 1848",
            "b7": "bron 7: locatie van de goudvelden in California, Verenigde Staten",
            "b8": "bron 8: Lake Tahoe"},
 "desc": {"b6": "Afbeelding van de voorkant van een boekje uit de tijd van de goldrush: 'An account of California and the "
                "wonderful gold regions'.",
          "b7": "Hoogtekaart van California met Redding, Sacramento, San Francisco, Coloma, Lake Tahoe en Reno, de Coast Ranges, "
                "de Sacramento-rivier en de American River. Legenda: hoogte in meters (0 - 200, 200 - 500, 500 - 1.000, "
                "1.000 - 2.000, 2.000 - 5.000), Noordelijke Californische goudvelden, Sierra Nevada goudvelden.",
          "b8": "Foto van Lake Tahoe, een meer in een afgevlakt landschap met brede dalen in de Sierra Nevada."},
 "kaarten": [("pt", [9]), ("kz", [12]), ("vs", [12])],
 "q": {
  9: ([A], ["subductie", "tektonische platen", "transforme plaatgrens", "gebergtevorming", "platentektoniek"],
      "De platen noemen die bij het ontstaan van de Sierra Nevada door subductie betrokken waren en het huidige type plaatgrens."),
  10: ([A], ["endogene processen", "exogene processen", "gebergtevorming", "erosie", "sedimentatie", "goud"],
       "In stappen beschrijven hoe door endogene en exogene processen gouddeeltjes bij Coloma terecht zijn gekomen."),
  11: ([A], ["glaciale erosie", "gletsjers", "dalvorm", "erosie"],
       "Aangeven door welke vorm van erosie het afgevlakte landschap met brede dalen bij Lake Tahoe is ontstaan."),
  12: ([A], ["klimaten van Köppen", "Cs-klimaat", "BW-klimaat", "regenschaduw", "lijzijde", "kaart lezen"],
       "De klimaten ten westen en ten oosten van de Sierra Nevada noemen en het verschil verklaren met de ligging aan de lijzijde."),
 }},
"De langste zeilwedstrijd ter wereld": {
 "labels": {"b9": "bron 9: de route van de Volvo Ocean Race 2017 / 2018",
            "b10": "bron 10: zuidelijk deel van de route tijdens de tweede etappe",
            "b11": "bron 11: de Tafelberg bij Kaapstad",
            "b12": "bron 12: de klimaatgrafieken van Alicante, Hongkong, Auckland en Göteborg"},
 "desc": {"b9": "Wereldkaart met de route van de Volvo Ocean Race in 11 etappes langs Alicante, Lissabon, Kaapstad, Melbourne, "
                "Hongkong, Guangzhou-Shenzhen, Auckland, Itajaí, Newport, Cardiff, Göteborg en Den Haag.",
          "b10": "Kaart van de Atlantische Oceaan tussen Zuid-Amerika en Afrika met de route van Lissabon naar Kaapstad. "
                 "Legenda: voorgestelde route, werkelijk gevaren route van elk zeilschip.",
          "b11": "Foto van de Tafelberg bij Kaapstad met een zeilschip op de voorgrond.",
          "b12": "Vier klimaatgrafieken (a, b, c en d) met de neerslag per maand in mm (staafjes) en de temperatuur in °C "
                 "(lijn), zonder plaatsnamen."},
 "kaarten": [("kl", [14]), ("kz", [14, 16])],
 "q": {
  13: ([A], ["zeestromen", "luchtstromen", "warmtetransport", "corioliseffect", "juist/onjuist"],
       "Stellingen over zee- en luchtstromen beoordelen als juist of onjuist."),
  14: ([A], ["zeestromen", "passaat", "windsystemen", "luchtdruk", "kaart lezen"],
       "Verklaren waarom zeilers sneller zijn langs de kust van Zuid-Amerika dan langs de zuidwestkust van Afrika door winden en zeestromen."),
  15: ([A], ["gesteenten", "stollingsgesteente", "sedimentgesteente", "graniet", "zandsteen"],
       "Aangeven tot welke hoofdgroep van gesteenten graniet en zandsteen behoren."),
  16: ([A], ["klimaatgrafiek lezen", "klimaten van Köppen", "zuidelijk halfrond", "moesson", "kaart lezen"],
       "Vier klimaatgrafieken koppelen aan Alicante, Hongkong, Auckland en Göteborg."),
 }},
"Soja en vlees uit Brazilië": {
 "labels": {"b13": "bron 13: de productie van soja en vlees in Brazilië",
            "b14": "bron 14: de kosten van het produceren van varkensvlees in twee regio's in Brazilië en verschillende landen in 2016",
            "b15": "bron 15: sojabonenplantage in Mato Grosso"},
 "desc": {"b13": "Foto: ontbossing voor de landbouw in Mato Grosso (luchtfoto van brandend regenwoud naast een akker).",
          "b14": "Gestapeld staafdiagram met de kosten van het produceren van varkensvlees in £/kg in 2016 voor Brazilië "
                 "(Mato Grosso en Santa Catarina), Canada, Frankrijk, Duitsland, Groot-Brittannië, Italië, Nederland, Spanje, "
                 "Zweden en de Verenigde Staten. Legenda: kosten veevoer; afschrijving, overheadkosten en variabele kosten; "
                 "arbeidskosten. MG = Mato Grosso, SC = Santa Catarina. Kosten veevoer: BRA (MG) 0,63, BRA (SC) 0,90, "
                 "CAN 0,67, FRA 0,70, DUI 0,69, GB 0,75, ITA 0,99, NL 0,70, SPA 0,76, ZWE 0,74, USA 0,56.",
          "b15": "Foto van een grote sojabonenplantage in Mato Grosso."},
 "kaarten": [("br", [18])],
 "q": {
  17: ([G], ["beeldvorming", "stereotype", "mental map", "grootgrondbezit", "Amazonegebied"],
       "Het begrip voor een eenzijdig beeld van het Amazonegebied noemen en aangeven wie de 'machtige heren' zijn."),
  18: ([G], ["sojateelt", "veevoer", "schaalvergroting", "transportkosten", "Mato Grosso", "kaart lezen"],
       "Twee oorzaken geven van de lage prijs van veevoer in Mato Grosso."),
  19: ([G, W], ["vleesconsumptie", "welvaartsgroei", "biodiversiteit", "ontbossing", "sojateelt", "redenering"],
       "Een oorzaak van de mondiale toename van de vleesconsumptie geven en beredeneren hoe dit de biodiversiteit in Brazilië verkleint."),
  20: ([G], ["good governance", "corruptie", "bureaucratie", "handhaving", "boycot"],
       "Twee redenen geven waarom het in Brazilië moeilijk is om tot good governance te komen."),
 }},
"Het stroomgebied van de Amazone": {
 "labels": {"b16": "bron 16: de samenvloeiing van de Amazone en de Rio Negro",
            "b17": "bron 17: satellietbeeld van de Juruá, een zijrivier van de Amazone",
            "b18": "bron 18: stuwdammen in het Amazonegebied (2016)"},
 "desc": {"b16": "Luchtfoto van de samenvloeiing van de lichtbruine Amazone en de donkere Rio Negro.",
          "b17": "Satellietbeeld van de meanderende Juruá met vier hoefijzervormige meren, aangeduid met de letters a, b, c en d.",
          "b18": "Kaart van het Amazonegebied in Brazilië en de buurlanden met de Amazone, Manaus, Brasília, São Paulo en "
                 "Rio de Janeiro. Legenda: stuwdam, stuwdam in aanleg, geplande stuwdam."},
 "kaarten": [("sg", [21]), ("kz", [21]), ("br", [22, 25]), ("kl", [23])],
 "q": {
  21: ([G, A], ["debiet", "stroomgebied", "neerslag", "tropisch regenklimaat", "Amazone", "kaart lezen"],
       "De twee factoren geven waardoor de Amazone bij de monding het grootste debiet van alle rivieren heeft."),
  22: ([G], ["kaart lezen", "windrichting", "luchtfoto", "Amazone", "Rio Negro"],
       "Met een kaart bepalen in welke richting de foto van de samenvloeiing van de Amazone en de Rio Negro is gemaakt."),
  23: ([G, A], ["ITCZ", "lagedrukgebied", "regiem", "neerslag", "oorzaak-gevolgrelatie"],
       "Met de ligging van luchtdrukgebieden uitleggen waarom de Rio Negro in juni-augustus het meeste water afvoert."),
  24: ([G, A], ["meanders", "hoefijzermeer", "erosie en sedimentatie", "satellietbeeld lezen", "Amazonegebied"],
       "Op een satellietbeeld vier hoefijzervormige meren langs de Juruá van oud naar jong ordenen."),
  25: ([G], ["stuwdammen", "hydro-elektriciteit", "debiet", "verval", "Amazone"],
       "Twee fysisch-geografische oorzaken geven waardoor in de Amazone zelf geen stuwdammen zijn aangelegd."),
 }},
"De Noord/Zuidlijn": {
 "labels": {"b19": "bron 19: Noord/Zuidlijn in Amsterdam",
            "b20": "bron 20: overzichtskaart Amsterdam",
            "b21": "bron 21: metrostation Amsterdam-Noord"},
 "desc": {"b19": "Kaart: Amsterdam, metrolijnen en treinverbindingen, met de metrolijnen 50 (Isolatorweg-Gein), 51 (Centraal "
                 "Station-Westwijk), 52 (Noord-Zuid), 53 (Centraal Station-Gaasperplas) en 54 (Centraal Station-Gein), "
                 "metrohaltes, NS-stations en spoorlijnen.",
          "b20": "Overzichtskaart van Amsterdam met Zaandam, Amsterdam-Noord, Amsterdam-Centrum, Nieuw-West, Zuid-Oost, "
                 "Amstelveen, Diemen, Weesp en Schiphol. Legenda: treinstation, spoorlijn, snelweg, vliegveld, bebouwing.",
          "b21": "Luchtfoto van metrostation Amsterdam-Noord met de omliggende wijken."},
 "q": {
  26: ([L], ["bereikbaarheid", "metro", "infrastructuur", "kaart lezen", "openbaar vervoer"],
       "Met een kaart twee oorzaken geven waardoor de Noord/Zuidlijn de bereikbaarheid van Amsterdam-Noord heeft verbeterd."),
  27: ([L], ["woonomgeving", "leefbaarheid", "bereikbaarheid", "drukte", "argumenten voor en tegen"],
       "Een argument voor en een argument tegen de stelling geven dat de Noord/Zuidlijn de woonomgeving in het centrum heeft verbeterd."),
  28: ([L], ["gentrification", "bereikbaarheid", "woningprijzen", "verdringing", "bewonerskenmerken"],
       "Uitleggen waarom de Noord/Zuidlijn gentrification rond station Noord kan versterken en waarom dat ongunstig is voor huidige bewoners."),
  29: ([L], ["knooppunt", "stationsgebied", "bereikbaarheid", "werkgelegenheid", "openbaar vervoer"],
       "Het station aan de Noord/Zuidlijn noemen dat kan uitgroeien tot een van de grootste stations van Nederland en twee redenen geven."),
 }},
"Ruimte voor de Rivier": {
 "labels": {},
 "kaarten": [("bg", [30]), ("rvdr", [32, 33])],
 "q": {
  30: ([L], ["regiem", "bodemgebruik", "verstening", "infiltratie", "piekafvoer", "oorzaak-gevolgrelatie"],
       "Uitleggen hoe het veranderde bodemgebruik in Nederland heeft geleid tot een onregelmatiger regiem van de grote rivieren."),
  31: ([L], ["dijkverzwaring", "binnendijks", "uiterwaarden", "doorstroming", "waterveiligheid"],
       "De reden geven waarom dijkverzwaringen zoveel mogelijk binnendijks worden gedaan."),
  32: ([L], ["kribben", "kribverlaging", "Ruimte voor de Rivier", "scheepvaart", "waterafvoer"],
       "Aangeven waarom vroeger kribben zijn aangelegd en waarom ze in het programma Ruimte voor de Rivier zijn verlaagd."),
  33: ([L], ["uiterwaardvergraving", "dijkverzwaring", "belangengroepen", "landbouw", "natuurontwikkeling"],
       "Uitleggen waarom boeren de voorkeur geven aan dijkverzwaring en natuurorganisaties aan uiterwaardvergraving."),
 }},
}
