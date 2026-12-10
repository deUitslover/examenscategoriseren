# Annotaties (STAP 1B, 3-4) voor HAVO-AK-25-II-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/HAVO-AK-25-II-O.pdf havo-aardrijkskunde-2025-ii --ctx '10@>257'
#   python3 tools/ak_emit.py output/havo-aardrijkskunde-2025-ii tools/annotations/havo-aardrijkskunde-2025-ii.py
# --ctx 10@>257: de inleiding "Vulkaanuitbarstingen worden vaak voorafgegaan door aardbevingen ..."
# geldt voor vraag 10 en 11 (de regel "Gebruik bron 6." blijft in het vraagblok van 10).
SOURCE = "HAVO Aardrijkskunde 2025-II"
KPDF = "pdfs/HAVO-AK-25-II-K.pdf"

W = "Samenhangen en verschillen in de wereld"
A = "Samenhangen en verschillen op aarde"
G = "Gebiedskenmerken"
L = "Nationale en regionale vraagstukken"

# page = 0-based index in the -K.pdf
KAARTEN = {
    "cn": dict(page=13, slug="china-bodemgebruik-administratieve-indeling-etnische-groepen",
               title="China Bodemgebruik / Administratieve indeling / Etnische groepen en regionale autonomie",
               desc="Kaartpagina met drie kaarten van China: China Bodemgebruik (Alcarta 2e editie, kaartblad 163G) met "
                    "o.a. tropisch regenwoud, loofbos, naaldbos, steppe, woestijn, hooggebergte, akkerbouw en irrigatie; "
                    "China Administratieve indeling (Alcarta 2e editie, kaartblad 162F) met de provincies, autonome "
                    "regio's en hoofdsteden; China Etnische groepen en regionale autonomie (Grote Bosatlas 56e editie, "
                    "kaartblad 147E) met de verspreiding van de Han-Chinezen en de etnische minderheden (o.a. Hui, "
                    "Tibetanen, Oeigoeren, Mongolen) en de autonome gebieden. De kaarten tonen o.a. de ligging van "
                    "Ningxia (autonome regio van de Hui), Qinghai en Tibet in het westen van China, de Gobiwoestijn en "
                    "het hooggebergte van Tibet."),
    "cm": dict(page=14, slug="china-mijnbouw-industrie-en-dienstverlening",
               title="China Mijnbouw, industrie en dienstverlening", rotate=90,
               desc="China Mijnbouw, industrie en dienstverlening (Alcarta 2e editie, kaartblad 164A). Kaart van China met "
                    "delfstoffen en mijnbouw, industriecentra naar soort industrie, dienstverlening, speciale economische "
                    "zones en ontwikkelingsgebieden. De kaart toont o.a. de concentratie van industrie en dienstverlening "
                    "in het oosten en de groei van industriecentra in het midden van China."),
    "pt": dict(page=9, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 2e editie, kaartblad 220/221), schaal 1: 90.000.000. Wereldkaart met "
                    "de lithosfeerplaten, plaatgrenzen (oceanische rug, subductiezone, transformbreuk, riftzone), "
                    "bewegingsrichting van de platen, hotspots, aardbevingen en vulkanen. De kaart toont o.a. de "
                    "Oost-Afrikaanse riftzone, waar de Afrikaanse plaat uit elkaar beweegt."),
    "lw": dict(page=11, slug="aarde-luchtdruk-en-wind", title="Aarde Luchtdruk en wind",
               desc="Aarde Luchtdruk en wind (Alcarta 2e editie, kaartblad 228/229), schaal 1: 180.000.000. Vier "
                    "wereldkaarten (januari, maart, juli, september) met de luchtdruk aan zeeniveau, hoge- en "
                    "lagedrukgebieden, overheersende windrichtingen en de ligging van de ITCZ, plus een schema van de "
                    "algemene luchtcirculatie. De kaarten tonen o.a. de zuidoostpassaat in Oost-Afrika en de ligging van "
                    "de ITCZ ten noorden van de evenaar in juli, met hogedruk boven het midden van Brazilië."),
    "lz": dict(page=12, slug="aarde-landschapszones", title="Aarde Landschapszones",
               desc="Aarde Landschapszones (Alcarta 2e editie, kaartblad 232/233), schaal 1: 90.000.000. Wereldkaart met de "
                    "landschapszones (polaire, boreale, gematigde, subtropische, aride en tropische zone) met hun "
                    "subtypen. De kaart toont o.a. de aride zone (woestijn en halfwoestijn, steppe) in het zuidwesten "
                    "van de Verenigde Staten."),
    "na": dict(page=5, slug="noord-amerika-zuidelijk-deel-en-midden-amerika",
               title="Noord-Amerika zuidelijk deel en Midden-Amerika",
               desc="Noord-Amerika zuidelijk deel en Midden-Amerika (Alcarta 2e editie, kaartblad 184/185), schaal "
                    "1: 20.000.000. Natuurkundige overzichtskaart met hoogte- en dieptekleuren, gebergten, rivieren, "
                    "plaatsen en grenzen. De kaart toont o.a. de ligging van het Colorado Plateau in het zuidwesten van de "
                    "Verenigde Staten, waar Utah, Arizona, Colorado en New Mexico samenkomen."),
    "br": dict(page=7, slug="brazilie", title="Brazilië",
               desc="Brazilië (Grote Bosatlas 56e editie, kaartblad 210), schaal 1: 20.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen, wegen en grenzen. De kaart toont "
                    "o.a. het uitgestrekte, nauwelijks door wegen ontsloten Amazonegebied in het noordwesten van "
                    "Brazilië."),
    "kz": dict(page=10, slug="aarde-klimaatgebieden-en-zeestromen", title="Aarde Klimaatgebieden en zeestromen",
               desc="Aarde Klimaatgebieden en zeestromen (Alcarta 2e editie, kaartblad 224/225), schaal 1: 90.000.000. "
                    "Wereldkaart met de klimaatgebieden volgens Köppen (A-, B-, C-, D- en E-klimaten met subtypen) en de "
                    "warme en koude zeestromen. De kaart toont o.a. het savanneklimaat (Aw) in het midden van Brazilië."),
    "mn": dict(page=8, slug="midden-nederland", title="Midden-Nederland",
               desc="Midden-Nederland (Grote Bosatlas 56e editie, kaartblad 20/21), schaal 1: 700.000. Topografische kaart "
                    "met bodemgebruik, rivieren, dijken, wegen, spoorwegen en plaatsen. De kaart toont o.a. de IJssel bij "
                    "Kampen en Zwolle, de monding in het Ketelmeer en het IJsselmeer, en het Vossemeer ten zuiden van "
                    "Kampen."),
}

EX = {
"De demografie van China": {
 "labels": {"b1": "bron 1: de demografische krimp van China",
            "b2": "bron 2: vier bevolkingsdiagrammen van China in willekeurige volgorde",
            "b3": "bron 3: stroomdiagram van de Chinese binnenlandse migratie, 2010 - 2015"},
 "desc": {"b1": "Grafiek 'Geboorte- en sterftecijfers in China' (per 1.000 inwoners, 1950-2100) met het geboortecijfer "
                "en het sterftecijfer, de hongersnood rond 1960, het jaar 2022 en een voorspelling tot 2100: het "
                "geboortecijfer daalt sterk en komt rond 2022 onder het sterftecijfer.",
          "b2": "Vier bevolkingspiramides (a, b, c, d) van China met mannen en vrouwen in procenten per leeftijdsgroep "
                "van 5 jaar (0-4 tot 100+). Piramide c heeft een brede basis; a is smal aan de basis en breed bij de "
                "oudere leeftijden; b en d zitten daartussen.",
          "b3": "Cirkelvormig stroomdiagram van de migratiestromen tussen de Chinese provincies, met de provincies "
                "ingedeeld in vier regio's (oost, midden, west, noordoost), en een kaartje van China met de vier "
                "regio's. Legenda: regio oost, regio midden, regio west, regio noordoost."},
 "q": {
  1: ([W], ["bevolkingspiramide", "demografisch transitiemodel", "eenkindpolitiek", "geboortecijfer", "grafiek lezen"],
      "Vier bevolkingsdiagrammen van China in chronologische volgorde zetten."),
  2: ([W], ["leeftijdsopbouw", "bevolkingsgroei", "vruchtbare leeftijd", "sterftecijfer", "levensverwachting"],
      "Twee oorzaken geven waardoor de leeftijdsopbouw van China ondanks de eenkindpolitiek tot bevolkingsgroei leidde."),
  3: ([W], ["etnische minderheden", "regionale autonomie", "bevolkingsdichtheid", "provincies", "kaart lezen"],
      "Drie kenmerken koppelen aan de provincies Ningxia, Tibet en Qinghai."),
  4: ([W], ["binnenlandse migratie", "migratiepatroon", "werkgelegenheid", "regionale ongelijkheid"],
      "De verandering in het migratiepatroon van regio midden in China na 2015 en de oorzaak geven."),
 },
 "kaarten": [("cn", [3]), ("cm", [4])],
},
"Pedego Electric Bikes": {
 "labels": {"b4": "bron 4: Pedego Electric Bikes",
            "b5": "bron 5: marktaandeel elektrische fietsen in de totale fietsmarkt in vier landen"},
 "desc": {"b4": "Afbeelding 'Onderdelen van een Pedego-fiets met land van herkomst': motor (Duitsland), zadel (Italië), "
                "sensoren (Tsjechië), batterijen (Taiwan), lcd-scherm (Duitsland), remmen (China), versnellingen "
                "(Japan), riemaandrijving (Verenigd Koninkrijk), standaard (Italië), trappers (Taiwan), spaken en "
                "wielen (China), banden (Indonesië).",
          "b5": "Lijngrafiek van het marktaandeel elektrische fietsen (%) van 2016 tot 2025 voor Nederland, Duitsland, "
                "Japan en de Verenigde Staten. Nederland stijgt van ongeveer 24% naar ruim 50%, Duitsland van ongeveer "
                "15% naar ruim 30%, Japan van ongeveer 5% naar ruim 10%; de Verenigde Staten blijven rond enkele "
                "procenten."},
 "q": {
  5: ([W], ["offshoring", "internationale arbeidsverdeling", "vrijhandel", "productieketen", "begrippen toepassen"],
      "Drie open plekken in een tekst over Pedego invullen met het juiste economisch geografische begrip."),
  6: ([W], ["tijdruimtecompressie", "transporttechnologie", "ict", "productieketen", "mondialisering"],
      "Met twee technologische ontwikkelingen aangeven hoe tijdruimtecompressie de productieketen mondialiseerde."),
  7: ([W], ["vergrijzing", "welvaart", "consumptie", "grafiek lezen", "dimensies"],
      "Een demografische en een economische oorzaak geven voor de stijging van e-bikes in Nederland en Duitsland."),
  8: ([W], ["handelsbelemmering", "importheffing", "reshoring", "werkgelegenheid", "redenering"],
      "Beredeneren waarom een hogere importbelasting op Chinese e-bikes tot meer werkgelegenheid in de VS kan leiden."),
 }},
"De Nyiragongo": {
 "labels": {"c1": "Inleiding bij vraag 10 en 11: aardbevingen voor vulkaanuitbarstingen",
            "b6": "bron 6: de Nyiragongo",
            "b7": "bron 7: platentektoniek in het oosten van Afrika"},
 "desc": {"b6": "Twee foto's: de Nyiragongo bij nacht met een gloeiende krater boven de verlichte stad, en een "
                "close-up van het borrelende lavameer in de krater.",
          "b7": "Kaart van Oost-Afrika met hoogte in meters (onder zeeniveau, 0 - 200, 200 - 500, 500 - 1000, "
                "1000 - 2000, 2000 - 5000), de Oostelijke en Westelijke riftvallei, de evenaar, het Victoriameer, de "
                "Indische Oceaan, de Nyiragongo, Nyamulagira, Kilimanjaro, Kenya en Meru, met een kaartje van de "
                "ligging in Afrika. Legenda: breuklijn, plaatgrens, grote actieve vulkanen, grote slapende / inactieve "
                "vulkanen."},
 "links": {11: ["c1", "b6"]},
 "q": {
  9: ([A], ["slenk", "divergente plaatgrens", "rek", "breuken", "redenering in stappen"],
      "In drie stappen het ontstaan van de slenk waarin de Nyiragongo ligt beschrijven."),
  10: ([A], ["effusieve eruptie", "viscositeit", "lava", "ontgassing"],
       "Een kenmerk van de lava geven waardoor uitbarstingen van de Nyiragongo effusief zijn."),
  11: ([A], ["lavameer", "magmakamer", "druk", "aardbevingen", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom uitbarstingen van de Nyiragongo nauwelijks door aardbevingen worden voorafgegaan."),
  12: ([A], ["passaat", "windrichting", "vulkanische gassen", "kaart lezen", "oorzaak-gevolgrelatie"],
       "Met de overheersende wind uitleggen waarom de inwoners van Goma weinig last hebben van de giftige gassen."),
 },
 "kaarten": [("pt", [9]), ("lw", [12])],
},
"Monument Valley": {
 "labels": {"b8": "bron 8: Monument Valley",
            "b9": "bron 9: meanders in de San Juan",
            "b10": "bron 10: meanders in de Amazone"},
 "desc": {"b8": "Foto van Monument Valley: een droge vlakte met roodbruine zandstenen tafelbergen en rotspilaren.",
          "b9": "Foto van een diep in rood gesteente ingesneden meander van de San Juan (Goosenecks).",
          "b10": "Luchtfoto van een kronkelende rivier met meanders door een vlak, bebost regenwoudgebied."},
 "q": {
  13: ([A], ["sedimentgesteente", "zandsteen", "sedimentatie", "gesteentekringloop"],
       "De gesteentegroep van zandsteen noemen en aangeven door welk proces zandsteen ontstaat."),
  14: ([A], ["verwering", "gesteentelagen", "hardheid", "erosie", "oorzaak-gevolgrelatie"],
       "Uitleggen hoe verwering tot de opvallende vorm van de rotsformaties heeft geleid."),
  15: ([A], ["landschapszones", "aride zone", "vegetatie", "erosie", "kaart lezen"],
       "De landschapszone van Monument Valley noemen en uitleggen waarom verweringsmateriaal er slecht wordt vastgehouden."),
  16: ([A], ["meanders", "erosie", "debiet", "gesteente", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom meanders in de San Juan zich minder makkelijk verleggen dan in de Amazone."),
 },
 "kaarten": [("lz", [15]), ("na", [15])],
},
"Inheemse talen in Brazilië": {
 "labels": {"b11": "bron 11: inheemse talen in Brazilië",
            "b12": "bron 12: de Pataxó, een inheems volk in Brazilië"},
 "text": {"b12": "bron 12\nDe Pataxó, een inheems volk in Brazilië\nDe Pataxó zijn een inheems volk dat eeuwenlang in het "
                 "oosten van Brazilië leefde. Door de opkomst van plantagelandbouw tijdens de koloniale periode "
                 "veranderde het oosten van Brazilië sterk. De Portugese kolonisator verdreef de Pataxó en dwong hen "
                 "traditionele gebruiken en de eigen taal te verbergen. Een deel van de mensen trok naar de steden. "
                 "Anderen stichtten nieuwe gemeenschappen, vooral in het zuiden van de staat Bahia. Nabij Rio de "
                 "Janeiro hebben de Pataxó een kleine gemeenschap in het kustdorpje Paraty.\nDeze gemeenschap leeft "
                 "deels traditioneel en kan door toeristen en schoolkinderen worden bezocht. De Pataxó geven in Paraty "
                 "voorlichting en workshops over traditionele gebruiken en gewoonten van hun volk."},
 "desc": {"b11": "Stippenkaart 'Spreiding van inheemse talen in Brazilië' met per inheemse taal een stip naar "
                 "taalfamilie, en de erkende leefgebieden van de inheemse bevolking. Legenda inheemse taalfamilies: "
                 "Tupi, Macro-Jê, andere taalfamilies; erkend leefgebied inheemse bevolking. De meeste stippen liggen "
                 "in het noordwesten van Brazilië.",
          "b12": "Kaart van het oosten van Brazilië (Bahia, Minas Gerais) met Salvador, Porto Seguro, São Paulo, Rio de "
                 "Janeiro, Paraty en de Pataxó-gemeenschappen. Drie foto's van Pataxó in traditionele kleding en "
                 "hoofdtooien, onder andere tijdens een workshop."},
 "q": {
  17: ([G], ["culturele diversiteit", "inheemse bevolking", "regenwoud", "isolement", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom juist in het noordwesten van Brazilië veel verschillende talen konden ontstaan."),
  18: ([G, W], ["kolonialisme", "taal", "lingua franca", "inheemse bevolking", "culturele diffusie"],
       "Een oorzaak geven waardoor het aantal talen in Brazilië in de koloniale periode eerst toenam en later afnam."),
  19: ([G], ["culturele diversiteit", "identiteit", "stippenkaart", "kaartvorm"],
       "Een sociaal-culturele reden geven waarom de kaart geen volledig beeld geeft en waarom een stippenkaart ongeschikt is."),
  20: ([G], ["beeldvorming", "stereotiep beeld", "inheemse bevolking", "toerisme", "stelling beargumenteren"],
       "Een argument voor en tegen de stelling geven dat de Pataxó in Paraty bijdragen aan betere beeldvorming."),
 },
 "kaarten": [("br", [17])],
},
"De cerrado, de Braziliaanse savanne": {
 "labels": {"b13": "bron 13: de cerrado",
            "b14": "bron 14: de cerradão, 60 kilometer ten noordoosten van Cuiabá",
            "b15": "bron 15: de campo limpo, 200 kilometer ten noorden van Brasília",
            "b16": "bron 16: klimaatdiagram van Brasília"},
 "desc": {"b13": "Tekening van de overgang van dicht bos naar open grasland, met de vegetatietypen cerradão, cerrado "
                 "stricto, campo cerrado, campo sujo en campo limpo.",
          "b14": "Foto van een dicht, laag bos dat zich tot de horizon uitstrekt, gezien vanaf een rots.",
          "b15": "Foto van een open, golvend graslandschap met enkele bosjes en heuvels op de achtergrond.",
          "b16": "Klimaatdiagram van Brasília met de maandelijkse neerslag (mm, staafjes) en temperatuur (°C, lijn). "
                 "Veel neerslag van oktober tot en met april (ongeveer 150-250 mm per maand), een droge periode van "
                 "ongeveer juni tot en met augustus met vrijwel geen neerslag; de temperatuur ligt het hele jaar rond "
                 "20 °C."},
 "q": {
  21: ([G, A], ["cerrado", "klimaten volgens Köppen", "savanneklimaat", "selva", "caatinga"],
       "De Köppen-klimaatletters van de cerrado en de namen van twee andere Braziliaanse landschappen geven."),
  22: ([G], ["cerrado", "vegetatietypen", "neerslag", "reliëf", "schaalniveau"],
       "Aangeven waardoor de overgang van cerradão naar campo limpo op nationaal en op lager schaalniveau ontstaat."),
  23: ([G, A], ["ITCZ", "hogedrukgebied", "droge tijd", "klimaatdiagram lezen", "redenering in stappen"],
       "In drie stappen het ontstaan van de droge periode in Brasília beschrijven vanuit de ligging van de ITCZ."),
  24: ([G], ["sojateelt", "monocultuur", "biodiversiteit", "cerrado", "oorzaak-gevolgrelatie"],
       "Uitleggen welk effect de teelt van soja heeft op de biodiversiteit in de cerrado."),
 },
 "kaarten": [("kz", [21]), ("lw", [23])],
},
"Het Reevediep bij Kampen": {
 "labels": {"b17": "bron 17: hoogwatergeul het Reevediep bij Kampen",
            "b18": "bron 18: het Reevediep met Kampen op de achtergrond"},
 "desc": {"b17": "Kaart van de omgeving van Kampen, IJsselmuiden en Zwolle met de IJssel, het Reevediep, het Drontermeer "
                 "en het Vossemeer, met een kaartje van de ligging in Nederland. Legenda: verlaging zomerbed, "
                 "uiterwaardmaatregel, Reevediep, dijk, belangrijke weg, spoorlijn, bebouwing.",
          "b18": "Luchtfoto van het Reevediep: een brede, nieuw aangelegde geul met eilandjes en zijgeulen tussen "
                 "dijken in een agrarisch landschap, met bruggen en Kampen op de achtergrond."},
 "q": {
  25: ([L], ["vertragingstijd", "piekafvoer", "verstening", "kanalisatie", "ontbossing"],
       "Twee voorbeelden geven van menselijk handelen dat de vertragingstijd verkort en de piekafvoer verhoogt."),
  26: ([L], ["hoogwatergeul", "Ruimte voor de Rivier", "wateroverlast", "kaart lezen"],
       "Twee redenen geven waarom het Reevediep juist ten zuiden van Kampen is aangelegd."),
  27: ([L], ["integraal waterbeheer", "hoogwatergeul", "natuurontwikkeling", "recreatie"],
       "Met de bronnen aantonen dat de aanleg van het Reevediep een voorbeeld is van integraal waterbeheer."),
  28: ([L], ["noordwesterstorm", "opstuwing", "hoge rivierafvoer", "IJsselmeer", "redenering in stappen"],
       "In drie stappen beschrijven waardoor het Reevediep tijdens een noordwesterstorm in de winter volstroomde."),
 },
 "kaarten": [("mn", [26, 28])],
},
"De Afrikaanderwijk in Rotterdam": {
 "labels": {"b19": "bron 19: de Afrikaanderwijk",
            "b20": "bron 20: zuidover van de Nieuwe Maas, Rotterdam",
            "b21": "bron 21: Kop van Zuid met de Erasmusbrug",
            "b22": "bron 22: sloop in de Afrikaanderwijk",
            "b23": "bron 23: artist’s impression nieuwbouw in de Afrikaanderwijk"},
 "desc": {"b19": "Zwart-witte luchtfoto 'De Afrikaanderwijk in 1950' met dicht opeengebouwde woonblokken van drie tot "
                 "vier verdiepingen.",
          "b20": "Schuine luchtfoto van de zuidoever van de Nieuwe Maas in Rotterdam met de Erasmusbrug, de Kop van "
                 "Zuid en de Afrikaanderwijk (omlijnd).",
          "b21": "Foto van de Erasmusbrug met hoge kantoor- en woontorens op de Kop van Zuid.",
          "b22": "Foto van een braakliggend terrein met puin en een half gesloopt woonblok.",
          "b23": "Artist's impression van nieuwe appartementencomplexen van vier tot zes verdiepingen rond groene "
                 "binnentuinen."},
 "q": {
  29: ([L], ["multiculturele wijk", "arbeidsmigratie", "havens", "werkgelegenheid"],
       "Aangeven waarom juist in Rotterdam een van de eerste multiculturele wijken ontstond."),
  30: ([L], ["stedelijke transformatie", "ligging", "woningkenmerken", "oude haventerreinen"],
       "Met de ligging en twee woningkenmerken aangeven waarom de Afrikaanderwijk geschikt is voor transformatie."),
  31: ([L], ["grootstedelijke functies", "gentrificatie", "bestemmingsplan", "belangen", "redenering"],
       "Beredeneren waarom de beleidsvisie voor de zuidoever kan botsen met de belangen van de bewoners."),
  32: ([L], ["sociale veiligheid", "sociale cohesie", "openbare ruimte", "stedelijke transformatie"],
       "Een oorzaak geven waardoor de sociale veiligheid na de transformatie kan toenemen en kan afnemen."),
 }},
}
