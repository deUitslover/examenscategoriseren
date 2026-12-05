# Annotaties (STAP 1B, 3-4) voor VWO-AK-26-II-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/VWO-AK-26-II-O.pdf vwo-aardrijkskunde-2026-ii
#   python3 tools/ak_emit.py output/vwo-aardrijkskunde-2026-ii tools/annotations/vwo-aardrijkskunde-2026-ii.py
SOURCE = "VWO Aardrijkskunde 2026-II"
KPDF = "pdfs/VWO-AK-26-II-K.pdf"

S = "Samenhang en verscheidenheid in de wereld"
A = "De aarde als natuurlijk systeem; samenhangen en diversiteit"
G = "Afbakening en gebiedskenmerken (Zuid-Amerika)"
L = "Nationale en regionale vraagstukken"

KAARTEN = {
    "zoa": dict(page=4, slug="zuidoost-azie", title="Zuidoost-Azië",
                desc="Zuidoost-Azië (Grote Bosatlas 56e editie, kaartblad 138/139), schaal 1: 12.500.000. Natuurkundige "
                     "overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen en grenzen. De kaart toont de "
                     "Zuid-Chinese Zee met de Spratly-eilanden en de omliggende landen (China, Vietnam, de Filipijnen, "
                     "Maleisië, Brunei, Indonesië)."),
    "een": dict(page=13, rotate=90, slug="84a-europa-energie", title="Europa Energie (84A)",
                desc="Europa Energie (Alcarta 2e editie, kaartblad 84A), schaal 1: 16.000.000. Kaart van Europa met "
                     "elektriciteitscentrales: warmtekrachtcentrales op basis van fossiele brandstoffen (steenkool, "
                     "bruinkool, aardgas, aardolie), kernenergie (uranium) en duurzame energie (biomassa, aardwarmte), "
                     "waterkrachtcentrales (stuwdam-/pompcentrale, riviercentrale), zonneparken en windparken, met het "
                     "vermogen per centrale in MW; verder hoogspanningsleidingen (380-400 kV) en het "
                     "elektriciteitsverbruik per hoofd van de bevolking (kWh/dag). De kaart toont de vele "
                     "waterkrachtcentrales in Noorwegen."),
    "pt": dict(page=10, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Grote Bosatlas 56e editie, kaartblad 224), schaal 1: 90.000.000. "
                    "Wereldkaart met de lithosfeerplaten, de soorten plaatgrenzen en de bewegingsrichting van de "
                    "platen. De kaart toont de divergente plaatgrens tussen de Noord-Amerikaanse en de Euraziatische "
                    "plaat dwars door IJsland, en dat deze platen nergens in de buurt subduceren."),
    "nl": dict(page=8, rotate=90, slug="nederland", title="Nederland",
               desc="Nederland (Alcarta 2e editie, kaartblad 14), schaal 1: 1.200.000. Kaart van Nederland met "
                    "provincies, plaatsen, rivieren, kanalen en waterkeringen. De kaart toont de provincies Noord-Brabant "
                    "en Drenthe, de Hollandse duinenkust en het mondingsgebied van de Eems (Dollard) in het noordoosten."),
    "mnl": dict(page=9, slug="midden-nederland", title="Midden-Nederland",
                desc="Midden-Nederland (Grote Bosatlas 56e editie, kaartblad 20/21), schaal 1: 700.000. Kaart met "
                     "bodemgebruik, plaatsen, wegen en waterkeringen. De kaart toont de Hollandse duinenkust tussen "
                     "Den Helder en Hoek van Holland met het duingebied bij IJmuiden, Haarlem en Zandvoort."),
}

EX = {
"Territoriale en internationale wateren": {
 "labels": {"b1": "bron 1: territoriale wateren en internationale wateren",
            "b2": "bron 2: exclusieve economische zone (EEZ) van landen"},
 "desc": {"b1": "Schematische doorsnede vanaf de kustlijn: territoriaal water (tot 12 zeemijl), exclusieve economische "
                "zone (tot 200 zeemijl) en daarna internationaal water.",
          "b2": "Wereldkaart (rond de Noordpool gecentreerd, gedraaid afgedrukt) met de exclusieve economische zones. "
                "Legenda: Frankrijk, Verenigde Staten, Rusland, Australië, Verenigd Koninkrijk, overige landen, "
                "gezamenlijke EEZ, internationale wateren, betwist gebied."},
 "q": {
  1: ([S], ["kolonialisme", "zeemacht", "exclusieve economische zone", "Verenigd Koninkrijk", "Frankrijk"],
      "Aangeven waarom de regels over territoriale wateren in de zeventiende eeuw ontstonden en welke landen daardoor nog een grote EEZ hebben."),
  2: ([S], ["exclusieve economische zone", "territoriale wateren", "geopolitiek", "grondstoffen", "Zuid-Chinese Zee"],
      "Beredeneren waarom veel landen een claim leggen op de Spratly-eilanden."),
  3: ([S], ["diepzeemijnbouw", "technologische ontwikkeling", "internationale wateren", "milieubescherming", "verdrag"],
      "Beredeneren waarom technologische ontwikkelingen een VN-verdrag ter bescherming van internationale wateren nodig maakten."),
  4: ([S], ["internationale wateren", "vervuiling", "zeggenschap", "internationale samenwerking", "free rider"],
      "Beredeneren waarom vervuiling van internationale wateren lastig op te lossen is."),
 },
 "kaarten": [("zoa", [2])]},
"De productie van zonnepanelen": {
 "labels": {"b3": "bron 3: de productie van zonnepanelen",
            "b4": "bron 4: vraag naar zonnepanelen en herkomst van (onderdelen van) zonnepanelen"},
 "desc": {"b3": "Afbeelding 'Stappen in de productie van zonnepanelen': kwarts/polysilicium, siliciumstaven, wafers, "
                "zonnecellen, zonnepanelen.",
          "b4": "Drie gestapelde staafdiagrammen (2010, 2015, 2021) met de vraag naar zonnepanelen en de herkomst van "
                "zonnepanelen, zonnecellen, wafers en polysilicium (in %). Legenda: China, Azië exclusief India en "
                "China, Europa, India, Noord-Amerika, rest van de wereld. In 2010 komt de vraag vooral uit Europa en de "
                "productie al grotendeels uit China; in 2021 komt nog meer van de productie uit China."},
 "q": {
  5: ([S], ["centrum-periferiepatroon", "productieketen", "internationale arbeidsverdeling", "diagram lezen", "zonnepanelen"],
      "Een argument voor en tegen geven dat de productieketen van zonnepanelen in 2010 past in het centrum-periferiepatroon."),
  6: ([S], ["reshoring", "productieketen", "diagram lezen", "China", "globalisering"],
      "Met een diagram aantonen dat er in de productieketen van zonnepanelen geen reshoring plaatsvindt."),
  7: ([S], ["importheffingen", "handelsbarrières", "vestigingsplaats", "exportgeoriënteerd", "multinationals"],
      "Aangeven hoe een exportgeoriënteerd land importheffingen kan ontwijken."),
  8: ([S], ["vestigingsplaatsfactoren", "waterkracht", "energiekosten", "loonkosten", "productieketen"],
      "Redenen geven om de eerste productiestappen in Noorwegen en de laatste stap in Oost-Europa te doen."),
  9: ([S], ["geopolitiek", "recycling", "grondstofafhankelijkheid", "energietransitie", "China"],
      "Beredeneren waarom het ontwikkelen van recyclebare zonnepanelen een geopolitieke strategie is."),
 },
 "kaarten": [("een", [8])]},
"Vulkaanuitbarstingen op het schiereiland Reykjanes": {
 "labels": {"b5": "bron 5: vulkaanuitbarstingen op het schiereiland Reykjanes op IJsland",
            "b6": "bron 6: topografische kaart omgeving van Grindavik"},
 "desc": {"b5": "Foto 'Vulkaantoerisme op IJsland': toeristen kijken van dichtbij naar een uitbarstende vulkaan met "
                "lavafonteinen en een lavastroom.",
          "b6": "Topografische kaart van de omgeving van Grindavik. Legenda: hoogtelijnen, randen waarlangs het gebied "
                "wegzakt, GPS-meetstation, lijn waarlangs in december 2023 een eruptie plaatsvond, lijn waarlangs in "
                "januari 2024 een eruptie plaatsvond. Schaal 0 - 500 - 1.000 m. Inzetkaart van IJsland met de ligging "
                "van Reykjavik, Grindavik en het schiereiland Reykjanes; legenda hoogte in meters (0 - 200, 200 - 500, "
                "500 - 1.000, 1.000 - 2.000, hoger dan 2.000 m, permanente sneeuwbedekking)."},
 "q": {
  10: ([A], ["slab pull", "ridge push", "divergentie", "subductie", "platentektoniek"],
       "De andere kracht achter divergentie noemen en aangeven waarom die op IJsland geen rol speelt."),
  11: ([A], ["basaltische lava", "viscositeit", "effusieve uitbarsting", "vulkaantoerisme", "oorzaak-gevolgrelatie"],
       "Met een kenmerk van de lava uitleggen waarom toeristen veilig dichtbij de uitbarstingen kunnen komen."),
  12: ([A], ["slenk", "schildvulkaan", "topografische kaart lezen", "geomorfologie", "divergentie"],
       "Twee geomorfologische verschijnselen herkennen op een topografische kaart van Reykjanes."),
  13: ([A], ["seismometers", "GPS-meting", "aardbevingen", "bodemstijging", "hazard management"],
       "Aangeven welke veranderingen seismometers en GPS-meetstations meten voorafgaand aan een eruptie."),
 },
 "kaarten": [("pt", [10])]},
"Massabewegingen bij de Illhorn in Zwitserland": {
 "labels": {"b7": "bron 7: aardverschuivingen en modderstromen bij de Illhorn in Zwitserland",
            "b8": "bron 8: stroomgebied van de Rhône"},
 "desc": {"b7": "Foto van een modderstroom in een rivierbedding. Panoramabeeld van de Illhorn (2.717 meter) met de "
                "Illbach, de Illgraben, de Illgrabengeul, Pfynwald (bos), Susten (dorp) en de Rhône; legenda: "
                "puinwaaier.",
          "b8": "Kaart van het stroomgebied van de Rhône van Zwitserland via Genève, Lyon en Avignon naar de "
                "Middellandse Zee, met de Illhorn. Legenda hoogte in meters: 0 - 200, 200 - 500, 500 - 1.000, 1.000 - "
                "2.000, hoger dan 2.000 m; stroomgebied Rhône; landsgrens."},
 "q": {
  14: ([A], ["aardverschuivingen", "sneeuwsmelt", "lente", "massabewegingen", "oorzaak-gevolgrelatie"],
       "Uitleggen waardoor op de hellingen van de Illhorn juist in de lente aardverschuivingen ontstaan."),
  15: ([A], ["massabewegingen", "hellingshoek", "verwering", "vegetatie", "modderstromen"],
       "Twee oorzaken geven waarom er in het dal van de Illgraben vaker massabewegingen zijn dan in dat van de Illbach."),
  16: ([A], ["puinwaaier", "erosie", "sedimentatie", "exogene processen", "hooggebergte"],
       "In twee stappen met exogene processen het ontstaan van een puinwaaier beschrijven."),
  17: ([A], ["piekafvoer", "onweersbuien", "convectieregen", "stroomgebied", "oorzaak-gevolgrelatie"],
       "Uitleggen hoe sterke opwarming van het Rhônedal tot hoge piekafvoeren in de Rhône kan leiden."),
 }},
"De Perito Moreno-gletsjer": {
 "labels": {"b9": "bron 9: de Perito Moreno-gletsjer",
            "b10": "bron 10: de waterhuishouding van Lago Argentino",
            "b11": "bron 11: dwarsdoorsnede van Laguna de Los Témpanos"},
 "desc": {"b9": "Foto van het front van de Perito Moreno-gletsjer met ijsschotsen in het meer.",
          "b10": "Satellietbeeld van Lago Argentino en omgeving met Laguna de Los Témpanos, Perito Moreno-gletsjer, "
                 "Brazo Rico, Peninsula de Magallanes, Rio La Leona en Santa Cruz.",
          "b11": "Driedimensionale dwarsdoorsnede van de bodem van Laguna de Los Témpanos (U-vormig dal). Legenda: "
                 "diepte in meters van 0 tot -180."},
 "q": {
  18: ([G, A], ["gletsjers", "temperatuurstijging", "smelten", "neerslag als regen", "klimaatverandering"],
       "Twee gevolgen van de mondiale temperatuurstijging geven waardoor gletsjers in Patagonië kleiner worden."),
  19: ([G, A], ["El Niño", "zeewatertemperatuur", "neerslag", "Patagonië", "oorzaak-gevolgrelatie"],
       "Uitleggen welke invloed El Niño heeft op het weer in het westen van Patagonië."),
  20: ([G, A], ["glaciale erosie", "trogdal", "morenen", "gletsjermeer", "dwarsdoorsnede lezen"],
       "Aangeven hoe meren als Laguna de Los Témpanos ontstaan zijn en hoe de afzettingen langs de zijkanten heten."),
  21: ([G, A], ["gletsjer", "waterstand", "afdamming", "afwatering", "oorzaak-gevolgrelatie"],
       "Uitleggen welke invloed uitbreiding van de Perito Moreno-gletsjer heeft op de waterstand van Brazo Rico."),
 }},
"Ontwikkelingen in Argentinië": {
 "labels": {"b12": "bron 12: herkomst van de bevolking in Argentinië, Bolivia, Brazilië en Peru",
            "b13": "bron 13: politieke en economische ontwikkelingen in Argentinië",
            "b14": "bron 14: exportsamenstelling Argentinië (2023)"},
 "desc": {"b12": "Vier cirkeldiagrammen (diagram a, b, c, d) met de herkomst van de bevolking. Legenda: uit Europa, uit "
                 "Azië, uit Afrika, gemengde afkomst, inheemse bevolking. Diagram b bestaat vrijwel geheel uit mensen "
                 "uit Europa; in diagram c is de inheemse bevolking de grootste groep.",
          "b14": "Vlakverdelingsdiagram van de exportsamenstelling van Argentinië (2023): groente en fruit 20%, "
                 "levensmiddelen 18%, transportmiddelen 12%, mineralen 10%, dierlijke producten 10%, dierlijke "
                 "bijproducten 9%, chemische producten 8%, kostbare metalen 4%, metalen 3%, machines 2%, plastics "
                 "rubber 1%, overig 3%."},
 "q": {
  22: ([G], ["etnische diversiteit", "bevolkingssamenstelling", "kolonisatie", "cirkeldiagram lezen", "Zuid-Amerika"],
       "Vier cirkeldiagrammen over de herkomst van de bevolking aan Argentinië, Bolivia, Brazilië en Peru koppelen."),
  23: ([G, S], ["HDI", "informele sector", "inkomen", "ontwikkelingsindicatoren", "onderwijs en levensverwachting"],
       "Aangeven waarom een grote informele sector de economische HDI-score drukt en uit welke andere indicatoren de HDI bestaat."),
  24: ([G], ["importsubstitutie", "neoliberaal beleid", "secundaire sector", "werkgelegenheid", "vrijhandel"],
       "Aangeven hoe importsubstitutie en daarna neoliberaal beleid de werkgelegenheid in de industrie in Argentinië beïnvloedden."),
  25: ([G], ["exportvalorisatie", "exportpakket", "grondstofafhankelijkheid", "toegevoegde waarde", "diagram lezen"],
       "Met de exportsamenstelling beredeneren waarom exportvalorisatie in Argentinië maar beperkt bijdraagt aan ontwikkeling."),
 }},
"Samenwerkingsverbanden tussen gemeenten": {
 "labels": {"b15": "bron 15: samenwerkingsverbanden tussen gemeenten"},
 "desc": {"b15": "Kaart van Nederland met lijnen tussen gemeenten die samenwerken. Legenda 'Aantal "
                 "samenwerkingsverbanden tussen gemeenten': van min tot max. De lijnen vormen clusters die vooral "
                 "binnen provincies liggen."},
 "q": {
  26: ([L], ["Randstad", "Noordvleugel", "Zuidvleugel", "stedelijk netwerk", "kaart lezen"],
       "De twee stedelijke deelgebieden van de Randstad noemen en met een kaart aangeven waarom die indeling betwist kan worden."),
  27: ([L], ["samenwerkingsverbanden", "schaalniveau", "provincies", "ruimtelijk patroon", "kaart lezen"],
       "Aangeven op welk schaalniveau gemeenten vooral samenwerken en waarom het patroon in Noord-Brabant anders is dan in Drenthe."),
  28: ([L], ["energietransitie", "samenwerkingsverbanden", "gemeentegrensoverschrijdend", "schaalniveau", "ruimtelijk beleid"],
       "Beredeneren waarom vraagstukken rond de energietransitie vaak door samenwerkingsverbanden worden aangepakt."),
  29: ([L], ["ruimtelijke afwenteling", "energietransitie", "stad en platteland", "windturbines", "draagvlak"],
       "In drie stappen beschrijven hoe bij de energietransitie afwenteling van stedelijke op landelijke gebieden plaatsvindt."),
 },
 "kaarten": [("nl", [27])]},
"Kustbeheer Nationaal Park Zuid-Kennemerland": {
 "labels": {"b16": "bron 16: windsleuven in Nationaal Park Zuid-Kennemerland",
            "b17": "bron 17: de vijf windsleuven kort na de aanleg in 2012 en in 2023"},
 "desc": {"b16": "Kaart van Nationaal Park Zuid-Kennemerland tussen IJmuiden, Haarlem en Zandvoort (schaal 1: 75.000). "
                 "Legenda duinlandschap: strand, dynamisch duinlandschap, open duin, dynamische zeereep, sleuf/slufter, "
                 "bos; overig bodemgebruik: bebouwd gebied, haven/industriegebied, grasland, overig land; verkeer.",
          "b17": "Twee luchtfoto's van dezelfde duinenrij: kort na de aanleg in 2012 vijf smalle windsleuven met kaal "
                 "zand, in 2023 grote kale zandvlakten ver landinwaarts achter de windsleuven. Schaal 0 - 60 - 120 m."},
 "note": {"q30": "⚠️ CONTROLEREN: het kaartenkatern bevat geen kaart met zeestromen; als kaart is Midden-Nederland "
                 "(ligging van de Hollandse duinenkust) gekoppeld."},
 "links": {30: ["b16"]},
 "q": {
  30: ([L], ["duinvorming", "kustparallelle zeestroom", "golfwerking", "zandtransport", "wind"],
       "In drie stappen het ontstaan van de Hollandse duinenkust beschrijven, beginnend bij de zeestroom."),
  31: ([L], ["estuarium", "zachte kust", "mondingsgebied", "Eems", "kusttypen"],
       "De naam geven van een mondingsgebied zoals dat van de Eems."),
  32: ([L], ["slufter", "windsleuf", "dynamisch kustbeheer", "duinen", "zeewater"],
       "Het verschil tussen een slufter en een windsleuf geven."),
  33: ([L], ["windsleuven", "zandverstuiving", "waterveiligheid", "ecologische waarden", "luchtfoto's vergelijken"],
       "Met luchtfoto's aantonen dat de windsleuven de waterveiligheid en de natuurwaarde hebben vergroot."),
  34: ([L], ["zandsuppletie", "zeespiegelstijging", "dynamisch kustbeheer", "kusterosie", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom door klimaatverandering zandsuppleties nodig blijven voor dynamisch kustbeheer."),
 },
 "kaarten": [("mnl", [30]), ("nl", [31])]},
}
