# Annotaties (STAP 1B, 3-4) voor VWO-AK-22-III-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/VWO-AK-22-III-O.pdf vwo-aardrijkskunde-2022-iii --tail 13@335
# (--tail 13@335: de antwoordkeuzes A-D onder "Noteer alleen de letter van het juiste antwoord."
#  horen bij vraag 13, niet bij de inleiding van vraag 14)
#   python3 tools/ak_emit.py output/vwo-aardrijkskunde-2022-iii tools/annotations/vwo-aardrijkskunde-2022-iii.py
SOURCE = "VWO Aardrijkskunde 2022-III"
KPDF = "pdfs/VWO-AK-22-III-K.pdf"

S = "Samenhang en verscheidenheid in de wereld"
A = "De aarde als natuurlijk systeem; samenhangen en diversiteit"
G = "Afbakening en gebiedskenmerken (Zuid-Amerika)"
L = "Nationale en regionale vraagstukken"

KAARTEN = {
    "zas": dict(page=6, rotate=90, slug="zuid-amerika-staatkundig", title="Zuid-Amerika staatkundig",
                desc="Zuid-Amerika staatkundig (Grote Bosatlas 55e editie, kaartblad 221). Staatkundige kaart met landen, "
                     "hoofdsteden, plaatsen naar inwonertal en verkeersverbindingen. De kaart toont de grote metropolen, "
                     "zoals São Paulo en Rio de Janeiro aan de oostkust, en de steden in de Andeslanden."),
    "zan": dict(page=5, rotate=90, slug="zuid-amerika-natuurkundig", title="Zuid-Amerika natuurkundig",
                desc="Zuid-Amerika natuurkundig (Alcarta 1e editie, kaartblad 196), schaal 1: 20.000.000. Natuurkundige "
                     "overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen en grenzen. De kaart toont de hoge "
                     "Andes langs de westkust en de ligging van de steden in de Andesregio en aan de oostkust."),
    "mzg": dict(page=9, slug="middellandse-zeegebied", title="Middellandse Zeegebied",
                desc="Middellandse Zeegebied (Alcarta 1e editie, kaartblad 122A), schaal 1: 12.000.000. Natuurkundige "
                     "overzichtskaart met hoogte- en dieptekleuren, landsgrenzen, plaatsen en verkeersverbindingen. De kaart "
                     "toont de landen ten noorden en ten zuiden van de Middellandse Zee en de ligging van Turkije."),
    "eu": dict(page=3, slug="europa", title="Europa",
               desc="Europa (Grote Bosatlas 55e editie, kaartblad 72/73), schaal 1: 17.500.000. Staatkundige kaart met "
                    "landen, hoofdsteden, plaatsen naar inwonertal en verkeersverbindingen. De kaart toont de staatkundige "
                    "indeling van Europa en de ligging van Turkije ten opzichte van de andere landen rond de Middellandse Zee."),
    "au": dict(page=8, slug="australie-en-nieuw-zeeland", title="Australië en Nieuw-Zeeland",
               desc="Australië en Nieuw-Zeeland (Alcarta 1e editie, kaartblad 172/173), schaal 1: 19.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, woestijnen, rivieren en plaatsen. De kaart toont de "
                    "ligging van Uluru en Alice Springs in het midden van Australië, rond de Steenbokskeerkring."),
    "kl": dict(page=13, slug="aarde-klimaat", title="Aarde Klimaat",
               desc="Aarde Klimaat (Grote Bosatlas 55e editie, kaartblad 240A en C, 240B en D). Vier wereldkaarten: "
                    "temperatuur en neerslag in januari, temperatuur en neerslag in juli, luchtdruk en winden in januari, "
                    "luchtdruk en winden in juli. Legenda o.a.: neerslag in mm, isothermen, hoge- en lagedrukgebieden, "
                    "overheersende windrichting, ITCZ. De kaarten tonen de verschuiving van de drukgebieden en de "
                    "neerslag over het jaar, o.a. boven Australië en Oost-Afrika."),
    "pt": dict(page=12, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 1e editie, kaartblad 218A), schaal 1: 90.000.000. Wereldkaart met de "
                    "lithosfeerplaten (o.a. Afrikaanse, Somalische, Cocos- en Nazcaplaat), plaatgrenzen (divergent, "
                    "convergent/subductie, transform), bewegingsrichting van de platen, hotspots, vulkanen en aardbevingen. "
                    "De kaart toont de Oost-Afrikaanse riftzone en de Galápagos-hotspot tussen de Cocos- en de Nazcaplaat."),
    "af": dict(page=7, slug="afrika-natuurkundig", title="Afrika natuurkundig",
               desc="Afrika natuurkundig (Grote Bosatlas 55e editie, kaartblad 180/181), schaal 1: 36.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, meren en plaatsen. De kaart toont het "
                    "Ethiopisch Hoogland, de Omo en het langgerekte Turkanameer in de Oost-Afrikaanse slenk."),
    "kz": dict(page=14, slug="aarde-klimaatgebieden-zeestromen", title="Aarde Klimaatgebieden / Zeestromen",
               desc="Aarde Klimaatgebieden / Zeestromen (Grote Bosatlas 55e editie, kaartblad 244), schaal 1: 90.000.000. "
                    "Wereldkaart met de klimaatgebieden volgens Köppen en de warme en koude zeestromen, met inzetkaart van "
                    "het mondiale stromingssysteem. De kaart toont de koude Humboldtstroom langs de westkust van "
                    "Zuid-Amerika tot bij de Galápagoseilanden."),
    "go": dict(page=15, slug="grote-oceaan-tropisch-weerpatroon", title="Grote Oceaan Tropisch weerpatroon",
               desc="Grote Oceaan Tropisch weerpatroon (Alcarta 1e editie, kaartblad 229D). Kaartjes van de tropische Grote "
                    "Oceaan in een normale situatie, tijdens El Niño en tijdens La Niña, met de temperatuur van het "
                    "oceaanoppervlak, hoge- en lagedrukgebieden, passaatwinden en zeestromen, en een tijdbalk met El Niño- "
                    "en La Niña-jaren. De kaarten tonen hoe bij El Niño warm water naar de westkust van Zuid-Amerika stroomt."),
    "mnl": dict(page=11, slug="midden-nederland", title="Midden-Nederland",
                desc="Midden-Nederland (Grote Bosatlas 55e editie, kaartblad 22/23), schaal 1: 700.000. Topografische kaart "
                     "met bodemgebruik, hoogte, wegen, spoorwegen (met intercitystations), plaatsen en waterwegen. De kaart "
                     "toont o.a. de hoge zandgronden van de Veluwe tussen IJssel en Neder-Rijn, het IJsselmeer en "
                     "Markermeer, en de ligging van Purmerend ten noorden van Amsterdam."),
}

EX = {
"Mobiliteit in megalopolis BosWash": {
 "labels": {"b1": "bron 1: megalopolis BosWash",
            "b2": "bron 2: reistijden naar het werk in New York met de auto en het openbaar vervoer"},
 "desc": {"b1": "Kaart van het noordoosten van de Verenigde Staten (van Boston tot Washington) met de bevolkingsdichtheid "
                "(inwoners/km²: 1 - 50 tot meer dan 1000), VS-stadsregio's (Metropolitan Statistical Areas) met meer dan 4 "
                "mln. inwoners, met 1 - 4 mln. inwoners en met minder dan 1 mln. inwoners, landsgrenzen, staatsgrenzen en "
                "kleine steden en dorpen.",
          "b2": "Twee kaarten van New York met de reistijd naar het werk in minuten (30, 40, 50, 60), links met de auto en "
                "rechts met het openbaar vervoer; met de grens van New York City, wegen, water en Manhattan. Schaal "
                "0-15-30 km."},
 "q": {
  1: ([S, G], ["megalopolis", "metropool", "verstedelijking", "São Paulo", "Rio de Janeiro", "kaart lezen"],
      "Het begrip megalopolis omschrijven en de twee metropolen van de grootste megalopolis van Zuid-Amerika noemen."),
  2: ([S], ["wereldstad", "politieke dimensie", "schaalniveau", "dimensies van globalisering", "New York"],
      "Met de politieke en twee andere dimensies laten zien dat Washington D.C. en New York wereldsteden zijn."),
  3: ([S], ["relatieve afstand", "bereikbaarheid", "openbaar vervoer", "forenzen", "juist/onjuist", "kaart lezen"],
      "Uitspraken over kaarten van reistijden naar het werk in New York beoordelen."),
  4: ([S], ["smart city", "mobiliteit", "verkeerscongestie", "woon-werkverkeer", "stadsbestuur"],
      "Vanuit het concept smart city een oplossing beschrijven voor het verkeersinfarct in BosWash."),
 },
 "kaarten": [("zas", [1])]},
"De ontwikkeling van landen rondom de Middellandse Zee": {
 "labels": {"b3": "bron 3: gegevens van zes landen rondom de Middellandse Zee",
            "b4": "bron 4: jaarlijkse groei stedelijke bevolking (in %)",
            "b5": "bron 5: leeftijdsgrafieken van Algerije, Egypte, Italië en Turkije"},
 "text": {"b3": "bron 3\nGegevens van zes landen rondom de Middellandse Zee\n"
                "land | bnp/hoofd in $ (2019) | HDI¹⁾ 2019 | rangorde HDI 2020 | verstedelijkingsgraad (2018) | totaal aantal inwoners 2020\n"
                "Algerije | 11.174 | 0.75 | 91 | 73% | 43.851.044\n"
                "Egypte | 11.466 | 0.71 | 116 | 43% | 102.334.404\n"
                "Griekenland | 30.155 | 0.89 | 32 | 85% | 10.423.054\n"
                "Italië | 42.776 | 0.89 | 29 | 69% | 60.461.826\n"
                "Spanje | 40.975 | 0.90 | 25 | 80% | 46.754.778\n"
                "Turkije | 27.701 | 0.82 | 54 | 89% | 84.339.067\n"
                "noot 1 De afkorting HDI staat voor Human Development Index / VN-welzijnsindex."},
 "desc": {"b4": "Lijngrafiek van de jaarlijkse groei van de stedelijke bevolking (in %) van 1960 tot 2018 voor Algerije (A), "
                "Egypte (E), Griekenland (G), Italië (I), Spanje (S) en Turkije (T).",
          "b5": "Vier bevolkingspiramides (leeftijdsgrafiek a tot en met d), mannen en vrouwen per leeftijdsgroep van 0-4 "
                "tot 100+, in miljoenen; de grafieken verschillen in schaal en in vorm (van een brede basis tot een smalle "
                "basis met het breedste deel bij de middelbare leeftijden)."},
 "links": {6: ["b3"]},
 "q": {
  5: ([S], ["verstedelijkingsgraad", "verstedelijkingstempo", "stedelijke groei", "tabel lezen", "grafiek lezen"],
      "Met een tabel en een grafiek bepalen in welk land de stedelijke bevolking absoluut en relatief het sterkst groeide."),
  6: ([S], ["HDI", "bnp per hoofd", "indicatoren", "economische dimensie", "sociaal-culturele dimensie"],
      "Oorzaken geven waardoor Italië ondanks een hoog bnp per hoofd relatief laag scoort op de HDI."),
  7: ([S], ["bevolkingspiramide", "demografisch transitiemodel", "leeftijdsopbouw", "vergrijzing", "grafiek lezen"],
      "Leeftijdsgrafieken koppelen aan Algerije, Egypte, Italië en Turkije."),
  8: ([S, A], ["Middellandse Zeegebied", "cultuurgebieden", "ontwikkelingsniveau", "Europese Unie", "argumenteren"],
      "Beargumenteren of Turkije beter tot de landen ten noorden of ten zuiden van de Middellandse Zee gerekend kan worden."),
 },
 "kaarten": [("mzg", [8]), ("eu", [8])]},
"Uluru": {
 "labels": {"b6": "bron 6: Uluru",
            "b7": "bron 7: vijf fasen in het ontstaan van Uluru in willekeurige volgorde",
            "b8": "bron 8: blokdiagrammen van het ontstaan van de rotsformatie Uluru",
            "b9": "bron 9: klimaatdiagrammen van vier steden"},
 "desc": {"b6": "Foto van de rode zandstenen rotsformatie Uluru in een vlakte.",
          "b8": "Vijf blokdiagrammen (1 tot en met 5) van de fasen in het ontstaan van Uluru vanaf 550 miljoen jaar geleden, "
                "met de ligging van Uluru. Legenda: puinwaaier / sediment, gesteenten uit het paleozoïcum, zandsteen uit het "
                "precambrium, geplooide sedimentgesteenten, vulkanische gesteenten, ligging Uluru, breuken. Daaronder een "
                "geologische tijdbalk (miljoen jaar geleden) met de perioden van het precambrium tot het kenozoïcum en de "
                "Caledonische, Hercynische en Alpiene plooiing.",
          "b9": "Vier klimaatdiagrammen (a tot en met d) van steden met een woestijnklimaat (neerslag in mm per maand en "
                "temperatuur in °C). a: weinig neerslag, laagste temperatuur in juni - augustus; b: weinig neerslag, vrijwel "
                "gelijke temperatuur over het jaar; c: weinig neerslag, hoogste temperatuur in juni - augustus; d: neerslag "
                "vooral in juli - september."},
 "q": {
  9: ([A], ["gesteentekringloop", "sedimentatie", "plooiing", "verwering", "winderosie", "blokdiagram lezen"],
      "De fasen in de geologische ontstaanswijze van Uluru in de juiste volgorde zetten."),
  10: ([A], ["gelaagdheid", "sedimentgesteente", "plooiing", "endogene processen", "exogene processen", "verwering"],
       "Aangeven hoe de gelaagdheid en het verticale patroon van Uluru zijn ontstaan en door exogene processen versterkt worden."),
  11: ([A], ["klimaatdiagram lezen", "woestijnklimaat", "breedteligging", "luchtdrukverdeling", "hogedrukgebied"],
       "Het klimaatdiagram van Alice Springs kiezen met de breedteligging en de jaarlijkse luchtdrukverdeling."),
 },
 "kaarten": [("au", [11]), ("kl", [11])]},
"Het Turkanameer": {
 "labels": {"b10": "bron 10: het Turkanameer",
            "b11": "bron 11: de Gibe III-stuwdam in Ethiopië"},
 "desc": {"b10": "Kaart 'Ligging Turkanameer' met hoogte in meters (0 - 200 tot hoger dan 3.000), rivier en stuwdam (de Omo "
                 "en de Gibe III-stuwdam in Ethiopië; het Turkanameer op de grens van Ethiopië en Kenia; verder Zuid-Sudan, "
                 "Uganda en Somalië), schaal 0-150-300 km, met inzetkaart van Afrika. Daaronder twee satellietbeelden "
                 "'Binnenlandse delta bij de monding van de Omo in het Turkanameer' in 1973 en 2005, waarop de delta "
                 "gegroeid is; schaal 0-10-20 km.",
          "b11": "Met een luchtfoto van de Gibe III-stuwdam en het stuwmeer."},
 "q": {
  12: ([A], ["riftvallei", "slenk", "divergente plaatgrens", "endogene processen", "beschrijven in stappen"],
       "In twee stappen het ontstaan van het langgerekte dal van het Turkanameer beschrijven."),
  13: ([A], ["rivierregiem", "neerslagverdeling", "ITCZ", "regentijd", "kaart lezen"],
       "Bepalen in welke periode het Turkanameer vooral met water van de Omo gevuld wordt."),
  14: ([A], ["ontbossing", "rivierregiem", "piekafvoer", "infiltratie", "oorzaak-gevolgrelatie"],
       "Uitleggen hoe ontbossing in de bovenloop het regiem van de Omo onregelmatiger maakt."),
  15: ([A], ["stuwdam", "sedimentatie", "delta", "landdegradatie", "verzilting"],
       "Aangeven waarom de deltagroei door de stuwdam stopte en welke vorm van landdegradatie kan ontstaan."),
  16: ([A, S], ["stuwdam", "irrigatie", "overstromingen", "landbouw", "voor- en nadelen"],
       "Een voordeel en een nadeel van de Gibe III-stuwdam voor boeren rond het Turkanameer geven."),
 },
 "kaarten": [("pt", [12]), ("af", [12, 13]), ("kl", [13])]},
"Bevolking en infrastructuur in de Andesregio": {
 "labels": {"b12": "bron 12: de Andesregio",
            "b13": "bron 13: model van de ontwikkeling van het transportnetwerk in de Andesregio"},
 "desc": {"b12": "Kaart van het westen van Zuid-Amerika (Venezuela, Colombia, Ecuador, Peru, Bolivia) met de "
                 "bevolkingsspreiding (één stip = 50.000 personen); schaal 0-300-600 km.",
          "b13": "Model in vijf fasen van het transportnetwerk in de Andesregio, met drie zones (kustgebied, Andes, Selva): "
                 "I (vroeg-)koloniale periode, II (laat-)koloniale periode, III 19de eeuw, IV uitbreiding spoor in de 20ste "
                 "eeuw, V uitbreiding wegennetwerk in de 20ste eeuw. Steden zijn weergegeven als cirkels naar grootte, met "
                 "verbindingen ertussen."},
 "q": {
  17: ([G], ["verstedelijking", "Andesregio", "officiële talen", "midden-inkomenlanden", "juist/onjuist"],
       "Uitspraken over verstedelijking, taal en inkomensniveau in (de Andesregio van) Zuid-Amerika beoordelen."),
  18: ([G], ["bevolkingsspreiding", "Andes", "koloniale periode", "havensteden", "verstedelijking", "kaart lezen"],
       "Verklaren waarom de Andesregio van oudsher dichtbevolkt is maar de steden er kleiner zijn dan aan de oostkust."),
  19: ([G], ["economisch zwaartepunt", "transportnetwerk", "koloniale periode", "kustgebied", "beschrijven in stappen"],
       "In drie stappen de verschuiving van het economisch zwaartepunt in de Andesregio sinds de pre-koloniale periode beschrijven."),
  20: ([G], ["economische groei", "grondstofafhankelijkheid", "landlocked", "politieke instabiliteit", "Andesregio"],
       "Voor Venezuela en Bolivia een oorzaak geven van de achterblijvende economische groei."),
 },
 "kaarten": [("zan", [18]), ("zas", [18])]},
"De Galápagoseilanden": {
 "labels": {"b14": "bron 14: de Galápagoseilanden",
            "b15": "bron 15: de Galápagospinguïn"},
 "desc": {"b14": "Kaart 'Locatie Galápagoseilanden' met hoogte in meters (0 - 200 tot 1000 - 2000), de evenaar en de "
                 "eilanden Fernandina, Isabela, San Salvador/Santiago, Santa Cruz en San Cristóbal; schaal 0-30-60 km. "
                 "Inzetkaart 'ligging kaartfragment' met Cocoseiland en de evenaar; schaal 0-750-1500 km.",
          "b15": "Met een foto van Galápagospinguïns op een rots en een kaart 'Leefgebied van de Galápagospinguïns' met de "
                 "temperatuur van het oceaanoppervlak (22,5 tot 26,0 °C) tussen 2° NB en 3° ZB: koel water (blauw) ten "
                 "westen van Isabela, waar het leefgebied van de pinguïns ligt."},
 "q": {
  21: ([A], ["stollingsgesteente", "basalt", "hotspot", "vulkanisme", "oceanische korst"],
       "Het stollingsgesteente noemen waaruit de door hotspotvulkanisme ontstane Galápagoseilanden bestaan."),
  22: ([A, G], ["hotspot", "mantelpluim", "Cocosplaat", "Nazcaplaat", "plaatbeweging", "beschrijven in stappen"],
       "In twee stappen het verschil in ligging van Cocoseiland en de Galápagoseilanden ten opzichte van de hotspot beschrijven."),
  23: ([A, G], ["steppeklimaat", "koude zeestroom", "Humboldtstroom", "dalende lucht", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom de Galápagoseilanden ondanks hun ligging bij de evenaar een steppeklimaat hebben."),
  24: ([G, A], ["El Niño", "Humboldtstroom", "passaatwinden", "zeewatertemperatuur", "ecosysteem", "beschrijven in stappen"],
       "In vier stappen beschrijven hoe El Niño leidt tot het sterven van veel Galápagospinguïns."),
 },
 "kaarten": [("pt", [21, 22]), ("kz", [23, 24]), ("go", [24])]},
"Droogte, de nieuwe uitdaging": {
 "labels": {"b16": "bron 16: de Nationale Gieter",
            "b17": "bron 17: Waterhouderij Walcheren"},
 "desc": {"b16": "Hoogtekaart van de Veluwe en omgeving (hoogte in meter, -10 tot 350; met Harderwijk, Apeldoorn, Amersfoort, "
                 "Zeist, Ede, Veenendaal, Arnhem, de IJssel en de Neder-Rijn) en een doorsnede: water wordt uit de IJssel "
                 "opgepompt en onder de Veluwe in de ondergrond opgeslagen (300 miljard liter) boven het grondwater.",
          "b17": "Kaart 'Locatie Waterhouderij Walcheren' met een cirkel rond het gebied tussen Oostkapelle, Vrouwenpolder "
                 "en Serooskerke; inzetkaart met de ligging in Nederland; schaal 0-500-1000 m."},
 "q": {
  25: ([L], ["droogte", "klimaatverandering", "verdamping", "neerslagtekort", "watertekort"],
       "Twee gevolgen van een warmer klimaat geven waardoor in Nederland in voorjaar en zomer droogte ontstaat."),
  26: ([L], ["zoetwatervoorraad", "zandgronden", "infiltratie", "Veluwe", "IJsselmeer", "kaart lezen"],
       "Gebiedskenmerken van de Veluwe voor een strategische zoetwatervoorraad geven en een ander voorraadgebied noemen."),
  27: ([L], ["integraal waterbeheer", "verdroging", "zoetwatervoorraad", "infiltratie", "waterbeleid"],
       "Twee redenen geven waarom de 'Nationale Gieter' past binnen het integraal waterbeleid."),
  28: ([L], ["verzilting", "zoetwatertekort", "akkerbouw", "zoetwaterlens", "redeneren"],
       "Beredeneren waarom juist akkerbouwers op Walcheren een initiatief tegen droogte namen."),
 },
 "kaarten": [("mnl", [26])]},
"Purmerend, van groeikern tot compacte woonstad": {
 "labels": {"b18": "bron 18: Purmerend: van groeikern tot compacte woonstad",
            "b19": "bron 19: herstructurering stationsgebied Purmerend",
            "b20": "bron 20: woningkenmerken van een aantal wijken in Purmerend in 2020"},
 "text": {"b20": "bron 20\nWoningkenmerken van een aantal wijken in Purmerend in 2020\n"
                 "Bouwperioden (voor 1950 / 1950 - 1969 / 1970 - 1989 / 1990 - 2009 / 2010 tot nu):\n"
                 "Centrum: 31% / 15% / 31% / 17% / 6%\n"
                 "Overwhere: - / 43% / 52% / 2% / 3%\n"
                 "Wheermolen: - / 51% / 28% / 4% / 17%\n"
                 "Gors: - / - / 89% / 9% / 2%\n"
                 "Woningtypen (eengezinswoningen / meergezinswoningen):\n"
                 "Centrum: 40% / 60%\nOverwhere: 49% / 51%\nWheermolen: 36% / 64%\nGors: 75% / 25%\n"
                 "Eigendom (sociale huur / koop / overige huur):\n"
                 "Centrum: 36% / 44% / 20%\nOverwhere: 34% / 56% / 10%\nWheermolen: 62% / 33% / 5%\nGors: 31% / 61% / 8%\n"
                 "(cirkeldiagrammen en staafjes per wijk; percentages afgelezen uit de figuur)"},
 "desc": {"b18": "Kaart 'Purmerend' met de wijken (Centrum, Overwhere, Wheermolen, Purmer-Noord, Weidevenne, Gors, "
                 "Purmer-Zuid), wijkgrenzen, spoor, wegen (A7, N244, N235), NS-stations (1 Weidevenne, 2 Purmerend Centrum, "
                 "3 Overwhere) en bodemgebruik (historische stad, stationsgebied, woongebied, bedrijventerrein, groene "
                 "gebieden); schaal 0-800-1600 m; inzetkaart met de ligging in Nederland.",
          "b19": "Met een vogelvluchtperspectief 'Ontwikkelingsplan stationsgebied Purmerend' (met Weidevenne, Centrum, "
                 "historische stad, Overwhere, Gors, Wheermolen, de Waterlandlaan en NS Station Purmerend Centrum) en een "
                 "'Ontwikkelingsschets Waterlandlaan' met hoge woongebouwen, groen en fietsers."},
 "q": {
  29: ([L], ["compacte stad", "groeikernenbeleid", "duurzaamheid", "mobiliteit", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom het compacte-stadbeleid duurzamer is dan het groeikernenbeleid."),
  30: ([L], ["groeikern", "vergrijzing", "leeftijdsopbouw", "woningaanbod", "redeneren"],
       "Beredeneren dat de aanpassing van woningaanbod aan de veranderende leeftijdsopbouw volgt uit het groeikernenbeleid."),
  31: ([L], ["zakelijke dienstverlening", "relatieve afstand", "intercitystation", "herstructurering", "vestigingsfactoren"],
       "Aangeven waarom een intercitystation en herstructurering Purmerend aantrekkelijker maken voor zakelijke dienstverlening."),
  32: ([L], ["herstructurering", "stationsgebied", "woningvoorraad", "woon-werkgebied", "diagram lezen"],
       "Uit wijkgegevens afleiden dat Wheermolen al geherstructureerd is en het verschil met het stationsgebied aangeven."),
 },
 "kaarten": [("mnl", [31])]},
}
