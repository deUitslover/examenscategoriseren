# Annotaties (STAP 1B, 3-4) voor VWO-AK-23-I-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/VWO-AK-23-I-O.pdf vwo-aardrijkskunde-2023-i --tail 31@712
# (--tail 31@712: de tabel met de letters a tot en met e onder vraag 31 hoort bij vraag 31)
#   python3 tools/ak_emit.py output/vwo-aardrijkskunde-2023-i tools/annotations/vwo-aardrijkskunde-2023-i.py
SOURCE = "VWO Aardrijkskunde 2023-I"
KPDF = "pdfs/VWO-AK-23-I-K.pdf"

S = "Samenhang en verscheidenheid in de wereld"
A = "De aarde als natuurlijk systeem; samenhangen en diversiteit"
G = "Afbakening en gebiedskenmerken (Zuid-Amerika)"
L = "Nationale en regionale vraagstukken"

KAARTEN = {
    "we": dict(page=2, slug="wereld", title="Wereld",
               desc="Wereld (Grote Bosatlas 56e editie, kaartblad 218/219), schaal 1: 75.000.000. Staatkundige wereldkaart "
                    "met landen, hoofdsteden, grote steden, zeeën en zeestraten. De kaart toont de ligging van de "
                    "zeestraten en kanalen in de grote scheepvaartroutes, zoals het Panamakanaal, de Bosporus, het "
                    "Suezkanaal, de Straat van Ormoes, de Straat Malakka en de route om Kaap de Goede Hoop."),
    "az": dict(page=4, slug="azie", title="Azië",
               desc="Azië (Grote Bosatlas 55e editie, kaartblad 142/143), schaal 1: 36.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, gebergten, rivieren, meren en plaatsen. De kaart toont "
                    "de Kaspische Zee met de delta van de Volga bij Astrachan, Bakoe, het Oeralgebergte, de Hoogvlakte "
                    "van Iran en het Bajkalmeer."),
    "pt": dict(page=9, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 2e editie, kaartblad 220A), schaal 1: 90.000.000. Wereldkaart met de "
                    "lithosfeerplaten (o.a. Euraziatische, Afrikaanse, Arabische, Zuid-Amerikaanse en Nazcaplaat), "
                    "plaatgrenzen (oceanische rug, subductie, transformbreuk), bewegingsrichting van de platen, "
                    "aardbevingen, vulkanen en tsunami's. De kaart toont o.a. de botsing van de Afrikaanse en de "
                    "Euraziatische plaat, de subductie langs de westkust van Zuid-Amerika en de Midden-Atlantische Rug."),
    "gt": dict(page=10, slug="geologische-tijdschaal", title="Geologische tijdschaal",
               clip=(40, 398, 952, 612),
               desc="Geologische tijdschaal (Grote Bosatlas 56e editie, kaartblad 222E). Tijdbalk van het Precambrium tot "
                    "het Kwartair met de tijdperken in miljoenen jaren geleden, de gebeurtenissen in Nederland en de "
                    "gebergtevormingsfasen (o.a. Caledonische, Hercynische en Alpine plooiing). De tijdschaal laat zien "
                    "in welke periode gesteenten en gebergten zijn ontstaan."),
    "sp": dict(page=6, slug="spanje-en-portugal", title="Spanje en Portugal",
               desc="Spanje en Portugal (Grote Bosatlas 56e editie, kaartblad 106/107), schaal 1: 12.000.000. "
                    "Natuurkundige overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen en verkeersverbindingen. "
                    "De kaart toont het Iberisch Schiereiland met de Portugese westkust bij Peniche en Lissabon."),
    "vc": dict(page=10, slug="verschuiving-van-de-continenten", title="Verschuiving van de continenten",
               clip=(40, 34, 952, 242.5),
               desc="Verschuiving van de continenten (Grote Bosatlas 56e editie, kaartblad 223A). Vijf wereldkaartjes van "
                    "de ligging van de continenten 225 miljoen jaar geleden (Trias), 180 miljoen jaar geleden (Jura), "
                    "135 miljoen jaar geleden (Krijt), 65 miljoen jaar geleden (begin Tertiair) en nu. De kaartjes tonen "
                    "hoe Zuid-Amerika en Afrika uit elkaar dreven en de Atlantische Oceaan van zuid naar noord ontstond."),
    "nnl": dict(page=8, slug="noord-nederland", title="Noord-Nederland",
                desc="Noord-Nederland (Grote Bosatlas 56e editie, kaartblad 18/19), schaal 1: 600.000. Topografische kaart "
                     "met hoogte, bodemgebruik, wegen, spoorwegen, plaatsen, waterwegen en provinciegrenzen. De kaart toont "
                     "Friesland met de Waddeneilanden, het IJsselmeer en het Lauwersmeer op de grens van Friesland en "
                     "Groningen."),
    "nl": dict(page=7, rotate=90, slug="nederland", title="Nederland",
               desc="Nederland (Alcarta 2e editie, kaartblad 14A). Staatkundige kaart van Nederland en omgeving met "
                    "provincies, plaatsen naar inwonertal, spoorwegen, autosnelwegen, hoofdwegen, luchthavens en "
                    "belangrijke waterwegen. De kaart toont de ligging van Nederland tussen de Noordzee en het Europese "
                    "achterland met de verbindingen naar België en Duitsland."),
}

EX = {
"Chokepoints: wereldwijde maritieme knelpunten": {
 "labels": {"b1": "bron 1: chokepoints",
            "b2": "bron 2: satellietbeelden van vier van de belangrijkste chokepoints",
            "b3": "bron 3: de blokkade van de Ever Given in het Suezkanaal"},
 "desc": {"b1": "Wereldkaart met de belangrijkste scheepvaartroutes (doorgetrokken lijn) en secundaire vaarroutes "
                "(stippellijn), de belangrijkste chokepoints (genummerd) en secundaire chokepoints. Legenda: 1 "
                "Panamakanaal, 2 Straat van Gibraltar, 3 Kaap de Goede Hoop, 4 Bosporus, 5 Suezkanaal, 6 Bab al Mandab, "
                "7 Straat van Ormoes, 8 Straat Malakka.",
          "b2": "Vier satellietbeelden (chokepoint a, b, c en d) van vier van de belangrijkste chokepoints, elk met een "
                "noordpijl en een schaalbalk (a en b: 0-10-20 km, c en d: 0-80-160 km).",
          "b3": "Kaart van Egypte en het Suezkanaal tussen de Middellandse Zee en de Rode Zee met Port Said, Al Ismailiya, "
                "Fayed, Suez en Cairo; legenda: ligging Ever Given in Suezkanaal, schepen die wachten door vastgelopen "
                "Ever Given, stad; schaal 0-35-70 km. Daaronder een luchtfoto van de Ever Given die dwars in het "
                "Suezkanaal vastligt."},
 "q": {
  1: ([S], ["chokepoints", "zeestraten", "scheepvaartroutes", "satellietbeeld", "kaart lezen"],
      "Satellietbeelden van chokepoints koppelen aan de juiste zeestraat of het juiste kanaal."),
  2: ([S], ["chokepoints", "scheepvaartroutes", "wereldhandel", "politieke stabiliteit", "transportnetwerk"],
      "Uitleggen waarom Kaap de Goede Hoop wel en het Kanaal niet tot de belangrijkste chokepoints behoort."),
  3: ([S], ["dimensies", "scheepvaartroutes", "transportkosten", "piraterij", "CO₂-uitstoot"],
      "Vanuit twee dimensies een nadeel noemen van een alternatieve vaarroute om Afrika heen."),
  4: ([S], ["reshoring", "productieketen", "multinationale ondernemingen", "kwetsbaarheid handelsroutes", "redeneren"],
      "Beredeneren waarom de blokkade van het Suezkanaal reshoring kan versnellen."),
 },
 "kaarten": [("we", [1, 3])]},
"Migratie naar de Arabische Golfstaten": {
 "labels": {"b4": "bron 4: internationale arbeidsmigratie naar de Arabische Golfstaten",
            "b5": "bron 5: vastgoedsector in de Verenigde Arabische Emiraten",
            "b6": "bron 6: gegevens van drie Arabische Golfstaten en van drie vertreklanden"},
 "desc": {"b5": "Luchtfoto van het kunstmatig aangelegde eiland The Palm in Dubai, met villa's op palmvormige "
                "schiereilanden en hoogbouw op de achtergrond."},
 "text": {"b6": "bron 6\nGegevens van drie Arabische Golfstaten en van drie vertreklanden\n"
                "land | bbp per inwoner in dollar (2020) | leeftijdsopbouw (2020) | immigranten als % van de totale bevolking (2020)\n"
                "Arabische Golfstaten\n"
                "Qatar | 91.500 | 0 - 14 jaar: 14%; 15 - 64 jaar: 85%; 65 jaar en ouder: 1% | 75,4%\n"
                "Saudi-Arabië | 49.440 | 0 - 14 jaar: 25%; 15 - 64 jaar: 71%; 65 jaar en ouder: 4% | 32,2%\n"
                "Verenigde Arabische Emiraten | 70.300 | 0 - 14 jaar: 15%; 15 - 64 jaar: 84%; 65 jaar en ouder: 1% | 88,4%\n"
                "vertreklanden\n"
                "Filipijnen | 10.220 | 0 - 14 jaar: 30%; 15 - 64 jaar: 65%; 65 jaar en ouder: 5% | 0,2%\n"
                "India | 6.930 | 0 - 14 jaar: 26%; 15 - 64 jaar: 68%; 65 jaar en ouder: 6% | 0,3%\n"
                "Nepal | 4.160 | 0 - 14 jaar: 29%; 15 - 64 jaar: 65%; 65 jaar en ouder: 6% | 1,8%"},
 "q": {
  5: ([S], ["migratie", "technologie", "tijdruimtecompressie", "migratienetwerken", "transport en ict"],
      "Twee technologische ontwikkelingen geven die de arbeidsmigratie naar de Arabische Golfstaten hebben vergroot."),
  6: ([S], ["ruimtelijke segregatie", "sociale polarisatie", "arbeidsmigranten", "vastgoed", "redeneren"],
      "Beredeneren waarom na 2001 de ruimtelijke segregatie en sociale polarisatie in Dubai toenamen."),
  7: ([S], ["migratie", "spanningen", "nationale identiteit", "bevolkingssamenstelling", "tabel lezen"],
      "Met een gegeven uit een tabel beredeneren waarom migratie in de Golfstaten tot spanningen leidt."),
  8: ([S], ["wereldstad", "mondiaal knooppunt", "hubfunctie", "argumenteren", "stelling"],
      "Met twee argumenten beoordelen of Dubai een wereldstad is."),
 }},
"De Volga en Kaspische zee": {
 "labels": {"b7": "bron 7: de Volga",
            "b8": "bron 8: vier klimaatgrafieken",
            "b9": "bron 9: temperatuur en neerslag in januari en juli in Azië"},
 "desc": {"b7": "Kaart van het stroomgebied van de Volga (lichtgeel) van de bron tot de monding in de Kaspische Zee, met "
                "Sint-Petersburg, Moskou, Perm, Samara, Saratov, Volgograd, Astrachan en Bakoe, de rivieren Volga, Kama, "
                "Oeral en Don en de Zwarte Zee; schaal 0-300-600 km. Rechts een satellietbeeld van de Kaspische Zee "
                "(schaal 0-100-200 km), waarin het noordelijke deel lichter van kleur is.",
          "b8": "Vier klimaatgrafieken (a tot en met d) met de maandelijkse neerslag in mm (staven, schaal 0-450) en de "
                "temperatuur in °C (lijn, schaal -50 tot 40) van januari tot en met december; de grafieken verschillen in "
                "wintertemperatuur, zomertemperatuur en hoeveelheid neerslag.",
          "b9": "Twee kaarten van Azië met de gemiddelde neerslag in mm (minder dan 25, 25-50, 50-100, 100-200, 200-300, "
                "300-400, 400 of meer) en isothermen, in januari en in juli; met o.a. Moskou, Tasjkent, Teheran, Mekka, "
                "Karachi, Mumbai, Kolkata, Beijing, Tokyo, Bangkok, Singapore en Jakarta."},
 "q": {
  9: ([A], ["klimaatgrafiek", "landklimaat", "breedteligging", "temperatuur", "neerslag", "kaart lezen"],
      "Klimaatgrafieken koppelen aan vier plaatsen langs de Volga van noord naar zuid."),
  10: ([A], ["platentektoniek", "plooiingsgebergte", "divergente plaatgrens", "endogene krachten", "juist/onjuist"],
       "Uitspraken over de ouderdom van gebergten en het ontstaan en verdwijnen van de Kaspische Zee beoordelen."),
  11: ([A], ["stroomgebied", "rivier", "binnenzee", "hydrologische kringloop"],
       "Het begrip stroomgebied herkennen op een kaart van de Volga."),
  12: ([A], ["zoutgehalte", "verdamping", "rivierafvoer", "zoetwatertoevoer", "klimaat"],
       "Twee oorzaken geven waardoor het zuiden van de Kaspische Zee zouter is dan het noorden."),
  13: ([A], ["delta", "sedimentatie", "riviermonding", "oorzaak-gevolgrelatie", "exogene processen"],
       "Uitleggen dat Astrachan door deltavorming van de Volga niet meer aan de kust ligt."),
 },
 "kaarten": [("pt", [10]), ("gt", [10]), ("az", [10, 12, 13])]},
"Portugal, surfers paradise!": {
 "labels": {"b10": "bron 10: Portugal, een paradijs voor golfsurfers",
            "b11": "bron 11: de bekendste surfplaatsen van Portugal",
            "b12": "bron 12: het dorpje Baleal, vlakbij de surfplaats Peniche"},
 "desc": {"b10": "Foto van een golfsurfer op een reuzengolf bij Nazaré, met op de voorgrond een vuurtoren en toeschouwers.",
          "b11": "Kaart van de Portugese kust en de zeebodem ervoor met de diepte/hoogte in meters (van -5.000 tot 300 m) "
                 "en dieptelijnen, met de surfplaatsen Nazaré, Peniche en Cascais en Lissabon; voor Nazaré ligt de "
                 "Nazaré Canyon, een diepe onderzeese kloof die tot dicht bij de kust loopt. Schaal 0-20-40 km.",
          "b12": "Luchtfoto van het dorpje Baleal op een rotsachtig voormalig eiland met scheefstaande gesteentelagen, "
                 "aan de landzijde verbonden met het vasteland door een strand (de tombolo)."},
 "q": {
  14: ([A], ["luchtdrukverdeling", "subtropisch maximum", "westenwinden", "Middellandse Zeegebied", "oorzaak-gevolgrelatie"],
       "Uitleggen dat door het verschuiven van luchtdrukgebieden de golven bij Portugal in de winter het hoogst zijn."),
  15: ([A], ["onderzeese kloof", "golven", "zeebodem", "kaart lezen", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom de golven bij Nazaré hoger zijn dan bij andere surfplaatsen."),
  16: ([A], ["tombolo", "sedimentatie", "stroomsnelheid", "kustvormen", "exogene processen"],
       "In twee stappen het ontstaan van een tombolo beschrijven."),
  17: ([A], ["kalksteen", "sedimentgesteente", "Alpine plooiing", "convergente plaatgrens", "gesteentekringloop"],
       "Het ontstaan van kalksteen en de platen en plooiingsfase van het scheefstellen van de lagen noemen."),
 },
 "kaarten": [("sp", [17]), ("pt", [17]), ("gt", [17])]},
"Aardolie in Zuid-Amerika": {
 "labels": {"b13": "bron 13: Zuid-Amerika: het favoriete continent van de grote aardoliemaatschappijen",
            "b14": "bron 14: schematische dwarsdoorsnede van aardolievorming tussen Zuid-Amerika en Afrika",
            "b15": "bron 15: divergentie van Zuid-Amerika en Afrika in het Krijt",
            "b16": "bron 16: productie en consumptie van aardolie in Midden- en Zuid-Amerika, 1965 − 2019",
            "b17": "bron 17: bruto binnenlands product in Midden- en Zuid-Amerika"},
 "text": {"b13": "bron 13\nZuid-Amerika: het favoriete continent van de grote aardoliemaatschappijen\n"
                 "Zuid-Amerika wordt steeds belangrijker voor de aardolie- en aardgaswinning. Proefboringen in onder andere "
                 "Guyana, Suriname en Brazilië hebben grote hoeveelheden winbare fossiele brandstoffen aangetoond. Met name "
                 "‘presalt’ aardolie wordt hoog aangeschreven vanwege het relatief lage sulfietgehalte en een relatief lage "
                 "CO₂-emissie. Met presalt worden de aardoliedragende lagen bedoeld die in de aardkorst onder een "
                 "zoutsteenlaag uit het Krijt zitten ingesloten. Zuid-Amerika kan − zelfs als de aardolie-industrie van "
                 "Venezuela niet herstelt − rond 2030 meer dan negen miljoen vaten per dag produceren, met Brazilië als "
                 "grootste producent.\n"
                 "Kaart van Zuid-Amerika met de gebieden met aardolie en aardgas; legenda: aardolie, aardgas; schaal "
                 "0-1000-2000 km."},
 "desc": {"b14": "Schematische dwarsdoorsnede tussen de Zuid-Amerikaanse plaat (Brazilië) en de Afrikaanse plaat (Angola) "
                 "met de plaatbeweging uit elkaar; van boven naar beneden: zee, mariene sedimenten, ondoordringbare "
                 "zoutlaag, aardolievelden, poreus kalksteen, organische afzettingen, aardolie en stollingsgesteente.",
          "b15": "Vier kaartjes van de divergentie van Zuid-Amerika en Afrika 125, 120, 115 en 110 miljoen jaar geleden; "
                 "legenda: continentale sedimenten (zandsteen), mariene sedimenten (kalksteen), evaporieten (zoals zout), "
                 "oceanische korst. De opening begint in het zuiden en breidt zich naar het noorden uit.",
          "b16": "Twee gestapelde vlakgrafieken, 1965-2019, aantal olievaten per dag (x 100.000). Productie: Venezuela, "
                 "Brazilië, Colombia, Argentinië, Ecuador, Peru en overige; de productie van Venezuela daalt na 2015 sterk "
                 "en die van Brazilië stijgt. Consumptie: Brazilië, Venezuela, Chili, Caribisch gebied, Centraal Amerika, "
                 "Argentinië, Peru, Colombia, Ecuador en overig Zuid-Amerika.",
          "b17": "Kaart van Midden- en Zuid-Amerika met per land het bruto binnenlands product relatief (BBP, in euro's per "
                 "inwoner, 2019; klassen 1 140 - 5 000 - 7 130 - 10 000 - 75 870; Zuid-Amerika gemiddeld: 7 130) en het "
                 "bruto binnenlands product absoluut (BBP, in miljarden euro's, 2019, alleen landen > 100 mld. euro; "
                 "1 blokje = 100 mld. euro); grenzen: landsgrens. Schaal 1: 100 000 000."},
 "q": {
  18: ([G], ["aardolie", "dimensies", "politieke stabiliteit", "CO₂-uitstoot", "grondstoffen"],
       "Vanuit twee dimensies een reden geven waarom aardoliemaatschappijen in Zuid-Amerika investeren."),
  19: ([A, G], ["divergentie", "aardolievorming", "oceanische korst", "Midden-Atlantische Rug", "dwarsdoorsnede"],
       "Aanwijzingen geven dat een dwarsdoorsnede niet de huidige situatie toont en het leeftijdsverschil van aardolie verklaren."),
  20: ([G, A], ["voorlandbekken", "aardolievorming", "sedimentatie", "Andes", "subductie"],
       "Het dalingsgebied ten oosten van de Andes benoemen en het ontstaan van aardolie daarin beschrijven."),
  21: ([G], ["aardolie", "productie en consumptie", "importafhankelijkheid", "grafiek lezen", "juist/onjuist"],
       "Uitspraken over de productie en consumptie van aardolie in Zuid-Amerika beoordelen."),
  22: ([G], ["grondstofafhankelijkheid", "welvaart", "bbp per inwoner", "aardolie", "kaart lezen"],
       "Aantonen dat aardolie of aardgas niet altijd tot een hoog welvaartsniveau leidt."),
  23: ([G], ["sociaaleconomische ongelijkheid", "schaalniveau", "milieuvervuiling", "broeikasgassen", "aardolie"],
       "Negatieve gevolgen van aardolie-investeringen op verschillende schaalniveaus geven."),
  24: ([G], ["neoliberaal beleid", "bevolkingsparticipatie", "buitenlandse investeringen", "democratisering"],
       "Uitleggen waarom investeren in neoliberale staten makkelijk is en door participatie lastiger wordt."),
 },
 "kaarten": [("vc", [19]), ("pt", [19, 20])]},
"Waterbeheer in Fryslân": {
 "labels": {"b18": "bron 18: de provincie Friesland en het beheergebied van Wetterskip Fryslân (Waterschap Friesland)",
            "b19a": "bron 19a: herinrichting van de Hemrikkerscharren",
            "b19b": "bron 19b: herinrichting van de Hemrikkerscharren ten zuiden van Drachten",
            "b20": "bron 20: oefening met zandzakken in Âldeboarn"},
 "desc": {"b18": "Kaart van Friesland met de Waddeneilanden (Vlieland, Terschelling, Ameland, Schiermonnikoog), het "
                 "IJsselmeer en de Waddenzee; legenda: steden (o.a. Leeuwarden, Harlingen, Sneek, Drachten, Heerenveen), "
                 "meren en plassen, kanaal, beheergebied Wetterskip Fryslân, grens provincie Friesland. Schaal 0-10-20 km.",
          "b19a": "Kaart van de omgeving van Drachten en Heerenveen met de Boarn, Grou, Âldeboarn, Akkrum, Joure, "
                  "Nationaal Park de Alde Feanen en de ligging van de Hemrikkerscharren ten zuiden van Drachten; "
                  "schaal 0-2,5-5 km.",
          "b19b": "Inrichtingskaart van de Hemrikkerscharren met o.a. uiteindelijke nevengeul, grens in te richten terrein, "
                  "bestaande Ecologische Hoofdstructuur, nog in te richten natuur, graszoden verwijderen, spontane "
                  "ontwikkeling mantel-zoomvegetaties, dempen watergang, verdiepen watergang en aanleg flauwe taluds, "
                  "aanleg wandelpad, fietspad, hermeandering Aldijp - De Boarn, aanleg fietsbrug en uitzichtpunt. "
                  "Schaal 0-150-300 m.",
          "b20": "Twee foto's van bewoners die zandzakken neerleggen langs de kade van de Boarn in Âldeboarn."},
 "q": {
  25: ([L], ["waterschap", "stroomgebied", "provinciegrens", "waterbeheer", "kaart vergelijken"],
       "Uitleggen waarom de grenzen van de provincie Friesland en het waterschap niet overal samenvallen."),
  26: ([L], ["neerslagregiem", "piekafvoer", "wateroverlast", "klimaatverandering", "oorzaak-gevolgrelatie"],
       "Uitleggen dat een veranderend neerslagregiem vaker tot wateroverlast leidt."),
  27: ([L], ["integraal waterbeheer", "hermeandering", "water vasthouden", "beekherstel", "actoren"],
       "Twee voorbeelden geven van integraal waterbeheer bij de herinrichting van een beekdal."),
  28: ([L], ["integraal waterbeheer", "risicobewustzijn", "vertragingstijd", "piekafvoer", "beheersmaatregel"],
       "Uitleggen waarom een zandzakkenoefening past bij integraal waterbeheer en waarom de kans op gebruik afneemt."),
 },
 "kaarten": [("nnl", [25])]},
"Verdozing van het Nederlandse landschap": {
 "labels": {"b21": "bron 21: de verdozing van Nederland",
            "b22": "bron 22: distributiecentra in Nederland",
            "b23": "bron 23: top 10 logistieke hotspots van Nederland in 2019"},
 "desc": {"b21": "Luchtfoto van een gebied met grote rechthoekige distributiecentra, parkeerterreinen voor vrachtwagens en "
                 "wegen in een agrarisch landschap.",
          "b22": "Drie kaarten van Nederland met de distributiecentra in 1960 (aantal: 442), in 2000 (aantal: 5.855) en in "
                 "2020 (aantal: 8.933), weergegeven met cirkels naar grootte; de distributiecentra concentreren zich "
                 "steeds meer in de Randstad, Brabant, Limburg en langs de grote vervoersassen."},
 "q": {
  29: ([S, L], ["distributiecentra", "mainports", "locatiefactoren", "infrastructuur", "logistiek"],
       "Uitleggen waarom Nederland gunstig is voor Europese distributiecentra en welke lokale locatiefactor belangrijk is."),
  30: ([L], ["voorzieningenniveau", "onlinewinkelen", "distributiecentra", "leefbaarheid", "redeneren"],
       "Beredeneren waarom door meer distributiecentra het voorzieningenniveau in dorpen en steden afneemt."),
  31: ([L], ["duurzaamheid", "leefbaarheid", "werkgelegenheid", "distributiecentra", "ruimtelijke ordening", "tabel invullen"],
       "Argumenten en aanpassingen noemen over de bijdrage van distributiecentra aan duurzaamheid, leefbaarheid en werken."),
 },
 "kaarten": [("nl", [29])]},
}
