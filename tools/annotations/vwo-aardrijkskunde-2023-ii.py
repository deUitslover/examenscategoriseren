# Annotaties (STAP 1B, 3-4) voor VWO-AK-23-II-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/VWO-AK-23-II-O.pdf vwo-aardrijkskunde-2023-ii
# (bron 12a/12b: koppen op de liggende pagina 16, de twee kaarten op pagina 17 zonder tekstregels;
#  ak_build.py plakt een pagina met alleen figuren nu als vervolg onder de vorige bron)
#   python3 tools/ak_emit.py output/vwo-aardrijkskunde-2023-ii tools/annotations/vwo-aardrijkskunde-2023-ii.py
SOURCE = "VWO Aardrijkskunde 2023-II"
KPDF = "pdfs/VWO-AK-23-II-K.pdf"

S = "Samenhang en verscheidenheid in de wereld"
A = "De aarde als natuurlijk systeem; samenhangen en diversiteit"
G = "Afbakening en gebiedskenmerken (Zuid-Amerika)"
L = "Nationale en regionale vraagstukken"

KAARTEN = {
    "we": dict(page=2, slug="wereld", title="Wereld",
               desc="Wereld (Grote Bosatlas 56e editie, kaartblad 218/219), schaal 1: 75.000.000. Staatkundige wereldkaart "
                    "met landen, hoofdsteden en grote steden. De kaart toont de ligging van Democratische Republiek Congo "
                    "in Afrika ten opzichte van China, Europa en de Verenigde Staten."),
    "kl": dict(page=10, slug="aarde-klimaat", title="Aarde Klimaat",
               desc="Aarde Klimaat (Grote Bosatlas 55e editie, kaartblad 240A en C, 240B en D), schaal 1: 200.000.000. "
                    "Vier wereldkaarten: temperatuur en neerslag in januari, temperatuur en neerslag in juli, luchtdruk en "
                    "winden in januari, luchtdruk en winden in juli. Legenda o.a.: neerslag in mm, isothermen, hoge- en "
                    "lagedrukgebieden, overheersende windrichting. De kaarten tonen o.a. de neerslag in het zuidelijke deel "
                    "van Afrika in januari en de temperatuur- en windverschillen tussen het westen en het oosten van de "
                    "Verenigde Staten."),
    "vs": dict(page=6, slug="verenigde-staten-en-mexico", title="Verenigde Staten en Mexico",
               desc="Verenigde Staten en Mexico (Grote Bosatlas 56e editie, kaartblad 186/187), schaal 1: 18.500.000. "
                    "Natuurkundige overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen, staatsgrenzen en "
                    "verkeersverbindingen. De kaart toont Utah op het Colorado Plateau, de Colorado die uitmondt in de "
                    "Golf van California, de Rocky Mountains en Virginia aan de Atlantische kust."),
    "pt": dict(page=9, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 2e editie, kaartblad 220A), schaal 1: 90.000.000. Wereldkaart met de "
                    "lithosfeerplaten (o.a. Afrikaanse, Arabische, Somalische en Euraziatische plaat), plaatgrenzen "
                    "(oceanische rug, subductie, transformbreuk), bewegingsrichting van de platen, aardbevingen en "
                    "vulkanen. De kaart toont de Rode Zee tussen de Afrikaanse en de Arabische plaat, de Oost-Afrikaanse "
                    "riftzone en de Midden-Atlantische Rug."),
    "za": dict(page=4, rotate=90, slug="zuid-amerika", title="Zuid-Amerika",
               desc="Zuid-Amerika (Alcarta 2e editie, kaartblad 204/205), schaal 1: 36.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, meren, plaatsen en grenzen. De kaart toont "
                    "de noord-zuid lopende Andes langs de westkust en de ligging van La Paz hoog in de Andes in Bolivia."),
    "zn": dict(page=8, slug="zuid-nederland", title="Zuid-Nederland",
               desc="Zuid-Nederland (Grote Bosatlas 56e editie, kaartblad 22/23), schaal 1: 600.000. Topografische kaart "
                    "met hoogte, bodemgebruik, wegen, spoorwegen, plaatsen en waterwegen. De kaart toont de Maas van "
                    "Eijsden via Maastricht, Roermond en Well naar Grave, en Zuid-Limburg met Valkenburg, de Geul en de "
                    "Gulp."),
    "hb": dict(page=11, rotate=90, slug="nederland-actueel-hoogtebestand", title="Nederland Actueel hoogtebestand",
               desc="Nederland Actueel hoogtebestand (Grote Bosatlas 56e editie, kaartblad 15), schaal 1: 1.200.000. "
                    "Hoogtekaart van Nederland met de hoogte ten opzichte van NAP in meters (van -10 tot 350). De kaart "
                    "toont het heuvelland van Zuid-Limburg met de diep ingesneden dalen van de Geul en de Gulp."),
    "nl": dict(page=7, rotate=90, slug="nederland", title="Nederland",
               desc="Nederland (Alcarta 2e editie, kaartblad 14A). Staatkundige kaart van Nederland en omgeving met "
                    "provincies, plaatsen naar inwonertal, spoorwegen, autosnelwegen, hoofdwegen, luchthavens en "
                    "waterwegen. De kaart toont de ligging van Leiden tussen Den Haag, Amsterdam, Haarlem en Utrecht, "
                    "en van Dordrecht ten zuiden van Rotterdam."),
}

EX = {
"Kobalt uit Democratische Republiek Congo": {
 "labels": {"b1": "bron 1: kobalt in Democratische Republiek Congo",
            "b2": "bron 2: transportnetwerk in het zuidelijke deel van Afrika",
            "b3": "bron 3: mondiale kobalthandel uit informele mijnen"},
 "desc": {"b1": "Foto van een informele kobaltmijn in Lubumbashi met hopen gesteente en een mijnwerker.",
          "b2": "Kaart van het zuidelijke deel van Afrika met wegen, spoorwegen, het gebied met kobaltmijnen in het "
                "uiterste zuiden van Democratische Republiek Congo (rond Kolwezi en Lubumbashi), conflictgebieden, "
                "plaatsen en havens (Matadi, Dar Es Salaam, Beira, Durban, Walvisbaai); de wegen en spoorwegen lopen "
                "van het mijngebied naar de havens. Met inzetkaart van de ligging van het kaartfragment in Afrika.",
          "b3": "Wereldkaart van de kobalthandel uit informele mijnen: (1) export van kobalt uit informele mijnen van "
                "Democratische Republiek Congo naar China, (2) export van bewerkt kobalt naar Japan en Zuid-Korea, "
                "(3) export van batterijen en accu's naar de Europese Unie en het Verenigd Koninkrijk en de Verenigde "
                "Staten. Legenda: afzetmarkt eindproducten, handelscentrum, informele mijn, producent van "
                "halffabricaten, batterij- en accuproducent, raffinaderij."},
 "q": {
  1: ([S], ["afwenteling", "schaalniveau", "centrum-periferie", "grondstoffen", "kinderarbeid"],
      "Afwenteling in de kobalthandel op mondiaal en op een lager schaalniveau aangeven."),
  2: ([S], ["koloniale infrastructuur", "transportnetwerk", "regenseizoen", "grondstoffenexport", "kaart lezen"],
      "Kenmerken van een koloniale infrastructuur herkennen en uitleggen waarom transport in december-februari moeizaam is."),
  3: ([S], ["productieketen", "kwetsbaarheid", "centrumlanden", "wereldhandel", "redeneren"],
      "Beredeneren waarom centrumlanden een kwetsbare positie hebben in de mondiale kobalthandel."),
  4: ([S], ["afwenteling", "conflictregio", "multinationale ondernemingen", "duurzaamheid", "keurmerk"],
      "Maatregelen geven van overheid en techbedrijven om afwenteling en conflicten in de kobaltwinning te voorkomen."),
 },
 "kaarten": [("we", [1]), ("kl", [2])]},
"Mondiale bevolkingsontwikkeling": {
 "labels": {"b4": "bron 4: ontwikkeling van de wereldbevolking",
            "b5": "bron 5: bevolkingsontwikkeling per leeftijdsgroep van vier macroregio's"},
 "desc": {"b4": "Lijngrafiek van de wereldbevolking (in miljarden) van 1950 tot 2100: gemeten tot 2020, daarna het model "
                "van de Verenigde Naties met de mediaan (oplopend tot ongeveer 11 miljard in 2100), "
                "betrouwbaarheidsintervallen van 80% en 95% en de varianten +/- 0,5 kind.",
          "b5": "Vier grafieken (a tot en met d) van de bevolkingsomvang (in miljoenen) per leeftijdsgroep (0-14, 15-24, "
                "25-64, 65+) van 1950 tot 2100, met betrouwbaarheidsinterval 95%. Grafiek a heeft de grootste aantallen "
                "en een sterk stijgende groep 25-64; in grafiek b, c en d neemt de groep 65+ toe; de schaal verschilt "
                "per grafiek."},
 "q": {
  5: ([S], ["bevolkingsgroei", "vruchtbaarheidscijfer", "demografisch transitiemodel", "levensverwachting", "leeftijdsopbouw"],
      "Uitleggen waarom de wereldbevolking op termijn stabiliseert en voorlopig toch nog groeit."),
  6: ([S], ["onderwijs voor meisjes", "geboortecijfer", "sociaal-culturele dimensie", "perifere landen", "redeneren"],
      "Beredeneren hoe onderwijs voor meisjes de bevolkingsgroei afremt en waarom vrouwen toch veel kinderen krijgen."),
  7: ([S], ["leeftijdsopbouw", "demografisch transitiemodel", "macroregio's", "grafiek lezen", "vergrijzing"],
      "Grafieken van bevolkingsontwikkeling per leeftijdsgroep koppelen aan vier macroregio's."),
  8: ([S], ["demografische druk", "vergrijzing", "beroepsbevolking", "centrumlanden", "redeneren"],
      "Beredeneren welke invloed de bevolkingsontwikkeling in centrumlanden heeft op de demografische druk."),
 }},
"San Rafael Swell": {
 "labels": {"b6": "bron 6: San Rafael Swell",
            "b7": "bron 7: geologische dwarsdoorsnede van San Rafael Swell",
            "b8": "bron 8: klimaatgrafiek van Ferron, Utah"},
 "desc": {"b6": "Kaart van San Rafael Swell (roze gebied) met Ferron, Green River, Hanksville, de San Rafael rivier, "
                "Window Blind Peak, Goblin State Valley Park, snelwegen, wegen en de lijn A-B van de dwarsdoorsnede in "
                "bron 7; schaal 0-20-40 km. Inzetkaart van de ligging in het westen van de Verenigde Staten (Utah, Salt "
                "Lake City, San Francisco, Las Vegas) met hoogte in meters (0-200 tot 2.000-5.000). Daaronder een foto "
                "van Window Blind Peak in San Rafael Swell.",
          "b7": "Geologische dwarsdoorsnede van A (Ferron, Utah) naar B (San Rafael Desert), hoogte 0-200 m, met "
                "geplooide gesteentelagen boven pre-cambrisch gesteente en Window Blind Peak. Legenda: leisteen, "
                "zandsteen, conglomeraat, kalksteen, evaporieten (o.a. zout), graniet en metamorf gesteente.",
          "b8": "Klimaatgrafiek van Ferron, Utah met de maandelijkse neerslag in mm (staven, zeer laag) en de gemiddelde "
                "maximum- en minimumtemperatuur in °C (twee lijnen) van januari tot en met december; de temperaturen "
                "verschillen sterk tussen winter en zomer."},
 "q": {
  9: ([A], ["gesteentekringloop", "sedimentatie", "plooiing", "erosie en verwering", "dwarsdoorsnede"],
      "De fases van het ontstaan van San Rafael Swell in de juiste volgorde zetten."),
  10: ([A], ["isostasie", "opheffing", "erosie en verwering", "endogene processen", "oorzaak-gevolgrelatie"],
       "Uitleggen dat een gebied door isostatische opheffing ondanks erosie niet lager komt te liggen."),
  11: ([A], ["stroomgebied", "rivier", "sedimentatie", "kaart lezen"],
       "Met de atlas bepalen in welke zee het verweringspuin van San Rafael Swell wordt afgezet."),
  12: ([A], ["landklimaat", "woestijnklimaat", "maritieme invloed", "temperatuurverschil", "klimaatgrafiek lezen"],
       "Klimaatkenmerken van Utah geven en het temperatuurverschil met Virginia verklaren."),
 },
 "kaarten": [("vs", [11, 12]), ("kl", [12])]},
"De aarde over 200 miljoen jaar": {
 "labels": {"b9": "bron 9: de Wilsoncyclus",
            "b10": "bron 10: zonder vliegen naar Amerika",
            "b11": "bron 11: verschuiving van de continenten"},
 "desc": {"b9": "Schema van de zeven stappen (A tot en met G) in een Wilsoncyclus met blokdiagrammen: A = schild, "
                "B = riftzone, C = oceanisch bekken, D = subductiezone, E = sluitend oceanisch bekken, "
                "F = gebergtevorming, G = schiervlakte.",
          "b10": "Vier wereldkaartjes van gemodelleerde scenario's van de aarde over 200 miljoen jaar: Pangea Ultima, "
                 "Aurica, Novapangea en Amasia, met de ligging van de continenten.",
          "b11": "Vijf kaartjes van de verschuiving van de continenten: 225 miljoen jaar geleden (einde perm), 180 "
                 "miljoen jaar geleden (begin jura), 135 miljoen jaar geleden (begin krijt), 65 miljoen jaar geleden "
                 "(begin tertiair) en de tegenwoordige ligging, met de positie van Nederland. Legenda: AF Afrika, "
                 "AN Antarctica, AR Arabië, AU Australië, IN India, EA Eurazië, NA Noord-Amerika, ZA Zuid-Amerika."},
 "q": {
  13: ([A], ["platentektoniek", "plaatbeweging", "actualiteitsprincipe", "modellering", "Wilsoncyclus"],
       "Gegevens van platen noemen die nodig zijn voor een modellering en het actualiteitsprincipe uitleggen."),
  14: ([A], ["Wilsoncyclus", "subductiezone", "gebergtevorming", "supercontinent", "ijskap"],
       "De stap van de Wilsoncyclus bij de Grote Oceaan en de juiste toekomstscenario's aangeven."),
  15: ([A], ["riftzone", "divergente plaatgrens", "Rode Zee", "geologische tijdschaal", "plaatbeweging"],
       "Met de tektonische situatie bij de Rode Zee een geologische periode en tijdsduur bepalen."),
 },
 "kaarten": [("pt", [15])]},
"(Geen) water in Bolivia": {
 "labels": {"b12a-12b": "bron 12: temperatuur en neerslag in januari (12a) en in juli (12b)",
            "b13": "bron 13: zoetwatervoorziening in La Paz"},
 "text": {"b12a-12b": "bron 12a\nTemperatuur en neerslag in januari\nbron 12b\nTemperatuur en neerslag in juli"},
 "desc": {"b12a-12b": "Twee kaarten van Zuid-Amerika met de neerslag in mm (minder dan 25, 25-50, 50-100, 100-200, "
                      "200-300, 300 of meer) en isothermen, in januari (12a) en in juli (12b); met o.a. Caracas, "
                      "Bogotá, Guayaquil, Lima, La Paz, Santiago, Buenos Aires, Asunción, Manaus, Brasília en Rio de "
                      "Janeiro, de evenaar en de Steenbokskeerkring. Langs de Andes lopen de isothermen noord-zuid.",
          "b13": "Cirkeldiagram van de herkomst van zoet water in La Paz: regenwater (ongeveer drie kwart) en "
                 "smeltwater (ongeveer een kwart)."},
 "q": {
  16: ([G, A], ["isothermen", "geofactoren", "Andes", "reliëf", "temperatuur"],
       "De geofactor noemen die de noord-zuid richting van de isothermen in Bolivia bepaalt."),
  17: ([G], ["hoogteligging", "Andes", "landbouw", "klimaat", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom de omstandigheden hoog in de Andes gunstig waren voor de inheemse bevolking."),
  18: ([G], ["droogte", "landbouw", "kwetsbaarheid", "bnp per hoofd", "economische dimensie"],
       "Twee economische kenmerken van Bolivia geven waardoor de bevolking hard getroffen wordt door droogte."),
  19: ([G], ["gletsjers", "smeltwater", "zoetwatervoorziening", "klimaatverandering"],
       "Een fysisch-geografische oorzaak geven die de zoetwatervoorziening van La Paz bedreigt."),
  20: ([G], ["zoetwatervoorziening", "verstedelijking", "plattelandsontwikkeling", "duurzaamheid", "schaalniveau"],
       "Maatregelen op stads- en regionaal schaalniveau geven voor een duurzame zoetwatervoorziening van La Paz."),
 },
 "kaarten": [("za", [16, 19])]},
"Economische ontwikkeling in Zuid-Amerika": {
 "labels": {"b14": "bron 14: handelsbalans van vier landen in Zuid-Amerika",
            "b15": "bron 15: leeftijdsopbouw van vier landen in Zuid-Amerika (2021)",
            "b16": "bron 16: buitenlandse investeringen"},
 "desc": {"b14": "Vier lijngrafieken (Bolivia, Colombia, Ecuador en Peru) van de waarde van de handel (in miljarden "
                 "dollars) van 2009 tot 2019, met de export (doorgetrokken lijn) en de import (stippellijn).",
          "b15": "Vier bevolkingspiramides (Bolivia, Colombia, Ecuador en Peru, 2021): mannen en vrouwen per "
                 "leeftijdsgroep van 0-4 tot 100+, in % van de bevolking.",
          "b16": "Kaart van Zuid-Amerika met per land de buitenlandse investeringen in procenten van het bruto "
                 "binnenlands product, 2010-2019 (minder dan 1, 1-2, 2-4, 4-8, 8 of meer, geen gegevens), cirkels voor "
                 "Chinese investeringen en contracten in miljard euro, 2005-2015, en speciale economische zones."},
 "q": {
  21: ([G], ["handelsbalans", "exportvalorisatie", "toegevoegde waarde", "grondstofafhankelijkheid", "grafiek lezen"],
       "Bepalen welk land de grootste verslechtering van de handelsbalans had en de rol van exportvalorisatie beredeneren."),
  22: ([G, S], ["demografische transitie", "bevolkingspiramide", "geboortecijfer", "leeftijdsopbouw"],
       "Met bevolkingspiramides aantonen dat landen de demografische transitie doorliepen en het laagste geboortecijfer bepalen."),
  23: ([G], ["buitenlandse investeringen", "invloed van China", "kaart lezen", "juist/onjuist"],
       "Uitspraken over Chinese investeringen in Zuid-Amerika beoordelen."),
  24: ([G], ["neoliberaal beleid", "sociale ongelijkheid", "populisme", "economische ontwikkeling"],
       "Uitleggen hoe neoliberaal beleid groei stimuleert, welke kritiek er is en welke stroming opkomt."),
 }},
"Code rood in Zuid-Limburg": {
 "labels": {"b17": "bron 17: overstromingen in Zuid-Limburg",
            "b18": "bron 18: afvoergrafieken van Eijsden, Roermond, Well en Grave tussen 13 en 18 juli",
            "b19": "bron 19: wateroverlast in Zuid-Limburg"},
 "text": {"b17": "bron 17\nOverstromingen in Zuid-Limburg\nOp 14 en 15 juli 2021 kregen Zuid-Limburg en de aangrenzende "
                 "delen van België en Duitsland te maken met ernstige overstromingen. Tussen 13 en 15 juli viel lokaal 80 "
                 "tot 180 mm regen. Doordat er zoveel regen in korte tijd viel, stroomden waterbuffers en beken over. Op "
                 "het hoogtepunt stroomde er in sommige beken ruim 30 keer zoveel water als normaal. Ook het waterpeil in "
                 "de Maas steeg. Bij het meetpunt in Maastricht werd een afvoer van 3.260 m³/s gemeten. Dat is 500 m³/s "
                 "meer dan tijdens de overstromingen in 1993 en 1995.\n"
                 "Afvoer van de Maas bij Maastricht\n"
                 "Grafiek van de afvoer van de Maas bij Maastricht (m³/s, 0-3.500) van 11 tot en met 19 juli 2021, met "
                 "grenslijnen voor extreme afvoer, hoge afvoer, verhoogde afvoer, normale afvoer en verlaagde afvoer; de "
                 "afvoer piekt op 16 juli boven de 3.000 m³/s."},
 "desc": {"b18": "Kaart van de Maas in Limburg en Oost-Brabant met Eijsden, Roermond, Well en Grave (schaal 0-20-40 km), en "
                 "vier grafieken (a tot en met d) van de waterstand in meter boven NAP van dinsdag tot zondag, met "
                 "gemeten gegevens en verwachting; de stijging is +2,4 meter (a), +4 meter (b), +4,3 meter (c) en "
                 "+6 meter (d).",
          "b19": "Kaart van Zuid-Limburg met de Maas, de Geul en de Gulp, het stroomgebied Geul / Gulp, snelwegen en "
                 "getroffen plaatsen (o.a. Meerssen, Valkenburg, Gulpen, Wittem, Eijsden, Maastricht), het afgesloten "
                 "deel van de snelweg en Hoensbroek, Heerlen en Vaals; schaal 0-3,5-7 km."},
 "q": {
  25: ([L], ["debiet", "piekafvoer", "afvoer", "Maas", "grafiek lezen"],
       "Het begrip debiet en het begrip piekafvoer herkennen in een afvoergrafiek van de Maas."),
  26: ([L], ["stroomopwaarts", "stroomafwaarts", "Maas", "afvoergolf", "kaart lezen"],
       "Afvoergrafieken van plaatsen aan de Maas in volgorde van stroomopwaarts naar stroomafwaarts zetten."),
  27: ([L], ["Ruimte voor de Rivier", "beekdal", "insnijding", "waterbeleid", "oorzaak-gevolgrelatie"],
       "Een politieke en een natuurlijke reden geven waarom bij de Geul en de Gulp weinig maatregelen zijn genomen."),
  28: ([L], ["hoogwatertunnel", "wateroverlast", "schaalniveau", "integraal waterbeheer", "argumenteren"],
       "Een argument voor een hoogwatertunnel op lokale schaal en een argument ertegen op hogere schaal geven."),
 },
 "kaarten": [("zn", [26, 27, 28]), ("hb", [27, 28])]},
"Universiteitsstad Leiden": {
 "labels": {"b20": "bron 20: centrale plaatsen en verzorgingsgebieden",
            "b21": "bron 21: Leiden, European City of Science 2022",
            "b22": "bron 22: studenten en opleidingsniveau in Leiden"},
 "desc": {"b20": "Kaart van Nederland (bron: Atlas van Nederland) met centrale plaatsen: primair regionaal centrum met "
                 "tevens nationale functie op bepaald gebied, overige primaire regionale centra, secundair regionaal "
                 "centrum, complementaire centra en tertiair regionaal centrum, en de grenzen van primaire, secundaire en "
                 "tertiaire verzorgingsgebieden. Leiden ligt tussen Den Haag en Amsterdam en is geen primair regionaal "
                 "centrum; Dordrecht wel. Noot: Complementaire centra: de voorzieningen die kenmerkend zijn voor een "
                 "primair regionaal centrum zijn verdeeld over twee of meer steden, die elkaar aanvullen bij het "
                 "verrichten van de functie van regionale hoofdstad.",
          "b21": "Kaart van Nederland met de universiteitssteden, waaronder Leiden; schaal 0-45-90 km.",
          "b22": "Vier diagrammen: lijngrafiek van het aantal internationale WO-studenten in Leiden 2012-2019 (stijgend); "
                 "cirkeldiagram van het opleidingsniveau van de bevolking van Leiden (laag 20%, "
                 "midden 33%, hoog 47%); staafdiagram 'studeert in Leiden en woont elders' (WO 19.685, HBO 8.994) en "
                 "'studeert in Leiden en woont in Leiden' (WO 9.380 en een klein aantal HBO), aantal (x 1.000)."},
 "q": {
  29: ([L], ["centrale plaatsen", "reikwijdte", "verzorgingsgebied", "internationale studenten", "juist/onjuist"],
       "Uitspraken over centrale plaatsen en studenten in Leiden beoordelen."),
  30: ([L], ["centrale plaatsen", "verzorgingsgebied", "voorzieningen", "Randstad", "redeneren"],
       "Beredeneren waarom Leiden geen en Dordrecht wel een primair regionaal centrum is."),
  31: ([L], ["sociale cohesie", "studenten", "leefbaarheid", "redeneren"],
       "Beredeneren hoe veel studenten zowel positief als negatief kunnen uitwerken op de sociale cohesie."),
  32: ([L], ["Structuurvisie", "Randstad", "kenniseconomie", "internationale concurrentie", "ruimtelijk beleid"],
       "Beredeneren dat de ontwikkelingen in Leiden aansluiten bij het ruimtelijk beleid voor de Randstad."),
 },
 "kaarten": [("nl", [29])]},
}
