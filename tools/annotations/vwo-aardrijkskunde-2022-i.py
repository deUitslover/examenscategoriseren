# Annotaties (STAP 1B, 3-4) voor VWO-AK-22-I-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/VWO-AK-22-I-O.pdf vwo-aardrijkskunde-2022-i
# (bron 2 staat op een liggende pagina met de kop/voettekst gedraaid in de zijmarges;
#  ak_build.side_strips() laat die weg)
#   python3 tools/ak_emit.py output/vwo-aardrijkskunde-2022-i tools/annotations/vwo-aardrijkskunde-2022-i.py
SOURCE = "VWO Aardrijkskunde 2022-I"
KPDF = "pdfs/VWO-AK-22-I-K.pdf"

S = "Samenhang en verscheidenheid in de wereld"
A = "De aarde als natuurlijk systeem; samenhangen en diversiteit"
G = "Afbakening en gebiedskenmerken (Zuid-Amerika)"
L = "Nationale en regionale vraagstukken"

KAARTEN = {
    "wn": dict(page=2, slug="wereld-natuurkundig", title="Wereld Natuurkundig",
               desc="Wereld Natuurkundig (Alcarta 1e editie, kaartblad 214/215), schaal 1: 75.000.000. Natuurkundige "
                    "wereldkaart met hoogte- en dieptekleuren, gebergten, rivieren, landijs en bergtoppen. De kaart toont de "
                    "ligging en de omgeving van de Seven Summits (o.a. Aconcagua, Denali, Kilimanjaro, Puncak Jaya)."),
    "mzp": dict(page=15, slug="middellandse-zeegebied-platentektoniek-en-verschuiving-van-de-continenten",
                title="Middellandse Zeegebied Platentektoniek / Aarde Verschuiving van de continenten",
                desc="Twee kaarten op één pagina. Middellandse Zeegebied Platentektoniek (Alcarta 1e editie, kaartblad 122B), "
                     "schaal 1: 20.000.000: fasen van gebergtevorming, geologische bouw (o.a. "
                     "precambrium, hercynisch, alpien), vulkanisch gebied, oceanische en continentale korst en plaatgrenzen "
                     "(o.a. actieve subductie, opheffing, transforme en divergente plaatgrenzen) rond de Afrikaanse, "
                     "Euraziatische en Arabische plaat. Aarde Verschuiving van de continenten (Grote Bosatlas 55e "
                     "editie, kaartblad 239A): vijf wereldkaartjes van 225 miljoen jaar geleden tot nu, met de Tethyszee en "
                     "de verschuiving van de continenten."),
    "kl": dict(page=13, slug="aarde-klimaat", title="Aarde Klimaat",
               desc="Aarde Klimaat (Grote Bosatlas 55e editie, kaartblad 240A-D), vier wereldkaarten: temperatuur en "
                    "neerslag in januari, temperatuur en neerslag in juli, luchtdruk en winden in januari, luchtdruk en "
                    "winden in juli. Legenda o.a.: neerslag in mm, isothermen, hoge- en lagedrukgebieden, overheersende "
                    "windrichting, ITCZ. De kaarten tonen o.a. het lagedrukgebied en de moesson boven Zuid-Azië in juli."),
    "zp": dict(page=8, slug="zuidpoolgebied", title="Zuidpoolgebied",
               desc="Zuidpoolgebied (Alcarta 1e editie, kaartblad 213D), schaal 1: 36.000.000. Kaart van Antarctica met "
                    "landijs (ijskap), shelfijs, pakijs, hoogte en de diepte van de omringende oceaan, met een "
                    "klimaatdiagram. De kaart toont de dikke ijskap op Antarctica, waar Mount Vinson ligt."),
    "zan": dict(page=5, rotate=90, slug="zuid-amerika-natuurkundig", title="Zuid-Amerika Natuurkundig",
                desc="Zuid-Amerika Natuurkundig (Grote Bosatlas 55e editie, kaartblad 220). Natuurkundige overzichtskaart met "
                     "hoogte- en dieptekleuren, rivieren, meren en plaatsen. De kaart toont het reliëf in het stroomgebied van "
                     "de Amazone: de Andes in het zuidwesten en het Hoogland van Guyana in het noorden."),
    "ab": dict(page=16, clip=(0, 0, 705, 805), slug="amazonie-bodemgebruik-en-economie", title="Amazonië Bodemgebruik en economie",
               desc="Amazonië Bodemgebruik en economie (Grote Bosatlas 55e editie, kaartblad 231A), schaal "
                    "1: 18.000.000. Legenda: landschap en bodemgebruik (o.a. tropisch regenwoud, licht tropisch woud en "
                    "struiksavanne, akkerland, grootschalige veehouderij, grootschalige houtkap, kolonisatie van "
                    "landbouwgrond, beschermd bos), energie, mijnbouw, industrie (o.a. hout- en papierindustrie) en hoofdwegen. De kaart toont waar in het Amazonegebied "
                    "hout- en papierindustrie en ontbossing voorkomen."),
    "kz": dict(page=14, slug="aarde-klimaatgebieden-zeestromen", title="Aarde Klimaatgebieden / Zeestromen",
               desc="Aarde Klimaatgebieden / Zeestromen (Grote Bosatlas 55e editie, kaartblad 244), schaal 1: 90.000.000. "
                    "Wereldkaart met de klimaatgebieden volgens Köppen en de warme en koude zeestromen, met inzetkaart van "
                    "het mondiale stromingssysteem. De kaart toont de zeestroom langs de noordoostkust van Zuid-Amerika "
                    "(van het zuidoosten naar het noordwesten)."),
    "ng": dict(page=17, rotate=90, slug="nederland-grondsoorten", title="Nederland Grondsoorten",
               desc="Nederland Grondsoorten (Alcarta 1e editie, kaartblad 18), schaal 1: 1.200.000. Kaart met de grondsoorten "
                    "in Nederland (o.a. zeeklei, rivierklei, veen, zand, löss). De kaart laat zien dat het gebied rond het "
                    "Markermeer en Schardam voor een groot deel uit veen en klei bestaat."),
}

EX = {
"Top 10 wereldsteden": {
 "labels": {"b1": "bron 1: verstedelijking",
            "b2": "bron 2: top tien aantrekkelijkste wereldsteden"},
 "desc": {"b1": "Wereldkaart: percentage van de bevolking levend in stedelijk gebied, 2014 (minder dan 20, 20-40, 40-60, "
                "60-80, 80 of meer, geen gegevens). Schaal 0-2500-5000 km.",
          "b2": "Wereldkaart met de top tien aantrekkelijkste wereldsteden volgens de Global Power City Index: 1 Londen, "
                "2 New York, 3 Tokyo, 4 Parijs, 5 Singapore, 6 Amsterdam, 7 Seoul, 8 Berlijn, 9 Hongkong, 10 Sydney. Per stad "
                "een zeshoek met de positie op zes indicatoren (economie, onderzoek en ontwikkeling, culturele interactie, "
                "leefbaarheid, milieu, toegankelijkheid)."},
 "q": {
  1: ([S], ["verstedelijkingsgraad", "verstedelijkingstempo", "economisch ontwikkelingspeil", "verband", "kaart lezen"],
      "Het verband tussen ontwikkelingspeil, verstedelijkingsgraad en verstedelijkingstempo aanvullen en het afwijkende werelddeel noemen."),
  2: ([S], ["wereldsteden", "indicatoren", "Global Power City Index", "juist/onjuist", "diagram lezen"],
      "Uitspraken over de top tien aantrekkelijkste wereldsteden beoordelen."),
  3: ([S], ["wereldsteden", "ranglijst", "indicatoren", "dimensies", "redeneren"],
      "Beredeneren dat de hoge positie van Amsterdam komt doordat niet vanuit alle dimensies indicatoren worden meegewogen."),
  4: ([S], ["wereldsteden", "economische dimensie", "indicatoren", "oorzaak-gevolgrelatie"],
      "Met de top drie wereldsteden uitleggen hoe de economische score de score op andere indicatoren beïnvloedt."),
 }},
"Made in The Netherlands": {
 "labels": {"b3": "bron 3: Made in The Netherlands: reshoring"},
 "q": {
  5: ([S], ["offshoring", "technologische innovaties", "ict", "containerisatie", "tijdruimtecompressie"],
      "Twee technologische innovaties geven die het verplaatsen van productie naar andere regio's mogelijk maakten."),
  6: ([S], ["reshoring", "robotisering", "lagelonenlanden", "productieketen", "arbeidskosten"],
      "Aangeven vanuit welke regio reshoring plaatsvindt en waarom robotisering reshoring mogelijk maakt."),
  7: ([S], ["reshoring", "kwetsbaarheid productieketen", "Europese samenwerking", "schaalvoordelen", "redeneren"],
      "Het advies tot reshoring van essentiële productie en Europese samenwerking beredeneren."),
  8: ([S], ["offshoring", "mondialisering", "nadelen", "transport", "arbeidsomstandigheden"],
      "Drie nadelen van offshoring op mondiaal schaalniveau geven."),
 }},
"De Seven Summits": {
 "labels": {"b4": "bron 4: de Seven Summits",
            "b5": "bron 5: landschappen rondom vier van de Seven Summits"},
 "desc": {"b4": "Wereldkaart met de Seven Summits: Denali 6.194 m, Elbrus 5.642 m, Mount Everest 8.848 m, Kilimanjaro "
                "5.895 m, Puncak Jaya 4.884 m, Aconcagua 6.962 m, Mount Vinson 4.892 m.",
          "b5": "Vier foto's: a een besneeuwde vulkaan achter een savanne met een acacia; b besneeuwde bergen achter "
                "naaldbos; c rotsige bergtoppen boven tropische vegetatie; d een besneeuwde berg boven een droog, kaal dal."},
 "kaarten": [("wn", [9]), ("mzp", [10]), ("kl", [11]), ("zp", [12])],
 "q": {
  9: ([A], ["landschapszones", "vegetatie", "hoogtezones", "foto's interpreteren", "kaart lezen"],
      "Foto's van landschappen koppelen aan vier bergen van de Seven Summits."),
  10: ([A], ["subductie", "vulkanisme", "alpiene plooiing", "botsing continentale platen", "Tethyszee"],
       "Aangeven waardoor de Kaukasus vóór de alpiene plooiing vulkanisch actief was en de stollingsgesteenten daarna hoger kwamen te liggen."),
  11: ([A], ["luchtdrukverdeling", "moesson", "lagedrukgebied", "neerslag", "oorzaak-gevolgrelatie"],
       "Met de luchtdrukverdeling uitleggen waarom Mount Everest in de zomer niet beklommen kan worden."),
  12: ([A], ["isostasie", "klimaatverandering", "ijskap", "opheffing", "oorzaak-gevolgrelatie"],
       "Uitleggen waardoor Antarctica door klimaatverandering hoger komt te liggen."),
 }},
"Natuurgeweld in Calabrië": {
 "labels": {"b6": "bron 6: Calabrië: de punt van de laars van Italië",
            "b7": "bron 7: aardbevingen in Zuid-Italië (1970 - 2020)",
            "b8": "bron 8: Fiumara Amendolea"},
 "desc": {"b6": "Kaart: ligging Calabrië in het zuiden van Italië. Schaal 0-150-300 km.",
          "b7": "Kaart van Zuid-Italië met de aardbevingshaarden 1970-2020, ingedeeld naar diepte (0-33, 33-70, 70-150, "
                "150-300, 300-500, 500-800 km) en magnitude (schaal van Richter 1-9), en de plaatgrens (subductie in de "
                "richting van de driehoekjes) tussen de Euraziatische plaat en de Afrikaanse plaat. Schaal 0-60-120 km.",
          "b8": "Foto: het brede, met grind en zand gevulde, grotendeels droge dal van de Amendolea tussen bergen."},
 "q": {
  13: ([A], ["aardbevingen", "schaal van Mercalli", "intensiteit", "hazard management", "kwetsbaarheid"],
       "Aangeven wat de schaal van Mercalli meet en waardoor eenzelfde aardbeving nu minder slachtoffers zou eisen."),
  14: ([A], ["subductie", "aardbevingshaarden", "diepte van aardbevingen", "plaatgrens", "kaart lezen"],
       "Het verband tussen de diepte van aardbevingen en de afstand tot de plaatgrens geven en verklaren."),
  15: ([A], ["Middellandse Zeegebied", "luchtdrukverdeling", "najaarsbuien", "zeewatertemperatuur", "lagedrukgebied"],
       "In drie stappen beschrijven waardoor in het Middellandse Zeegebied juist in het najaar hevige regenbuien ontstaan."),
  16: ([A], ["fiumara", "rivierdal", "verwilderde rivier", "sedimentatie", "foto interpreteren"],
       "Twee kenmerken van het dal op een foto geven waaruit blijkt dat de Amendolea een fiumara is."),
 }},
"Armoede op het platteland in Zuid-Amerika": {
 "labels": {"b9": "bron 9: 'Poverty traps' in plattelandsgebieden in Zuid-Amerika"},
 "desc": {"b9": "Twee kaarten: rurale poverty traps in Ecuador en Peru. Legenda: gebieden die geselecteerd zijn voor het "
                "onderzoek, rurale poverty traps. Schaal Ecuador 0-80-160 km, Peru 0-160-320 km."},
 "q": {
  17: ([G], ["rurale armoede", "land-stadmigratie", "bevolkingsdruk", "verstedelijking", "pushfactoren"],
       "Aangeven waarom het terugdringen van rurale armoede kan leiden tot minder bevolkingsdruk in steden."),
  18: ([G], ["regionale verschillen", "schaalniveau", "armoede", "methode", "kritiek"],
       "Aangeven waarom inzoomen op deelgebieden in Zuid-Amerika belangrijk is en kritiek op de methode van de FAO geven."),
  19: ([G], ["infrastructuur", "bereikbaarheid", "plattelandsontwikkeling", "voordelen en nadelen", "redeneren"],
       "Beredeneren welke voor- en nadelen verharde wegen hebben voor de bevolking van plattelandsgebieden."),
  20: ([G], ["rurale armoede", "dimensies", "politieke dimensie", "sociaal-culturele dimensie", "oplossingen"],
       "Vanuit de politieke en sociaal-culturele dimensie drie oplossingen voor rurale armoede in Zuid-Amerika geven."),
 }},
"Afvoer van de Amazone": {
 "labels": {"b10": "bron 10: stroomstelsel van de Amazone",
            "b11": "bron 11: debietverloop bij de plaatsen Acanauê, Manacapuru, Óbidos en Altamira",
            "b12": "bron 12: Zuid-Amerika, temperatuur en neerslag in januari",
            "b13": "bron 13: Zuid-Amerika, temperatuur en neerslag in juli"},
 "desc": {"b10": "Kaart: sedimenttransport in het stroomstelsel van de Amazone, met de hoeveelheid sediment (bruine banden) en "
                 "de plaatsen 1 Acanauê, 2 Manacapuru, 3 Óbidos, 4 Altamira. Schaal 0-400-800 km.",
          "b11": "Vier grafieken (a t/m d) van het debiet in m³/s (x1.000) per maand (feb-dec): a laag en vlak (rond 20), b "
                 "hoog met piek rond juni (ca. 130), c laag met kleine piek in het voorjaar, d het hoogst met piek rond mei-juni "
                 "(ca. 230).",
          "b12": "Kaart van Zuid-Amerika met de neerslag in januari in mm (minder dan 25 tot 300 of meer) en isothermen.",
          "b13": "Kaart van Zuid-Amerika met de neerslag in juli in mm (minder dan 25 tot 300 of meer) en isothermen."},
 "kaarten": [("zan", [22]), ("ab", [23]), ("kz", [24])],
 "q": {
  21: ([G], ["debiet", "afvoerregime", "neerslag", "stroomgebied", "grafiek lezen"],
       "Debietgrafieken koppelen aan plaatsen in het stroomstelsel van de Amazone."),
  22: ([G, A], ["sedimenttransport", "erosie", "reliëf", "Andes", "zwartwaterrivieren"],
       "Oorzaken geven van het verschil in sedimenttransport en de zwarte kleur van zijrivieren van de Amazone."),
  23: ([G], ["ontbossing", "bodemerosie", "hout- en papierindustrie", "sedimentafvoer", "oorzaak-gevolgrelatie"],
       "Uitleggen dat een toename van de hout- en papierindustrie leidt tot meer sedimentafvoer van de Amazone."),
  24: ([G, A], ["zeestromen", "sedimentatie", "kusttransport", "monding", "kaart lezen"],
       "De oorzaak geven waardoor het meeste sediment van de Amazone ten noordwesten van de monding terechtkomt."),
 }},
"Versterking van de Markermeerdijken": {
 "labels": {"b14": "bron 14: versterking van de Markermeerdijken",
            "b15": "bron 15: de oeverdijk ten zuiden van Hoorn"},
 "desc": {"b14": "Kaart: watersysteem IJsselmeer-Markermeer met de Waddenzee, Afsluitdijk, IJsselmeer, Houtribdijk, Markermeer "
                 "en de Markermeerdijken tussen Hoorn en Amsterdam (met Schardam). Legenda: Markermeerdijken tussen Hoorn en "
                 "Amsterdam, plaats, spuisluizen, gemaal dat kan dienen als in- en uitlaat. Schaal 0-10-20 km.",
          "b15": "Foto: aanleg van de oeverdijk direct ten zuiden van Hoorn (zandvlakte voor de oude dijk). Artist's "
                 "impression van de oeverdijk met strand, wandelpaden en natuur."},
 "kaarten": [("ng", [27])],
 "q": {
  25: ([L], ["primaire waterkering", "dijkring", "Deltaprogramma", "binnenmeer", "kaart lezen"],
       "Met een kaart aangeven waarom je de aanduiding van de Markermeerdijken als primaire waterkering ter discussie kunt stellen."),
  26: ([L], ["waterbeheer", "spuien", "noordwesterstorm", "waterpeil", "oorzaak-gevolgrelatie"],
       "Uitleggen waardoor een noordwesterstorm op de Waddenzee ook het waterpeil van het Markermeer laat stijgen."),
  27: ([L], ["inklinking", "verzilting", "veen", "watertekort", "klimaatverandering", "gemaal"],
       "Beredeneren waarom gemaal Schardam in de toekomst vaker als inlaat gebruikt zal worden."),
  28: ([L], ["integraal waterbeheer", "oeverdijk", "recreatie", "lokale bevolking", "argumenten"],
       "Argumenten van de lokale bevolking voor en tegen de aanleg van een oeverdijk geven."),
 }},
"Brainport Eindhoven": {
 "labels": {"b16": "bron 16: Brainport Eindhoven",
            "b17": "bron 17: de innovatieve wijk Brainport Smart District in Helmond",
            "b18": "bron 18: locatie Brainport Smart District Helmond"},
 "desc": {"b16": "Kaart: ontwikkelingsplan Brainport Eindhoven met Eindhoven, Veldhoven, Best, Oirschot, Nuenen, Geldrop, Mierlo, "
                 "Heeze en Helmond. Legenda: bebouwing, natuur/bosgebied, snelweg, doorgaande weg, snelfietspad, spoorweg, "
                 "station, sciencepark. Schaal 0-2-4 km.",
          "b17": "Twee artist's impressions van Brainport Smart District in Helmond: woningen, groen, kassen en "
                 "moestuinen.",
          "b18": "Kaart van de omgeving van Helmond met de locatie van Brainport Smart District (ten zuidwesten van Helmond, "
                 "bij Mierlo). Legenda: bebouwing, natuur/bosgebied, Brainport Smart District, landbouwgebied, snelweg, "
                 "doorgaande weg, spoorweg, kanaal, station, sciencepark. Schaal 0-1-2 km."},
 "q": {
  29: ([L], ["ruimtelijk beleid", "economische kerngebieden", "Structuurvisie Randstad 2040", "sectoraal beleid", "concurrentiepositie"],
       "De doelstelling van het ruimtelijk beleid voor Brainport Eindhoven en de Randstad geven en de aansluiting bij sectoraal beleid."),
  30: ([L], ["smart city", "sustainable city", "stedelijke concepten", "kenniseconomie", "voorbeelden"],
       "Voorbeelden geven van Brainport Eindhoven als smart city en als sustainable city."),
  31: ([L], ["duurzaamheid", "stedelijke vraagstukken", "energietransitie", "klimaatadaptief bouwen", "woonwijk"],
       "Stedelijke vraagstukken over duurzaamheid en de oplossingen in Brainport Smart District geven."),
 }},
}
