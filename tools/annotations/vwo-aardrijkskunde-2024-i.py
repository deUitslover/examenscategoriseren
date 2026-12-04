# Annotaties (STAP 1B, 3-4) voor VWO-AK-24-I-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/VWO-AK-24-I-O.pdf vwo-aardrijkskunde-2024-i \
#       --renum 27:2:19 --renum 28:3:20 --renum 29:4:21 --ctx 25@>540
# (--renum: in de opgave "Aandachtswijken" (bronnen 18 t/m 21) heten de bronpagina's in de PDF
#  "bron 2", "bron 3" en "bron 4"; de vragen 31 en 32 noemen ze bron 19, 20 en 21.
#  --ctx 25@>540: de El Niño-inleiding van vraag 25 geldt ook voor vraag 26; de regel
#  "Gebruik de bronnen 13 en 15 en het kaartenkatern." blijft in het vraagblok van vraag 25)
#   python3 tools/ak_emit.py output/vwo-aardrijkskunde-2024-i tools/annotations/vwo-aardrijkskunde-2024-i.py
import json
import os

SOURCE = "VWO Aardrijkskunde 2024-I"
KPDF = "pdfs/VWO-AK-24-I-K.pdf"

S = "Samenhang en verscheidenheid in de wereld"
A = "De aarde als natuurlijk systeem; samenhangen en diversiteit"
G = "Afbakening en gebiedskenmerken (Zuid-Amerika)"
L = "Nationale en regionale vraagstukken"

# platte tekst van de hernummerde bronnen: kop "bron 2/3/4" -> "bron 19/20/21"
_draft = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..",
                                     "output", "vwo-aardrijkskunde-2024-i", "draft.json"), encoding="utf-8"))
_RENUM = {}
for _b in _draft["blocks"]:
    for _c in _b["context_blocks"]:
        if _c["kind"] == "bron" and str(_c["n"]) in ("19", "20", "21"):
            _RENUM["b" + str(_c["n"])] = "bron " + str(_c["n"]) + "\n" + _c["text"].split("\n", 1)[1]

KAARTEN = {
    "we": dict(page=2, slug="wereld", title="Wereld",
               desc="Wereld (Grote Bosatlas 56e editie, kaartblad 218/219), schaal 1: 75.000.000. Staatkundige wereldkaart "
                    "met landen, hoofdsteden en grote steden. De kaart toont de ligging van de landen in het Caribisch "
                    "gebied en in het noorden van Zuid-Amerika, zoals Haïti en Venezuela."),
    "eu": dict(page=3, slug="europa", title="Europa",
               desc="Europa (Grote Bosatlas 56e editie, kaartblad 62/63), schaal 1: 17.500.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen en grenzen. De kaart toont het "
                    "hoogteverschil tussen het Centraal Massief in Frankrijk en de veel hogere Alpen."),
    "mo": dict(page=4, slug="midden-oosten-en-zuid-azie", title="Midden-Oosten en Zuid-Azië",
               desc="Midden-Oosten en Zuid-Azië (Grote Bosatlas 56e editie, kaartblad 130/131), schaal 1: 12.500.000. "
                    "Natuurkundige overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen en grenzen. De kaart "
                    "toont de Indus, die vanuit de Himalaya en de Karakoram door Pakistan naar de Arabische Zee stroomt: "
                    "een hooggebergte in de bovenloop en een laagvlakte in de benedenloop."),
    "za": dict(page=5, rotate=90, slug="zuid-amerika", title="Zuid-Amerika",
               desc="Zuid-Amerika (Grote Bosatlas 56e editie, kaartblad 202). Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, meren, plaatsen en grenzen. De kaart toont "
                    "de Andes met de Altiplano, het Titicacameer en het Poopómeer in Bolivia, het Hoogland van Guyana en "
                    "de vlakke Pampa met de Paraná en de Río de la Plata."),
    "md": dict(page=7, slug="midden-nederland", title="Midden-Nederland",
               desc="Midden-Nederland (Grote Bosatlas 56e editie, kaartblad 20/21), schaal 1: 700.000. Topografische kaart "
                    "met bodemgebruik, bebouwing, wegen, spoorwegen, plaatsen en waterwegen. De kaart toont de bebouwing "
                    "van Rotterdam en omgeving in Schieland en het landelijke gebied van de Krimpenerwaard tussen de "
                    "Hollandse IJssel en de Lek."),
    "mg": dict(page=8, slug="aarde-minerale-grondstoffen", title="Aarde Minerale grondstoffen",
               desc="Aarde Minerale grondstoffen (Grote Bosatlas 56e editie, kaartblad 240), schaal 1: 90.000.000. "
                    "Wereldkaart met de winning van minerale grondstoffen (o.a. ijzererts, bauxiet, koper, zeldzame "
                    "aardmetalen) en de belangrijkste handelsstromen van grondstoffen. De kaart toont dat de Europese "
                    "Unie voor veel grondstoffen afhankelijk is van import uit andere werelddelen, zoals China."),
    "kz": dict(page=9, slug="klimaatgebieden-en-zeestromen", title="Klimaatgebieden en zeestromen",
               desc="Klimaatgebieden en zeestromen (Alcarta 2e editie, kaartblad 224/225), schaal 1: 90.000.000. "
                    "Wereldkaart met de klimaatgebieden volgens Köppen en de warme en koude zeestromen. De kaart toont "
                    "het droge klimaat van de Altiplano en de koude Humboldtstroom voor de westkust van Zuid-Amerika."),
    "kl": dict(page=10, slug="aarde-klimaat", title="Aarde Klimaat",
               desc="Aarde Klimaat (Grote Bosatlas 56e editie, kaartblad 228B en D), schaal 1: 200.000.000. Twee "
                    "wereldkaarten van luchtdruk en winden in januari en in juli, met hoge- en lagedrukgebieden, de "
                    "ligging van de ITCZ en de overheersende windrichting. De kaart toont dat Pakistan in juli onder "
                    "invloed staat van een lagedrukgebied en de natte zomermoesson."),
    "la": dict(page=11, slug="aarde-landschap", title="Aarde Landschap",
               desc="Aarde Landschap (Alcarta 2e editie, kaartblad 232B), schaal 1: 90.000.000. Wereldkaart van de "
                    "landschapszones (o.a. toendra, taiga, gematigd loofbos, steppe, woestijn, tropisch regenwoud, "
                    "savanne, hooggebergte). De kaart toont het landschap langs de Indus, de Mekong, de Mississippi en "
                    "de Ob."),
    "nr": dict(page=12, rotate=90, slug="nederland-relief", title="Nederland Reliëf",
               desc="Nederland Reliëf (Grote Bosatlas 56e editie, kaartblad 14), schaal 1: 1.200.000. Hoogtekaart van "
                    "Nederland met de hoogte ten opzichte van NAP. De kaart toont dat Schieland (ten noorden van de "
                    "Hollandse IJssel) dieper onder NAP ligt dan de Krimpenerwaard."),
}

EX = {
"Plastic afval als grondstof": {
 "labels": {"b1": "bron 1: China stopt met de import van plastic afval uit Europa"},
 "desc": {"b1": "Foto: recycling van plastic afval door een Turks afvalverwerkingsbedrijf; vrouwen sorteren afval aan "
                "een lopende band."},
 "q": {
  1: ([S], ["productieketen", "recycling", "centrum-periferie", "grondstoffen", "internationale arbeidsverdeling"],
      "Aangeven waarin de productieketen van gerecycled plastic afwijkt van een traditionele centrum-periferieverhouding."),
  2: ([S], ["plastic afval", "wereldhandel", "importverbod", "grondstoffen", "milieuvervuiling"],
      "Redenen geven waarom China plastic afval importeerde en waarom China die import verbood."),
  3: ([S], ["geopolitiek", "recycling", "grondstoffenafhankelijkheid", "Europese Unie", "kaart lezen"],
      "Beredeneren waarom recycling de geopolitieke positie van de Europese Unie minder kwetsbaar maakt."),
  4: ([S], ["ruimtelijke afwenteling", "politieke globalisering", "internationale afspraken", "begripsomschrijving"],
      "Ruimtelijke afwenteling omschrijven en uitleggen hoe politieke globalisering die kan tegengaan."),
 },
 "kaarten": [("mg", [3])]},
"De Pan-American Highway: mind the gap": {
 "labels": {"b2": "bron 2: de Pan-American Highway",
            "b3": "bron 3: de Darién Gap",
            "b4": "bron 4: aantal geregistreerde migranten bij de Darién Gap naar land van herkomst",
            "b5": "bron 5: bruto binnenlands product per inwoner",
            "b6": "bron 6: Fragile States Index"},
 "desc": {"b2": "Kaart van Noord-, Midden- en Zuid-Amerika met het tracé van de Pan-American Highway van Prudhoe Bay "
                "(Alaska) via Edmonton, San Antonio, Panama City en Valparaíso naar Buenos Aires en Ushuaia; schaal "
                "0-750-1.500 km.",
          "b3": "Foto van migranten die te voet door het dichtbegroeide gebied van de Darién Gap trekken. Kaart van het "
                "grensgebied van Panama en Colombia (Panama-Stad, Yaviza, Capurganá, Acandí, Necoclí, Turbo, Golf van "
                "Darién, Golf van Panama). Legenda: Darién Gap, Pan-American Highway, migrantenroute over land, "
                "migrantenroute over zee; schaal 0-70-140 km.",
          "b4": "Gestapeld staafdiagram van het aantal geregistreerde migranten (x 1.000, 0-250) bij de Darién Gap van "
                "2010 tot en met 2022, naar land van herkomst. Legenda: x, y, Colombia, Cuba, Ecuador, Afrikaanse "
                "landen, Aziatische landen, overige landen. In 2021 (ruim 130.000, vooral x) en 2022 (bijna 250.000, "
                "vooral y) veel meer migranten dan in de jaren daarvoor.",
          "b5": "Wereldkaart (Bosatlas, schaal 1: 180.000.000) van het bruto binnenlands product per inwoner (BBP in "
                "dollars, 2018), ingedeeld in klassen van minder dan 1.000 tot meer dan 30.000 dollar.",
          "b6": "Wereldkaart (Bosatlas, schaal 1: 180.000.000) van de Fragile States Index: de mate waarin een staat "
                "kwetsbaar is, met de klassen alarmerend, waarschuwing, stabiel, duurzaam en geen gegevens."},
 "q": {
  5: ([S], ["geopolitiek", "regionale grootmacht", "economische dimensie", "politieke dimensie", "infrastructuur"],
      "Redenen geven waarom de Verenigde Staten de verbinding met Midden- en Zuid-Amerika wilden verbeteren."),
  6: ([S, G], ["economische integratie", "schaalniveau", "transportnetwerk", "Zuid-Amerika", "redeneren"],
      "Beredeneren dat de Pan-American Highway nationaal meer bijdraagt aan economische integratie dan intercontinentaal."),
  7: ([S], ["migratie", "migratiebeleid", "vestigingslanden", "politieke dimensie", "grafiek lezen"],
      "Aangeven welke invloed politieke veranderingen in vestigingslanden kunnen hebben op migratiestromen."),
  8: ([S], ["migratie", "land van herkomst", "BBP per inwoner", "Fragile States Index", "kaart lezen"],
      "Met BBP per inwoner en de Fragile States Index de herkomstlanden van migranten bepalen."),
  9: ([S], ["migratie", "pullfactoren", "Mexico", "economische dimensie", "BBP per inwoner"],
      "Redenen geven waarom Mexico voor veel migranten een gunstige eindbestemming kan zijn."),
 },
 "kaarten": [("we", [8])]},
"Overstromingen in Pakistan": {
 "labels": {"b7": "bron 7: foto's van de rivieren Indus (Pakistan), Mekong (Zuidoost-Azië), Mississippi (Verenigde "
                  "Staten) en Ob (Rusland)",
            "b8": "bron 8: Pakistan legt rekening overstromingen bij het Westen"},
 "desc": {"b7": "Vier foto's van rivieren: foto a een brede rivier door uitgestrekt naaldbos; foto b een brede rivier "
                "met loofbos in herfstkleuren; foto c een rivierdal met akkers in een kaal, droog hooggebergte; foto d "
                "een bruine rivier met tropische vegetatie en heuvels met bos.",
          "b8": "Kaart van Pakistan met de rivieren en het overstroomde gebied in augustus 2022 (vooral langs de Indus in "
                "het zuiden en midden van het land), buurlanden Afghanistan en India en de Arabische Zee; schaal "
                "0-150-300 km."},
 "q": {
  10: ([A], ["landschapszones", "vegetatie", "rivieren", "foto's interpreteren", "kaart lezen"],
       "Foto's van vier rivieren koppelen aan de Indus, Mekong, Mississippi en Ob op basis van het landschap."),
  11: ([A], ["moesson", "ITCZ", "lagedrukgebied", "smeltwater", "piekafvoer"],
       "De oorzaak van veel neerslag in Pakistan in juli-september en een andere natuurlijke oorzaak van hoogwater geven."),
  12: ([A], ["bovenloop", "benedenloop", "reliëf", "vegetatie", "overstromingen"],
       "Landschapskenmerken van de boven- en benedenloop van de Indus geven die overstromingen bevorderen."),
  13: ([S, A], ["klimaatverandering", "afwenteling", "overstromingsrisico", "maatregelen", "centrumlanden"],
       "Een argument geven voor de schuld van het Westen en een maatregel tegen overstromingen in Pakistan."),
 },
 "kaarten": [("la", [10]), ("kl", [11]), ("mo", [11, 12])]},
"Het Centraal Massief in Frankrijk": {
 "labels": {"b9": "bron 9: blokdiagram van de huidige situatie in het Centraal Massief",
            "b10": "bron 10: Europa Geologische bouw en gebergtevorming"},
 "desc": {"b9": "Blokdiagram van het Centraal Massief met Puy de Dôme en Clermont-Ferrand, met de letters a (vulkanen), "
                "b (een verhoogd gebied tussen breuken), c en d. Legenda: graniet, c, d; schaal 0-1,6-3,2 km. Foto van "
                "twee uitgedoofde vulkanen: Puy du Pariou (met kratervorm, op de voorgrond) en Puy de Dôme (op de "
                "achtergrond).",
          "b10": "Kaart van Europa met de geologische bouw en gebergtevorming. Legenda: Alpine (jong) plooiingsgebied "
                 "(tertiair), Hercynisch plooiingsgebied (carboon), Caledonisch plooiingsgebied (siluur), oud schild "
                 "(precambrisch), schild bedekt door jongere ongeplooide sedimenten, overig gebied bedekt met niet- of "
                 "weinig geplooide sedimenten, plooirichting, gebied met glaciale vormen, belangrijke morenewal, "
                 "belangrijke cuesta."},
 "q": {
  14: ([A], ["plooiingsgebergte", "Hercynisch", "Alpine gebergtevorming", "erosie", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom het Centraal Massief lager is en minder reliëf heeft dan de Alpen."),
  15: ([A], ["horst en slenk", "stratovulkaan", "gesteenten", "blokdiagram lezen", "geomorfologie"],
       "Gesteenten en geomorfologische verschijnselen in een blokdiagram van het Centraal Massief benoemen."),
  16: ([A], ["vulkanisme", "riftvorming", "Alpine gebergtevorming", "breuken", "magma"],
       "In drie stappen het ontstaan van de vulkanen in het Centraal Massief beschrijven."),
  17: ([A], ["vulkanisme", "ijstijd", "glaciale erosie", "relatieve ouderdom", "foto interpreteren"],
       "Met een aanwijzing uit de bron aantonen wanneer de laatste vulkaanuitbarstingen plaatsvonden ten opzichte van de ijstijd."),
 },
 "kaarten": [("eu", [14])]},
"De Pamparegio": {
 "labels": {"b11": "bron 11: de Pamparegio in Zuid-Amerika",
            "b12": "bron 12: aantal nieuwe gated communities per jaar in de metropoolregio Buenos Aires"},
 "desc": {"b11": "Hoogtekaart van het zuidoosten van Zuid-Amerika (Argentinië, Uruguay, Brazilië) met de Pamparegio "
                 "(stippellijn) rond Buenos Aires en Montevideo. Legenda: hoogte in meters (0-200, 200-500, 500-1.000, "
                 "1.000-2.000, 2.000-5.000, hoger dan 5.000), Pamparegio, landsgrens; schaal 0-375-750 km.",
          "b12": "Staafdiagram van het aantal nieuwe gated communities per jaar in de metropoolregio Buenos Aires van "
                 "1960 tot en met 2000 (0-50): tot 1990 hooguit ongeveer 10 per jaar, vanaf 1994 een sterke stijging "
                 "naar 33 tot 47 per jaar."},
 "links": {20: ["b11"]},
 "q": {
  18: ([G], ["landbouw", "dimensie natuur", "reliëf", "bodemvruchtbaarheid", "rivierstelsel"],
       "Natuurlijke kenmerken van de Pamparegio geven die grootschalige landbouw mogelijk maken."),
  19: ([G], ["importsubstitutie", "industrialisatie", "export", "politieke dimensie", "protectionisme"],
       "Vanuit de politieke dimensie aangeven waarom de export van industrieproducten uit de Pamparegio nauwelijks groeide."),
  20: ([G, S], ["agro-export", "soja", "bevolkingsgroei", "voedselvraag", "redeneren"],
       "Beredeneren naar welk werelddeel de export van voedselgewassen uit de Pamparegio zal toenemen."),
  21: ([G], ["neoliberaal beleid", "gated communities", "sociale polarisatie", "schaalniveau", "grafiek lezen"],
       "In drie stappen beschrijven hoe neoliberaal beleid leidde tot meer gated communities in Buenos Aires."),
 },
 "kaarten": [("za", [18])]},
"Het Poopómeer in Bolivia": {
 "labels": {"c1": "El Niño en het Poopómeer",
            "b13": "bron 13: het Titicacameer en het Poopómeer",
            "b14": "bron 14: quinoaplantage in Bolivia",
            "b15": "bron 15: temperatuur van de Grote Oceaan bij de evenaar tussen 140° oosterlengte en 100° "
                   "westerlengte van 1986 tot en met 2022"},
 "desc": {"b13": "Satellietbeeld van een deel van Zuid-Amerika met het Titicacameer, La Paz, de rivier Desaguadero, het "
                 "Poopómeer en de Salar de Uyuni; schaal 0-60-120 km. Inzetkaart: ligging satellietbeeld in "
                 "Zuid-Amerika.",
          "b14": "Foto van een quinoaplantage met rode quinoaplanten, op de achtergrond een witte zoutvlakte en bergen.",
          "b15": "Diagram van de zeewatertemperatuur (°C) van de Grote Oceaan bij de evenaar, van 140° oosterlengte "
                 "via 180° naar 100° westerlengte (horizontaal) en van 1986 tot en met 2022 (verticaal). Legenda: "
                 "temperatuur in °C van 20 tot 30. In het westen is het water steeds warm (rood), in het oosten "
                 "meestal koeler (geel-blauw), behalve in enkele jaren waarin het warme water ver naar het oosten "
                 "reikt."},
 "links": {26: ["c1", "b13", "b15"]},
 "q": {
  22: ([G, A], ["Altiplano", "gebergtevorming", "voorlandbekken", "chemische verwering", "relatieve ouderdom"],
       "Beoordelen of uitspraken over de ouderdom, het ontstaan en de verwering van de Altiplano juist zijn."),
  23: ([G], ["Altiplano", "meren", "smeltwater", "waterbalans", "dimensie natuur"],
       "Natuurlijke oorzaken geven waardoor het Poopómeer eerder opdroogde dan het Titicacameer."),
  24: ([G], ["irrigatie", "quinoa", "export", "watertekort", "grondstofafhankelijkheid"],
       "Menselijk handelen dat het opdrogen van het Poopómeer veroorzaakte en een reden voor het uitblijven van overheidsingrijpen geven."),
  25: ([G], ["El Niño", "zeewatertemperatuur", "zeestromen", "diagram lezen"],
       "In een diagram van de zeewatertemperatuur een ander El Niño-jaar aflezen."),
  26: ([G, A], ["El Niño", "luchtdruk", "neerslag", "verdamping", "oorzaak-gevolgrelatie"],
       "In drie stappen beschrijven hoe El Niño leidde tot het definitief opdrogen van het Poopómeer."),
 },
 "kaarten": [("za", [22, 23]), ("kz", [22, 25])]},
"Het waterschap Schieland en Krimpenerwaard": {
 "labels": {"b16": "bron 16: waterschappen in Nederland",
            "b17": "bron 17: het waterschap Schieland en Krimpenerwaard"},
 "desc": {"b16": "Kaart van Nederland met 21 genummerde waterschappen. Legenda: 1 Noorderzijlvest, 2 Fryslân, 3 Hunze en "
                 "Aa's, 4 Drents Overijsselse Delta, 5 Vechtstromen, 6 Vallei en Veluwe, 7 Rijn en IJssel, 8 De "
                 "Stichtse Rijnlanden, 9 Amstel, Gooi en Vecht, 10 Hollands Noorderkwartier, 11 Rijnland, 12 Delfland, "
                 "13 Schieland en Krimpenerwaard, 14 Rivierenland, 15 Hollandse Delta, 16 Scheldestromen, 17 Brabantse "
                 "Delta, 18 De Dommel, 19 Aa en Maas, 20 Limburg, 21 Zuiderzeeland.",
          "b17": "Kaart van het waterschap Schieland en Krimpenerwaard met de Hollandse IJssel, de Waaiersluis, de "
                 "Rotte, de Nieuwe Maas en de Lek; Schieland ligt ten noorden en Krimpenerwaard ten zuiden van de "
                 "Hollandse IJssel. Legenda: bebouwing, industrie, tuinbouw, water, bos, akkerland, grasland; schaal "
                 "0-2,5-5 km. Schieland is grotendeels bebouwd, Krimpenerwaard vooral grasland."},
 "q": {
  27: ([L], ["waterschappen", "primaire waterkeringen", "grindwinning", "rivieren", "kaart lezen"],
       "Waterschappen herkennen zonder primaire waterkeringen en met recreatieplassen door grindwinning."),
  28: ([L], ["wateroverlast", "verstening", "polder", "hoogteligging", "piekbuien"],
       "Gebiedskenmerken geven waardoor Schieland veel neerslag moeilijker kan verwerken dan Krimpenerwaard."),
  29: ([L], ["overstromingskans", "dijkring", "risico", "Deltaprogramma", "redeneren"],
       "Het verschil in vastgestelde overstromingskans tussen de dijkringgebieden van Schieland en Krimpenerwaard beredeneren."),
  30: ([L], ["verzilting", "zoute kwel", "springtij", "doorspoelen", "zoetwatervoorziening"],
       "In twee stappen beschrijven hoe het openzetten van de Waaiersluis verzilting tegengaat."),
 },
 "kaarten": [("nr", [28]), ("md", [28])]},
"Aandachtswijken": {
 "labels": {"b18": "bron 18: groeikernen, groeisteden en Vinex-locaties in Nederland",
            "b19": "bron 19: aandachtswijken in Nederland",
            "b20": "bron 20: de Leefbaarometer van de stad Utrecht en omgeving, 2020",
            "b21": "bron 21: WOZ-waarde in de stad Utrecht en omgeving, 2020"},
 "text": _RENUM,
 "desc": {"b18": "Kaart van Nederland met groeikernen, groeisteden, overloopgebieden van de stad, Vinex-locaties en "
                 "gemeenten met een Vinex-locatie. Toelichting: Groeikern is een begrip uit de Derde Nota Ruimtelijke "
                 "Ordening (1974). Een groeikern maakt als overloopgebied van een nabijgelegen (grotere) stad een "
                 "sterke groei door. Groeistad is een begrip uit de Vierde Nota Ruimtelijke Ordening (1988). Een "
                 "groeistad moest de groei binnen de regio opvangen om daarmee de concentratie op de Randstad af te "
                 "zwakken.",
          "b19": "Kaart van Nederland met 18 genummerde steden met aandachtswijken, o.a. Amsterdam (Kolenkit, "
                 "Bijlmer), Rotterdam (Oud Noord, Bergpolder, Feijenoord), Den Haag (Schilderswijk, Transvaal), "
                 "Utrecht (Kanaleneiland, Ondiep, Overvecht, Zuilen Oost), Heerlen (Meezenbroek) en Groningen "
                 "(Korrewegwijk, De Hoogte); schaal 0-30-60 km.",
          "b20": "Kaart van de stad Utrecht en omgeving (Maarssen, Vleuten, Bilthoven, Nieuwegein, Bunnik, Houten) "
                 "met de uitkomsten van de Leefbaarometer per gebied. Legenda: zeer onvoldoende, ruim onvoldoende, "
                 "onvoldoende, zwak, voldoende, ruim voldoende, goed, zeer goed, uitstekend; schaal 0-1,3-2,6 km.",
          "b21": "Kaart van de stad Utrecht en omgeving met de WOZ-waarde per gebied. Legenda: WOZ-waarde (x 1.000 "
                 "euro): 150-200, 200-300, 300-500, 500-750, 750-1.000, meer dan 1.000; schaal 0-1,3-2,6 km."},
 "note": {"b19": "(In de PDF staat bij deze bron \"bron 2\"; volgens \"Bij deze opgave horen de bronnen 18 tot en met "
                 "21\" en vraag 31 is dit bron 19.)",
          "b20": "(In de PDF staat bij deze bron \"bron 3\"; volgens de opgave en vraag 32 is dit bron 20.)",
          "b21": "(In de PDF staat bij deze bron \"bron 4\"; volgens de opgave en vraag 32 is dit bron 21.)"},
 "links": {33: ["b20", "b21"]},
 "q": {
  31: ([L], ["groeikernen", "ruimtelijk beleid", "selectieve migratie", "aandachtswijken", "Randstad"],
       "In drie stappen beschrijven hoe het groeikernenbeleid bijdroeg aan een concentratie van problemen in wijken."),
  32: ([L], ["leefbaarheid", "Leefbaarometer", "WOZ-waarde", "verband", "kaart vergelijken"],
       "Het verband tussen de Leefbaarometer en de WOZ-waarde binnen de stad Utrecht geven."),
  33: ([L], ["leefbaarheid", "WOZ-waarde", "suburbanisatie", "verband", "redeneren"],
       "Beredeneren waarom het verband tussen leefbaarheid en WOZ-waarde buiten de stad Utrecht minder duidelijk is."),
  34: ([L], ["herstructurering", "gentrificatie", "woningvoorraad", "verdringing", "sociale cohesie"],
       "Nadelen geven voor huidige bewoners van aandachtswijken als de woningvoorraad wordt aangepast voor middeninkomens."),
 },
},
}
