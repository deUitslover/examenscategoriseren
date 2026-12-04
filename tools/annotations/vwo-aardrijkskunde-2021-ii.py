# Annotaties (STAP 1B, 3-4) voor VWO-AK-21-II-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/VWO-AK-21-II-O.pdf vwo-aardrijkskunde-2021-ii --tail 8@345
# (--tail 8@345: de antwoordtabel a/b/c onder vraag 8 hoort bij vraag 8)
#   python3 tools/ak_emit.py output/vwo-aardrijkskunde-2021-ii tools/annotations/vwo-aardrijkskunde-2021-ii.py
SOURCE = "VWO Aardrijkskunde 2021-II"
KPDF = "pdfs/VWO-AK-21-II-K.pdf"

S = "Samenhang en verscheidenheid in de wereld"
A = "De aarde als natuurlijk systeem; samenhangen en diversiteit"
G = "Afbakening en gebiedskenmerken (Zuid-Amerika)"
L = "Nationale en regionale vraagstukken"

KAARTEN = {
    "pt": dict(page=10, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek: wereldkaart met de tektonische platen en hun namen (o.a. Noord-Amerikaanse en "
                    "Euraziatische plaat). Legenda o.a.: plaatgrens, oceanische rug, trog, actieve subductie, transforme "
                    "plaatgrens, slenk, beweging van platen in cm/jaar, epicentra van aardbevingen, vulkanen, hotspots. "
                    "De kaart laat zien op welke plaat Groenland ligt."),
    "np": dict(page=6, slug="noordpoolgebied", title="Noordpoolgebied",
               desc="Noordpoolgebied (Grote Bosatlas 55e editie, kaartblad 274A en 274B), twee kaarten in azimutale "
                    "projectie, schaal 1: 50.000.000: A. overzichtskaart Noordpoolgebied (o.a. landijs en de grens van het "
                    "pakijs) en B. territoriale aanspraken en militaire bases Noordpoolgebied (gebieden geclaimd door "
                    "o.a. Canada, Denemarken (Groenland), Noorwegen, Rusland en de Verenigde Staten; militaire bases). De kaarten tonen Groenland, de ijskap en de "
                    "omliggende landen rond de Noordelijke IJszee."),
    "hl": dict(page=12, slug="aarde-hoge-en-lagedrukgebieden-en-itcz", title="Aarde Hoge- en lagedrukgebieden en ITCZ",
               desc="Aarde Hoge- en lagedrukgebieden en ITCZ (Alcarta 1e editie, kaartblad 226A): vier wereldkaarten "
                    "(in januari, in maart, in juli, in september), schaal 1: 180.000.000. Legenda: gemiddelde luchtdruk "
                    "in hectopascal, drukcentra (lage luchtdruk, hoge luchtdruk), intertropische convergentiezone (ITCZ), "
                    "gemiddelde windkracht in meters per seconde. De kaarten tonen de ligging van hoge- en "
                    "lagedrukgebieden, de windrichtingen en de verschuiving van de ITCZ door het jaar."),
    "kz": dict(page=11, slug="aarde-klimaatgebieden-zeestromen", title="Aarde Klimaatgebieden / Zeestromen",
               desc="Aarde Klimaatgebieden / Zeestromen: wereldkaart met de klimaatgebieden volgens Köppen (A. tropische "
                    "regenklimaten, B. droge klimaten, C. maritieme klimaten van de gematigde zone, D. continentale "
                    "klimaten, E. polaire klimaten) en de zeestromen (relatief warme zeestroom, relatief koude zeestroom), "
                    "met inzetkaart A. Stromingssysteem. De kaart toont o.a. de warme en koude zeestromen rond Groenland."),
    "etv": dict(page=13, slug="europa-tektoniek-en-vulkanisme", title="Europa Tektoniek en vulkanisme",
                desc="Europa Tektoniek en vulkanisme (Grote Bosatlas 55e editie, kaartblad 80A), schaal 1: 20.000.000. "
                     "Legenda: aardbevingsrisico (laag-hoog), aardbevingen met kracht volgens de schaal van Richter, "
                     "vulkanen, typen plaatgrenzen (divergent, transform, convergent, subductie), hoofdbewegingsrichting "
                     "van de platen, hotspot. De kaart toont o.a. de Euraziatische, Afrikaanse, Anatolische, Arabische en "
                     "Iberische plaat en de plaatgrenzen in het oostelijk deel van het Middellandse Zeegebied."),
    "mz": dict(page=7, slug="middellandse-zeegebied", title="Middellandse Zeegebied",
               desc="Middellandse Zeegebied (Alcarta 1e editie, kaartblad 122A), schaal 1: 13.500.000. Natuurkundige "
                    "kaart met hoogte- en dieptekleuren, rivieren, meren, stuwdammen, plaatsen, grenzen en verkeer. De "
                    "kaart toont het reliëf en de rivieren van het Griekse vasteland en de Griekse eilanden."),
    "zan": dict(page=4, rotate=90, slug="zuid-amerika-natuurkundig", title="Zuid-Amerika natuurkundig",
                desc="Zuid-Amerika natuurkundig (Grote Bosatlas 55e editie, kaartblad 220), schaal 1: 35.000.000. "
                     "Overzichtskaart met hoogte- en dieptekleuren, landijs/gletsjers, rivieren, hoogtepunten en "
                     "plaatsen. De kaart toont het Andesgebergte met de Aconcagua en de bergen in het noorden van Chili."),
    "nlg": dict(page=14, rotate=90, slug="nederland-geologie", title="Nederland Geologie",
                desc="Nederland Geologie (Grote Bosatlas 55e editie, kaartblad 29), schaal 1: 1.200.000. Geologische "
                     "kaart met de afzettingen aan het oppervlak uit het holoceen (o.a. veen, klei en zand) en het "
                     "pleistoceen. De kaart laat zien dat de ondergrond in het westen van Nederland voor een groot deel "
                     "uit veen bestaat."),
}

EX = {
"Een wereld vol unicorns": {
 "labels": {"b1": "bron 1: unicorns", "b2": "bron 2: spreiding en geschatte waarde van unicorns"},
 "desc": {"b2": "Anamorfosekaart van de wereld waarin unicorns als cirkels zijn weergegeven; de grootte van een cirkel is de "
                "waarde in 2017 (in miljarden dollars: $1, $5, $10, $50) en de kleur de sector (o.a. financiële technologie, "
                "hardware, gezondheidszorg, internet software en service, software voor grote data analyse, cybersecurity, "
                "handel via internet/marktplaats, onderwijstechnologie, media en sociale media, mobiele software en service, "
                "diensten op aanvraag, vastgoed, overig). De meeste en grootste unicorns liggen in de Verenigde Staten "
                "(o.a. Uber, Airbnb, SpaceX, WeWork) en China (o.a. Didi Chuxing, Xiaomi); verder o.a. India, Singapore, "
                "Indonesië, Zuid-Korea, Japan en Europese landen."},
 "q": {
  1: ([S], ["mondialisering", "tijdruimtecompressie", "ict", "start-ups", "dimensies"],
      "Twee oorzaken uit verschillende dimensies geven waardoor unicorns veel sneller in waarde stijgen dan bedrijven uit de twintigste eeuw."),
  2: ([S], ["anamorfosekaart", "kaartsoorten", "kaart lezen", "kaartvaardigheid"],
      "Aangeven waaraan je kunt zien dat een kaart een anamorfosekaart is."),
  3: ([S], ["sociaal-culturele dimensie", "Engelse taal", "unicorns", "kennis", "redeneren"],
      "Vanuit de sociaal-culturele dimensie beredeneren waarom India en Singapore meer unicorns hebben dan Rusland en Japan."),
  4: ([S], ["schaalniveau", "politiek-economisch", "mondiale markt", "multinationale ondernemingen", "redeneren"],
      "Vanuit politiek-economisch oogpunt beredeneren waarom unicorns uit de VS en China op een ander schaalniveau actief zijn."),
 }},
"Groenland": {
 "labels": {"b3": "bron 3: Groenland is niet te koop",
            "b4": "bron 4: geologische bouw en gebergtevorming",
            "b5": "bron 5: Noordpoolgebied: oorspronkelijke bevolking en bevolkingscentra",
            "b6": "bron 6: export vanuit Groenland (2017)"},
 "desc": {"b3": "Foto: de hoofdstad van Groenland: Nuuk.",
          "b4": "Wereldkaart van de geologische bouw en gebergtevorming met o.a. alpiene (jonge), hercynische en caledonische "
                "plooiingsgebieden, oude schilden (o.a. Canadese schild), riftzones en diepzeetroggen.",
          "b5": "Kaart van het Noordpoolgebied in azimutale projectie met de oorspronkelijke bevolking (o.a. Inuit/Eskimo's, "
                "Fins-Oegrische volken, Altaïsche volken, Paleo-Aziatische volken) en nederzettingen boven de poolcirkel naar "
                "aantal inwoners (500-1000, 1000-5000, 5000-10000, 10000 of meer). Schaal 0-525-1050 km.",
          "b6": "Twee cirkeldiagrammen. a producten: schaaldieren 38%, diepgevroren vis 38%, bewerkte schaaldieren 14%, "
                "visfilet 7%, overig 3%. b exportbestemmingen: Denemarken 55%, China 15%, Rusland 10%, Japan 8%, overige landen 12%."},
 "kaarten": [("pt", [5]), ("np", [5, 6, 7, 8]), ("hl", [7]), ("kz", [8])],
 "links": {11: ["b3"]},
 "text": {"q8": "Gebruik het kaartenkatern. De bevolkingsspreiding (zie bron 5) hangt samen met de temperatuurverdeling in "
                "Groenland. 3p 8 Noteer de letters a, b en c uit onderstaande tabel op je antwoordblad. Schrijf achter elke "
                "letter wat op die plek in de tabel moet staan.\n"
                "temperatuurverdeling in Groenland | oorzaak temperatuurverdeling\n"
                "Het zuiden van Groenland is warmer dan het noorden. | Het zuiden van Groenland ligt op lagere breedte dan het noorden.\n"
                "De kustgebieden van Groenland zijn warmer dan het binnenland. | a\n"
                "b | c"},
 "q": {
  5: ([S, A], ["indeling van de wereld", "geologische bouw", "Canadese schild", "sociaalgeografisch", "argumenten"],
      "Argumenten geven om Groenland geologisch bij Noord-Amerika en sociaalgeografisch bij Europa in te delen."),
  6: ([S], ["azimutale projectie", "kaartprojectie", "meridianen", "parallellen", "juist/onjuist"],
      "Uitspraken over kaarten in azimutale projectie van het Noordpoolgebied beoordelen."),
  7: ([A], ["hogedrukgebied", "ijskap", "stijgingsregen", "neerslag", "luchtstromen"],
      "Verklaren waarom in het centrale deel van Groenland nauwelijks neerslag valt en hoe neerslag in de kustgebieden ontstaat."),
  8: ([A], ["temperatuurverdeling", "warme zeestroom", "matigende invloed van zee", "klimaatfactoren", "kaart lezen"],
      "Een tabel over de temperatuurverdeling in Groenland en de oorzaken daarvan aanvullen."),
  9: ([S], ["handelsbalans", "export", "grondstofafhankelijkheid", "cirkeldiagram lezen"],
      "Met gegevens uit bronnen aantonen dat Groenland een negatieve handelsbalans heeft."),
  10: ([S], ["geopolitiek", "grondstoffen", "klimaatverandering", "dimensies", "redeneren"],
       "In stappen beredeneren waarom grootmachten toenemende interesse in Groenland tonen, beginnend vanuit de dimensie natuur."),
  11: ([S], ["autonomie", "onafhankelijkheid", "economische afhankelijkheid", "politieke dimensie", "argumenteren"],
       "Beargumenteren dat veel Groenlanders tegen volledige onafhankelijkheid van Denemarken waren."),
 }},
"Geografische Kos(t)": {
 "labels": {"b7": "bron 7: aardbeving op Kos treft toeristen",
            "b8": "bron 8: tektonische situatie bij de Egeïsche Zee"},
 "desc": {"b8": "Kaart van de Egeïsche Zee met Griekenland, Turkije, Kreta en Kos. Legenda: eilandenboog uit het Mioceen, "
                "eilandenboog met actief vulkanisme, subductiezone, actieve vulkaan, bewegingsrichting van de plaat. "
                "Schaal 0-80-160 km."},
 "kaarten": [("etv", [12, 13]), ("mz", [14])],
 "q": {
  12: ([A], ["convergente plaatgrens", "transforme plaatgrens", "aardbevingen", "tektonische platen", "Middellandse Zeegebied"],
       "De platen noemen die betrokken zijn bij de aardbeving op Kos en twee transform bewegende platen in het oostelijk Middellandse Zeegebied."),
  13: ([A], ["subductie", "eilandenboog", "vulkanisme", "magma", "Middellandse Zeegebied"],
       "Aangeven in welke richting de subductiezone verschuift en beschrijven waarom alleen de jonge eilandenboog vulkanisch actief is."),
  14: ([A], ["waterbalans", "watertekort", "toerisme", "Middellandse Zeegebied", "kaart lezen"],
       "Twee oorzaken geven waardoor de waterbalans op Griekse vakantie-eilanden meer onder druk staat dan op het vasteland."),
  15: ([A], ["landdegradatie", "erosie", "mediterrane landbouw", "boomgaarden", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom mediterrane tuinbouw landdegradatie in de regentijd beter tegengaat dan akkerbouw."),
 }},
"Zuid-Amerika en twee andere ontwikkelingsregio's": {
 "labels": {"b9": "bron 9: demografische gegevens van drie ontwikkelingsregio's",
            "b10": "bron 10: bevolkingsdiagrammen van drie ontwikkelingsregio's"},
 "text": {"b9": "bron 9\nDemografische gegevens van drie ontwikkelingsregio's\n"
                "Gemiddeld geboortecijfer (per 1.000 inwoners): 1960-1965 / 1990-1995 / 2015-2020\n"
                "Zuid-Amerika: 39,4 / 24,5 / 15,5\nZuid-Azië: 42,6 / 31,1 / 19,7\nSub-Sahara Afrika: 47,4 / 43,3 / 35,7\n"
                "Gemiddeld sterftecijfer (per 1.000 inwoners): 1960-1965 / 1990-1995 / 2015-2020\n"
                "Zuid-Amerika: 12,2 / 6,9 / 6,3\nZuid-Azië: 20,8 / 9,9 / 7,0\nSub-Sahara Afrika: 23,3 / 16,3 / 9,0\n"
                "Gemiddelde verstedelijkingsgraad: 1960-1965 / 1990-1995 / 2015-2020\n"
                "Zuid-Amerika: 53,9 / 75,6 / 84,0\nZuid-Azië: 17,8 / 27,2 / 35,6\nSub-Sahara Afrika: 15,7 / 28,6 / 40,1"},
 "desc": {"b10": "Bevolkingsdiagrammen (mannen en vrouwen per leeftijdsgroep van 0-4 tot 100+, in %) voor 1960, 1990 en 2020 "
                 "van bron 10a Zuid-Amerika, bron 10b Zuid-Azië en bron 10c Sub-Sahara Afrika."},
 "q": {
  16: ([G], ["demografische transitie", "geboortecijfer", "bevolkingsdiagram", "vergelijking ontwikkelingsregio's"],
       "Met gegevens uit een tabel en bevolkingsdiagrammen aantonen dat Zuid-Amerika de demografische transitie verder heeft doorlopen."),
  17: ([G], ["demografische druk", "bevolkingsopbouw", "verstedelijking", "dimensies", "geboortebeperking"],
       "Twee oorzaken uit verschillende dimensies geven voor de afname van de demografische druk in Zuid-Amerika."),
  18: ([G], ["regionale samenwerking", "politiek-historisch", "kolonialisme", "vergelijking ontwikkelingsregio's", "redeneren"],
       "Politiek-historisch beredeneren waarom interne relaties binnen Zuid-Amerika eenvoudiger tot stand komen dan in Sub-Sahara Afrika."),
  19: ([G], ["oligarchie", "gini-coëfficiënt", "populisme", "globalisering", "inkomensongelijkheid"],
       "Aangeven hoe oligarchische systemen tot een hoge gini-coëfficiënt leiden en hoe globalisering bijdraagt aan populisme in Zuid-Amerika."),
 }},
"De Aconcagua, de hoogste berg van de Andes": {
 "labels": {"b11": "bron 11: de Aconcagua",
            "b12": "bron 12: verschuiving van de continenten",
            "b13": "bron 13: tektoniek en vulkanisme",
            "b14": "bron 14: vlakke subductie",
            "b15": "bron 15: windroos van de Aconcagua"},
 "desc": {"b11": "Foto van de Aconcagua met een bord 'Cerro Aconcagua 6.962 m, Parque Provincial Aconcagua, Mendoza - Argentina'.",
          "b12": "Vijf wereldkaartjes met de ligging van de continenten 225 miljoen jaar geleden (einde perm), 180 miljoen jaar "
                 "geleden (begin jura), 135 miljoen jaar geleden (begin krijt), 65 miljoen jaar geleden (begin tertiair) en de "
                 "tegenwoordige ligging, met pijlen voor de bewegingsrichting. Legenda: positie van Nederland; AF Afrika, "
                 "AN Antarctica, AR Arabië, AU Australië, IN India, EA Eurazië, NA Noord-Amerika, ZA Zuid-Amerika.",
          "b13": "Kaart van Zuid-Amerika met de Nazcaplaat, de Zuid-Amerikaanse plaat, de Caribische plaat en de Noord-Andes-plaat, "
                 "het aardbevingsrisico (laag-hoog), aardbevingen na 1980 naar kracht op de schaal van Richter, vulkanen (met "
                 "jaartal van de meest recente uitbarsting), hotspots, typen plaatgrenzen (divergent, transform, convergent, "
                 "subductie) en hoofdbewegingsrichting van de platen.",
          "b14": "Dwarsdoorsnede van vlakke subductie: oceanische korst die vrijwel horizontaal onder de continentale korst "
                 "schuift, boven de asthenosfeer. Legenda: plaatbeweging, breuk, aardbeving.",
          "b15": "Windroos van de Aconcagua met het aantal uur per jaar (0-2000 uur) per windrichting (N, NNO, ... NNW) en "
                 "windsnelheid (5-11 km/u, 12-18 km/u, 19-27 km/u, >28 km/u); de wind komt vooral uit het westen."},
 "kaarten": [("zan", [22]), ("hl", [22])],
 "q": {
  20: ([G, A], ["actieve continentrand", "subductie", "Pangea", "continentverschuiving", "oorzaak-gevolgrelatie"],
       "Uitleggen dat de actieve continentrand aan de westkust van Zuid-Amerika ontstond toen Zuid-Amerika van Afrika losraakte."),
  21: ([G, A], ["vlakke subductie", "oceanische korst", "vulkanisme", "aardbevingen", "Andes"],
       "De oorzaak van vlakke subductie geven en twee geologische gevolgen ervan noemen."),
  22: ([G, A], ["breedteligging", "aanlandige wind", "gletsjers", "neerslag", "Andes", "oorzaak-gevolgrelatie"],
       "Verklaren waarom op de Aconcagua wel en in het noorden van Chili geen sneeuwvelden en gletsjers liggen."),
 }},
"Waterbeheer in tijden van droogte": {
 "labels": {"b16": "bron 16: de waterkamer in Lelystad",
            "b17": "bron 17: waterverdeling in de zomer",
            "b18": "bron 18: de verdringingsreeks"},
 "text": {"b18": "bron 18\nDe verdringingsreeks\nDe verdringingsreeks geeft de rangorde van maatschappelijke behoeften aan die "
                 "bij de verdeling van het beschikbare water in tijden van droogte wordt gehanteerd.\n"
                 "categorie 1: De veiligheid garanderen en het voorkomen van onomkeerbare schade als gevolg van inklinking van veen.\n"
                 "categorie 2: Voorkomen dat de drinkwater- en energievoorziening in gevaar komt.\n"
                 "categorie 3: Voorkomen dat de voedselvoorziening in gevaar komt. Er moet voldoende water zijn om kapitaalintensieve gewassen te beregenen.\n"
                 "categorie 4: Overige belangen zoals, water-recreatie, kleinschalige landbouwactiviteiten en binnenvisserij veiligstellen."},
 "desc": {"b16": "Foto: maatregel tijdens langdurige droogte: beregening van veendijken (een schip sproeit water over een dijk).",
          "b17": "Schematische kaart van Nederland met de waterverdeling in de zomer: aanvoer uit het IJsselmeer, aanvoer uit Lek, "
                 "Brielse Meer en A'dam-Rijnkanaal, aanvoer uit Rijn, IJssel en Waal, aanvoer uit Maas, geen aanvoer uit "
                 "hoofdwatersysteem (Zeeland) en geen aanvoer (Waddeneilanden), met bij de pijlen de hoeveelheden aanvoer en "
                 "afvoer in m³/s. Legenda: aanvoer vanuit "
                 "rivieren, afvoer naar zee, sluizen en stuwen: 4 'hoofdkranen', 8 'nevenkranen'."},
 "kaarten": [("nlg", [25])],
 "q": {
  23: ([L], ["wateroverschot", "watertekort", "neerslagoverschot", "klimaatverandering", "rivieren"],
       "De oorzaken van wateroverschot in Nederland en de klimatologische oorzaak van toenemende watertekorten geven."),
  24: ([L], ["IJsselmeer", "waterpeil", "zoetwatervoorraad", "Afsluitdijk", "waterbeheer"],
       "De functie van de hoofdkranen in de Afsluitdijk geven en beredeneren waarom het IJsselmeerpeil in de zomer hoger is."),
  25: ([L], ["verdringingsreeks", "inklinking", "veengebieden", "dimensies", "watertekort"],
       "Argumenten uit verschillende dimensies geven waarom het westen van Nederland bij droogte voorrang krijgt bij de waterverdeling."),
  26: ([L], ["verzilting", "waterkwaliteit", "droogte", "zoute kwel", "lage rivierafvoer"],
       "Aangeven waardoor bij extreme droogte vooral in het westen van Nederland de waterkwaliteit in gevaar komt."),
 }},
"Buiksloterham: wijk van de toekomst": {
 "labels": {"b19": "bron 19: drie omschrijvingen van ideeën over toekomstige steden",
            "b20": "bron 20: Buiksloterham: wijk van de toekomst",
            "b21": "bron 21: Buiksloterham",
            "b22": "bron 22: Schoonschip"},
 "links": {30: ["b20", "b21", "b22"]},
 "desc": {"b20": "Kaart: ligging Buiksloterham in Amsterdam-Noord, aan het IJ, met de stadsdelen van Amsterdam (Westpoort, West, "
                 "Centrum, Noord, Oost, Zuid, Nieuw-West, Zuid-Oost) en omliggende plaatsen (Zaandam, Landsmeer, Amstelveen, "
                 "Diemen, Weesp) en Schiphol. Schaal 0-1,5-3 km.",
          "b21": "Luchtfoto van Buiksloterham met de ligging van Cityplot en Schoonschip aan het water.",
          "b22": "Foto van Schoonschip: drijvende woningen in een kanaal met op de achtergrond nieuwbouw en een bouwkraan."},
 "q": {
  27: ([L], ["smart city", "creatieve stad", "sustainable city", "stedelijke ontwikkeling", "begrippen koppelen"],
       "De begrippen creatieve stad, smart city en sustainable city koppelen aan omschrijvingen van toekomstige steden."),
  28: ([L], ["herontwikkeling", "herstructurering", "voormalig industriegebied", "bereikbaarheid", "locatiefactoren"],
       "Twee redenen geven waarom Buiksloterham een geschikte locatie voor herontwikkeling is."),
  29: ([L], ["duurzaamheid", "stedelijke vraagstukken", "klimaatadaptief bouwen", "wateroverlast", "energietransitie"],
       "Twee stedelijke vraagstukken rond duurzaamheid noemen en de oplossing die daarvoor in Buiksloterham bedacht is."),
  30: ([L], ["leefbaarheid", "sociale cohesie", "woningvoorraad", "argumenteren", "buurtniveau"],
       "Kiezen welke buurt het meest bijdraagt aan de leefbaarheid van Buiksloterham en die keuze beargumenteren."),
 }},
}
