# Annotaties (STAP 1B, 3-4) voor VWO-AK-21-III-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/VWO-AK-21-III-O.pdf vwo-aardrijkskunde-2021-iii --tail 9@330
# (--tail 9@330: de tabel metamorf/sediment/stollingsgesteente onder vraag 9 hoort bij vraag 9)
#   python3 tools/ak_emit.py output/vwo-aardrijkskunde-2021-iii tools/annotations/vwo-aardrijkskunde-2021-iii.py
SOURCE = "VWO Aardrijkskunde 2021-III"
KPDF = "pdfs/VWO-AK-21-III-K.pdf"

S = "Samenhang en verscheidenheid in de wereld"
A = "De aarde als natuurlijk systeem; samenhangen en diversiteit"
G = "Afbakening en gebiedskenmerken (Zuid-Amerika)"
L = "Nationale en regionale vraagstukken"

KAARTEN = {
    "pt": dict(page=9, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 1e editie, kaartblad 218A), schaal 1: 90.000.000. Wereldkaart met de "
                    "tektonische platen en hun namen (o.a. Euraziatische, Afrikaanse, Arabische, Pacifische en Filipijnse "
                    "plaat). Legenda o.a.: plaatgrenzen (divergent, convergent/subductie, transform), bewegingsrichting van "
                    "de platen, aardbevingen, vulkanen en hotspots. De kaart laat de typen plaatgrenzen rond de Arabische "
                    "plaat en in het noordoosten van Azië zien."),
    "kl": dict(page=10, slug="aarde-klimaat", title="Aarde Klimaat",
               desc="Aarde Klimaat (Grote Bosatlas 55e editie, kaartblad 240A-D), vier wereldkaarten: "
                    "temperatuur en neerslag in januari, temperatuur en neerslag in juli, luchtdruk en winden in januari, "
                    "luchtdruk en winden in juli. Legenda o.a.: neerslag in mm, isothermen, hoge- en lagedrukgebieden, "
                    "overheersende windrichting, ITCZ. De kaarten tonen de seizoensverschuiving van luchtdruk, wind en "
                    "neerslag, o.a. boven het Arabisch Schiereiland en het zuiden van Zuid-Amerika."),
    "mo": dict(page=11, rotate=90, slug="midden-oosten-economie-en-waterschaarste",
               title="Midden-Oosten Economie en waterschaarste",
               desc="Midden-Oosten Economie en waterschaarste (Alcarta 1e editie, kaartblad 146), schaal 1: 16.000.000. "
                    "Legenda o.a.: bodemgebruik (bos, steppe/savanne, woestijn of halfwoestijn, akkerbouw al dan niet "
                    "geïrrigeerd), mijnbouw (o.a. aardolie, aardgas, aardolie- en aardgasleidingen), industrie en "
                    "dienstverlening. De kaart toont de aardolievelden in en rond de Perzische Golf."),
    "za": dict(page=5, rotate=90, slug="zuid-amerika", title="Zuid-Amerika",
               desc="Zuid-Amerika (Grote Bosatlas 55e editie, kaartblad 220). Natuurkundige overzichtskaart met hoogte- en "
                    "dieptekleuren, rivieren, meren, moerassen, zoutvlakten, landsgrenzen en plaatsen. De kaart toont o.a. de "
                    "Andes, de Altiplano met de zoutvlakte van Uyuni, het stroomgebied van de Paraná met de Río de la Plata "
                    "en de grens tussen Ecuador en Peru."),
    "zal": dict(page=12, rotate=90, slug="zuid-amerika-landschappen", title="Zuid-Amerika Landschappen",
                desc="Zuid-Amerika Landschappen (Grote Bosatlas 55e editie, kaartblad 222), schaal 1: 25.000.000. Kaart van de "
                     "landschapszones (o.a. tropisch regenwoud, savanne, droog bos en struikgewas, halfwoestijn en woestijn, "
                     "gebergtelandschappen, zoutvlakten). De kaart laat zien door welke landschappen het parcours van de "
                     "Dakar Rally loopt."),
    "nzw": dict(page=13, rotate=90, slug="noordzee-water", title="Noordzee Water",
                desc="Noordzee Water (Grote Bosatlas 55e editie, kaartblad 94), schaal 1: 4.000.000. Kaart van de Noordzee met "
                     "zeestromingen, getijden (lijnen van gelijk tijdstip van hoogwater, getijverschil) en de herkomst van "
                     "het water (Atlantisch water, rivierwater). De kaart toont de getijbeweging langs de Nederlandse kust."),
    "nl": dict(page=7, rotate=90, slug="nederland", title="Nederland",
               desc="Nederland (Alcarta 1e editie, kaartblad 32), schaal 1: 1.200.000. Staatkundige kaart met provincies, "
                    "plaatsen naar inwonertal, snelwegen, spoorwegen en vliegvelden. De kaart toont de centrale ligging van "
                    "Utrecht binnen Nederland."),
    "mnl": dict(page=8, slug="midden-nederland", title="Midden-Nederland",
                desc="Midden-Nederland (Grote Bosatlas 55e editie, kaartblad 22/23), schaal 1: 700.000. Topografische kaart met "
                     "bodemgebruik, bebouwing, wegen (snelwegen, hoofdwegen), spoorwegen, stations en plaatsen. De kaart toont "
                     "de ligging van Utrecht en De Uithof ten opzichte van de snelwegen en spoorlijnen in de regio."),
}

EX = {
"3D-printen: een nieuwe industriële revolutie?": {
 "labels": {"b1": "bron 1: 3D-printen: grote veranderingen in de productie",
            "b2": "bron 2: patenten in 3D-printen en het aandeel van industriële exportproducten ten opzichte van de totale export"},
 "desc": {"b1": "Foto: een 3D-printer die een (rode) hand print.",
          "b2": "Spreidingsdiagram: verticaal het aantal patenten in 3D-printen (tussen 2009-2014, weinig-veel), horizontaal "
                "het aandeel export industriële producten t.o.v. de totale export (klein-groot). Groep a: Rusland, Australië "
                "(weinig patenten, klein aandeel); Canada daartussen; groep b: Japan, Zuid-Korea, Frankrijk, Verenigd Koninkrijk "
                "(weinig patenten, groot aandeel); groep c: Verenigde Staten, China (veel patenten, groot aandeel)."},
 "q": {
  1: ([S], ["industriële revolutie", "economische sectoren", "secundaire sector", "verstedelijking", "beroepsbevolking"],
      "De verandering in de verdeling van de beroepsbevolking door de industriële revolutie en het ruimtelijke gevolg daarvan geven."),
  2: ([S], ["global shift", "productieketen", "offshoring", "internationale arbeidsverdeling", "hoofdkantoor", "R&D"],
      "De ruimtelijke verschuiving binnen productieketens sinds de jaren 70 en onderdelen die minder vaak worden uitbesteed geven."),
  3: ([S], ["3D-printen", "secundaire sector", "reshoring", "havens", "wereldhandel", "redeneren"],
      "Beredeneren welk gevolg een nieuwe industriële revolutie door 3D-printen heeft voor de industrie in China en voor havens."),
  4: ([S], ["3D-printen", "exportafhankelijkheid", "patenten", "kwetsbaarheid", "diagram lezen"],
      "Beredeneren waarom landen met veel industriële export maar weinig patenten kwetsbaar zijn bij een 3D-printrevolutie."),
 }},
"Los Angeles in beweging": {
 "labels": {"b3": "bron 3: Los Angeles timmert aan de weg",
            "b4": "bron 4: etnische samenstelling langs de Crenshaw/LAX Line (2015)",
            "b5": "bron 5: gemiddeld inkomen langs de Crenshaw/LAX Line (2015)"},
 "desc": {"b3": "Kaart: metrolijnen en stations in Los Angeles in 2018. Legenda: metrolijnen bestaand, in aanbouw, gepland "
                "(gereed voor 2028); stations voor de Olympische Spelen in 2028 (bestaand, in aanbouw, gepland); stadsdeel met "
                "sportcluster (o.a. CBD, South Bay, Long Beach, Hollywood, San Fernando Valley); luchthaven; ligging bronnen 4 en 5 "
                "(rond de Crenshaw/LAX Line bij het vliegveld).",
          "b4": "Kaart van de wijken langs de Crenshaw/LAX Line (o.a. Leimert Park, View Park Windsor Hills, Downtown Inglewood, "
                "Morningside Park, Lennox, Los Angeles International Airport). Legenda etnische samenstelling: overwegend "
                "Afro-Amerikanen, overwegend hispanics, overwegend blanken, geen meerderheid, dunbevolkt; metrolijnen (bestaand, "
                "in aanbouw, automatisch bestuurde tram), stations, wijkgrens, luchthaven.",
          "b5": "Kaart van hetzelfde gebied als bron 4 met het gemiddeld inkomen per buurt (laag tot hoog), metrolijnen, "
                "stations en wijkgrenzen. View Park Windsor Hills heeft een relatief hoog inkomen."},
 "q": {
  5: ([S], ["global shift", "wereldstad", "Pacific Rim", "politiek centrum", "Washington D.C."],
      "Aangeven welke invloed global shift heeft op de positie van Los Angeles en waarom minder op Washington D.C. als wereldstad."),
  6: ([S], ["wereldstad", "sociaal-culturele dimensie", "Olympische Spelen", "imago", "dimensies"],
      "Een sociaal-culturele reden geven waarom de Olympische Spelen de positie van Los Angeles als wereldstad versterken."),
  7: ([S], ["openbaar vervoer", "bereikbaarheid", "luchthaven", "metrolijn", "kaart lezen"],
      "Aangeven waarom de aanleg van de Crenshaw/LAX Line voorrang kreeg."),
  8: ([S], ["gentrificatie", "etnische segregatie", "inkomen", "verdringing", "kaart vergelijken"],
      "Beredeneren hoe een nieuwe metrolijn de etnische samenstelling van wijken kan veranderen en waarom dit in een rijke wijk minder waarschijnlijk is."),
 }},
"De gesteentekringloop": {
 "labels": {"b6": "bron 6: schematische weergave van de gesteentekringloop",
            "b7": "bron 7: locaties van vier dwarsdoorsnedes in het noordoosten van Azië",
            "b8": "bron 8: hoornrots aan de westkust van Japan"},
 "desc": {"b6": "Schema van de gesteentekringloop met een vulkaan (stratovulkaan) boven een magmakamer: magma uit het binnenste "
                "van de aarde, stollen van magma → stollingsgesteente, opheffing, verwering en erosie, transport en "
                "sedimentatie, verdichting en verkitting → sedimentgesteente, druk en hoge temperatuur → metamorf gesteente, smelt.",
          "b7": "Kaart van het noordoosten van Azië (Oost-Siberische Zee, Zee van Ochotsk, Japanse Zee, Gele Zee, Grote Oceaan) "
                "met vier genummerde dwarsdoorsnedes (1 t/m 4). Schaal 0-550-1100 km.",
          "b8": "Foto: kliffen van gelaagd hoornrots met donkere en lichte banden aan de kust."},
 "text": {"q9": "Gesteenten worden onderverdeeld in drie verschillende hoofdgroepen. 2p 9 Neem onderstaande tabel over op je "
                "antwoordblad. Zet de gesteenten basalt, graniet, kalksteen, leisteen, marmer en zandsteen op een juiste plek "
                "in de tabel.\n"
                "| voorbeelden van gesteenten | |\n"
                "metamorf gesteente | |\n"
                "sedimentgesteente | |\n"
                "stollingsgesteente | |"},
 "kaarten": [("pt", [10])],
 "q": {
  9: ([A], ["gesteenten", "stollingsgesteente", "sedimentgesteente", "metamorf gesteente", "gesteentekringloop"],
      "Gesteenten indelen in stollingsgesteenten, sedimentgesteenten en metamorfe gesteenten."),
  10: ([A], ["gesteentekringloop", "subductie", "stratovulkaan", "plaatgrenzen", "dwarsdoorsnede"],
       "Aangeven bij welke plaatgrens de schematische gesteentekringloop past en welke aanwijzing de bron daarvoor geeft."),
  11: ([A], ["metamorfose", "magma", "opheffing", "erosie", "contactmetamorfose"],
       "De rol van magma bij de vorming van hoornrots en de processen waardoor het aan het oppervlak kwam beschrijven."),
  12: ([A], ["hydrologische kringloop", "verwering", "erosie", "sedimentatie", "sedimentgesteente"],
       "In twee stappen de invloed van de hydrologische kringloop op het ontstaan van sedimentgesteenten beschrijven."),
 }},
"De fysische geografie van de Arabische plaat": {
 "labels": {"b9": "bron 9: de Arabische plaat",
            "b10": "bron 10: de omgeving van Salala (in het zuidwesten van Oman) in de zomer",
            "b11": "bron 11: klimaatgegevens van Salala in het zuidwesten van Oman",
            "b12": "bron 12: satellietopname van het grondgebruik in de omgeving van Riad, de hoofdstad van Saudi-Arabië"},
 "desc": {"b10": "Foto: groene heuvels met gras en struiken bij Salala in de zomer.",
          "b12": "Satellietopname van een woestijngebied met veel ronde, groene velden (cirkelirrigatie) bij Riad. Schaal 0-10-20 km."},
 "kaarten": [("pt", [13]), ("mo", [14]), ("kl", [15])],
 "q": {
  13: ([A], ["plaatgrenzen", "transforme plaatgrens", "divergente plaatgrens", "convergente plaatgrens", "juist/onjuist"],
       "Uitspraken over de plaatgrenzen rond de Arabische plaat (Rode Zee, Zagrosgebergte) beoordelen."),
  14: ([A], ["aardolie", "dalingsgebied", "sedimentatie", "rivieren", "fossiele brandstoffen"],
       "Aangeven waarom aardolie alleen in dalingsgebieden ontstaat en welke rol rivieren daarbij spelen."),
  15: ([A], ["moesson", "corioliskracht", "lagedrukgebied", "regenschaduw", "luchtdruk en winden"],
       "Twee oorzaken geven waardoor op het Arabisch Schiereiland ondanks een lagedrukgebied in de zomer nauwelijks neerslag valt."),
  16: ([A], ["fysische verwering", "temperatuurverschillen", "woestijn", "insolatieverwering", "exogene processen"],
       "In twee stappen fysische verwering in de woestijn beschrijven."),
  17: ([A], ["vegetatie", "luchtvochtigheid", "irrigatie", "grondwater", "klimaatgegevens lezen"],
       "Een natuurlijke oorzaak geven voor zomervegetatie bij Salala en de oorzaak van jaarrond vegetatie bij Riad."),
 }},
"De Dakar Rally in Zuid-Amerika": {
 "labels": {"b13": "bron 13: conflicten in Afrika",
            "b14": "bron 14: de Dakar Rally",
            "b15": "bron 15: vier foto's uit de Dakar Rally 2016"},
 "desc": {"b13": "Kaart van Afrika met conflicten (selectie, 2017): nationale conflicten, grensconflicten/conflicten om autonomie, "
                 "beschikking over bodemschatten, terreuraanslagen 2016/17 (doden), werkgebied militante islamistische "
                 "groeperingen (o.a. Al-Qaida in de Sahara/Sahel, Boko Haram, Al-Shabaab, IS, Ansar al-Sharia), "
                 "VN-vredesmissies (VN-blauwhelmen, begin van de missie).",
          "b14": "Kaart: parcours van de Dakar Rally in 2016 door Argentinië en Bolivia (start Buenos Aires 02-01, o.a. Rosario, "
                 "Córdoba, Santiago del Estero, San Salvador de Jujuy, Uyuni, Salta, Belén, La Rioja, San Juan, finish Rosario "
                 "16-01) met genummerde etappes 1-13. Legenda: hoogte in meters (0-200 tot hoger dan 5.000), etappe. Schaal "
                 "0-300-600 km.",
          "b15": "Vier foto's: a een auto op een zoutvlakte met zeshoekige zoutkorsten; b een auto in een droog, begroeid "
                 "gebied met stofwolk; c een rallyauto op een onverharde weg tussen bomen en struiken; d een auto op een weg "
                 "door een groen, bebost heuvellandschap."},
 "kaarten": [("za", [19, 21]), ("zal", [19]), ("kl", [20])],
 "q": {
  18: ([S], ["conflicten", "militante groepering", "Sahel", "kaart lezen", "geopolitiek"],
       "De militante groepering noemen die actief is in de regio waar de Dakar Rally door Afrika reed."),
  19: ([G], ["landschapszones", "zoutvlakte", "Altiplano", "Andes", "foto's interpreteren", "kaart vergelijken"],
       "Foto's uit de Dakar Rally koppelen aan de juiste etappe met behulp van landschapskenmerken."),
  20: ([G, A], ["regenperiode", "lagedrukgebied", "stijgende lucht", "condensatie", "seizoenen"],
       "In twee stappen het ontstaan van de regenperiode in januari in het zuidelijk deel van Zuid-Amerika beschrijven."),
  21: ([G], ["estuarium", "sedimentatie", "Paraná", "moeras", "oorzaak-gevolgrelatie"],
       "Uitleggen waardoor door een moerasgebied in het mondingsgebied van de Paraná een groot estuarium is ontstaan."),
 }},
"Colombia, Ecuador en Peru": {
 "labels": {"b16": "bron 16: eenzijdigheid uitvoer naar product",
            "b17": "bron 17: eenzijdigheid uitvoer naar bestemming",
            "b18": "bron 18: grensmuur tussen Ecuador en Peru zet de verhoudingen op scherp"},
 "desc": {"b16": "Wereldkaart van landen waarvan de uitvoer eenzijdig is naar product: een landbouwproduct, een mijnbouwproduct "
                 "of aardolie, telkens 25-50% van de uitvoer of 50% of meer van de uitvoer.",
          "b17": "Wereldkaart van landen waarvan meer dan 30% van de uitvoer naar één bestemming gaat: Verenigde Staten, "
                 "eurozone, Verenigd Koninkrijk, Rusland, Japan, China, een van de overige landen.",
          "b18": "Kaart van Ecuador en Peru met o.a. Quito, Guayaquil, Huaquillas, Iquitos, Trujillo en een kaartje met de "
                 "ligging in Zuid-Amerika. Foto: grensmuur in aanbouw in Huaquillas."},
 "kaarten": [("za", [24])],
 "q": {
  22: ([G], ["mentale kaart", "beeldvorming", "stereotypen", "toerisme", "Zuid-Amerika"],
       "Het mentale beeld geven dat veel Nederlanders van Peru en van Colombia hebben."),
  23: ([G], ["grondstofafhankelijkheid", "exportpakket", "eenzijdige export", "kwetsbaarheid", "kaart vergelijken"],
       "Met kaarten van de eenzijdigheid van de uitvoer bepalen welk land de meest en welk de minst kwetsbare economische positie heeft."),
  24: ([G], ["schaalniveaus", "grensmuur", "migratie", "grensoverschrijdende handel", "weerstand"],
       "Op twee schaalniveaus een reden geven voor de weerstand tegen de grensmuur tussen Ecuador en Peru."),
  25: ([G], ["UNASUR", "regionale samenwerking", "integratie", "Zuid-Amerika", "redeneren"],
       "Beredeneren dat de overeenkomst tussen Ecuador en Peru aansloot bij de doelstellingen van de UNASUR."),
 }},
"Kustverdediging bij de Maasvlakte": {
 "labels": {"b19": "bron 19: de Maasvlakte in het havengebied van Rotterdam (kijkrichting naar het zuiden)",
            "b20": "bron 20: Slikken van Voorne"},
 "desc": {"b19": "Luchtfoto (kijkrichting naar het zuiden) van de Maasvlakte met de Slikken van Voorne, de zachte kustwering, de "
                 "harde kustwering aan de noordwestkant en de vaargeul voor schepen met een diepgang van 21,5 m.",
          "b20": "Luchtfoto: zuidkant van de Maasvlakte met de Slikken van Voorne; a de harde kust aan de zuidkant van de "
                 "Maasvlakte, b de Slikken van Voorne."},
 "kaarten": [("nzw", [28])],
 "q": {
  26: ([L, S], ["mainport", "haven van Rotterdam", "schaalvergroting", "diepgang", "concurrentie"],
       "Beredeneren waarom de dure aanleg van de Maasvlakte toch noodzakelijk werd geacht."),
  27: ([L], ["harde kust", "zachte kust", "dynamisch kustbeheer", "kustbeleid", "erosie"],
       "Redenen geven waarom harde kusten niet de voorkeur hebben en beredeneren waarom bij de Maasvlakte toch een harde kust is aangelegd."),
  28: ([L], ["slikken", "getijden", "sedimentatie", "kustlandschap", "eb en vloed"],
       "In twee stappen het ontstaan van slikken bij de Slikken van Voorne beschrijven."),
 }},
"De nieuwe Uithoflijn naar Utrecht Science Park": {
 "labels": {"b21": "bron 21: de Uithoflijn",
            "b22": "bron 22: routekaart Uithoflijn",
            "b23": "bron 23: bereikbaarheid Utrecht Science Park, situatie december 2016"},
 "note": {"b22": "⚠️ CONTROLEREN: in de PDF van ExamenCentraal (VWO-AK-21-III-O.pdf, pagina 26) staat alleen de kop "
                 "'bron 22 Routekaart Uithoflijn'; de kaart zelf ontbreekt."},
 "desc": {"b23": "Schematische kaart van de bereikbaarheid van Utrecht Science Park vanaf NS-stations in en rond Utrecht (o.a. "
                 "Utrecht Centraal, Utrecht Overvecht, Zuilen, Leidsche Rijn, Vaartsche Rijn, Lunetten, Maarssen, Bilthoven, Den "
                 "Dolder, Amersfoort, Driebergen-Zeist, Houten, Nieuwegein, Vianen). Legenda: lijnnummer, bus/trein station, "
                 "reistijd OV in minuten, reistijd fiets in minuten, fietsverbinding, buslijn, spoorlijn, OV fiets, "
                 "parkeren + reizen."},
 "kaarten": [("mnl", [29]), ("nl", [29])],
 "q": {
  29: ([L], ["bereikbaarheid", "ligging", "schaalniveaus", "kenniseconomie", "Randstad"],
       "Aangeven dat Utrecht Science Park op regionale en op hogere schaal een gunstige ligging heeft."),
  30: ([L], ["binnenstad", "leefbaarheid", "openbaar vervoer", "verkeersdruk", "stedelijk beleid"],
       "Beredeneren welke andere doelen voor het centrum van Utrecht met de Uithoflijn worden nagestreefd."),
  31: ([L], ["smart city", "absolute afstand", "relatieve afstand", "reistijd", "juist/onjuist"],
       "Uitspraken over de Uithoflijn, smart city en de reistijd naar Utrecht Science Park beoordelen."),
  32: ([L], ["ondergrondse infrastructuur", "bodem", "binnenstad", "ruimtelijke planning", "kosten-baten"],
       "Twee andere redenen geven waarom een ondergrondse verbinding naar Utrecht Science Park niet is doorgegaan."),
 }},
}
