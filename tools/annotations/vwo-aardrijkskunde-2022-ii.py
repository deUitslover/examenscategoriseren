# Annotaties (STAP 1B, 3-4) voor VWO-AK-22-II-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/VWO-AK-22-II-O.pdf vwo-aardrijkskunde-2022-ii --ctx 13@270
# (--ctx 13@270: de inleiding "Paleogeografie / Bij deze opgave gebruik je in het kaartenkatern
#  de kaartbladen van Nederland over paleogeografie en geologie ..." geldt voor de hele opgave
#  en wordt een los contextblok, gekoppeld aan vraag 13 t/m 16)
#   python3 tools/ak_emit.py output/vwo-aardrijkskunde-2022-ii tools/annotations/vwo-aardrijkskunde-2022-ii.py
SOURCE = "VWO Aardrijkskunde 2022-II"
KPDF = "pdfs/VWO-AK-22-II-K.pdf"

S = "Samenhang en verscheidenheid in de wereld"
A = "De aarde als natuurlijk systeem; samenhangen en diversiteit"
G = "Afbakening en gebiedskenmerken (Zuid-Amerika)"
L = "Nationale en regionale vraagstukken"

KAARTEN = {
    "zet": dict(page=6, slug="zuidoost-europa-en-turkije", title="Zuidoost-Europa en Turkije",
                desc="Zuidoost-Europa en Turkije (Alcarta 1e editie, kaartblad 118/119), schaal 1: 7.000.000. Natuurkundige "
                     "overzichtskaart met hoogte- en dieptekleuren, plaatsen naar inwonertal, wegen, spoorwegen en luchthavens. "
                     "De kaart toont de ligging van Istanbul aan de Bosporus tussen de Zwarte Zee en de Zee van Marmara."),
    "eu": dict(page=3, slug="europa", title="Europa",
               desc="Europa (Grote Bosatlas 55e editie, kaartblad 72/73), schaal 1: 17.500.000. Staatkundige kaart met "
                    "landen, hoofdsteden, plaatsen naar inwonertal en verkeersverbindingen. De kaart toont de ligging van "
                    "Rusland en de andere landen rond de Zwarte Zee ten opzichte van de Bosporus en de Middellandse Zee."),
    "pt": dict(page=10, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 1e editie, kaartblad 218A), schaal 1: 90.000.000. Wereldkaart met de "
                    "lithosfeerplaten, plaatgrenzen (divergent, convergent/subductie, transform), bewegingsrichting van de "
                    "platen, hotspots, vulkanen en aardbevingen naar zwaarte en diepte. De kaart laat het verschil zien "
                    "tussen aardbevingen langs subductiezones en bij hotspots zoals Yellowstone."),
    "npg": dict(page=12, rotate=90, slug="nederland-paleogeografie", title="Nederland Paleogeografie",
                desc="Nederland Paleogeografie (Grote Bosatlas 55e editie, kaartblad 28). Reeks kaartjes van Nederland: "
                     "A1-A4 rivierlopen en ijsbedekking (o.a. Saalien, Weichselien), B geologische tijdschaal, C glaciale "
                     "verschijnselen uit het Saalien (stuwwallen, keileem, smeltwaterafzettingen, ijsrandlijn), D1-D4 "
                     "Midden-Atlanticum, Laat-Atlanticum, Subatlanticum en Late Middeleeuwen (strandwallen, veen, klei, "
                     "getijdengebied). De kaarten tonen hoe stuwwallen uit het Saalien de rivieren verlegden en hoe de kust "
                     "zich sloot."),
    "ngl": dict(page=13, rotate=90, slug="nederland-geologie", title="Nederland Geologie",
                desc="Nederland Geologie (Grote Bosatlas 55e editie, kaartblad 29), schaal 1: 1.200.000. Geologische kaart "
                     "van de afzettingen aan het oppervlak, ingedeeld naar ouderdom (holoceen, pleistoceen met o.a. Saalien "
                     "en Weichselien, tertiair) en ontstaanswijze (o.a. door landijs, rivieren, wind en zee afgezet). De "
                     "kaart toont o.a. de stuwwallen en keileem uit het Saalien op Texel en in Fryslân."),
    "nn": dict(page=9, slug="noord-nederland", title="Noord-Nederland",
               desc="Noord-Nederland (Grote Bosatlas 55e editie, kaartblad 20-21), schaal 1: 600.000. Topografische kaart "
                    "met bodemgebruik, hoogte, wegen, spoorwegen, plaatsen en streeknamen van Noord-Holland, Fryslân, "
                    "Groningen en Drenthe. De kaart toont de ligging van Texel en de streken in Fryslân, zoals Gaasterland."),
    "za": dict(page=4, rotate=90, slug="zuid-amerika", title="Zuid-Amerika",
               desc="Zuid-Amerika (Alcarta 1e editie, kaartblad 204/205), schaal 1: 20.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, landsgrenzen, plaatsen en vulkanen. De kaart "
                    "toont de Cordillera's van de Andes in Colombia, de ligging van Medellín en Cartagena en de ligging "
                    "van Bolivia (zonder kust, hoog in de Andes) ten opzichte van Chili."),
    "kl": dict(page=11, slug="aarde-klimaat", title="Aarde Klimaat",
               desc="Aarde Klimaat (Grote Bosatlas 55e editie, kaartblad 240A en C). Twee "
                    "wereldkaarten: temperatuur en neerslag in januari en temperatuur en neerslag in juli (isothermen, "
                    "neerslag in mm, ligging van de ITCZ). De kaarten tonen de verschuiving van de neerslag rond de evenaar "
                    "over het jaar."),
    "nl": dict(page=8, rotate=90, slug="nederland", title="Nederland",
               desc="Nederland (Alcarta 1e editie, kaartblad 32), schaal 1: 1.200.000. Kaart van Nederland met provincies, "
                    "plaatsen naar inwonertal, wegen, spoorwegen en de aangrenzende delen van België en Duitsland. De "
                    "kaart toont de ligging van de groeiende steden binnen en buiten de Randstad en van de grensprovincies "
                    "zoals Limburg."),
}

EX = {
"Regionale VN-ontwikkelingsindex": {
 "labels": {"b1": "bron 1: regionale VN-ontwikkelingsindex",
            "b2": "bron 2: regionale VN-ontwikkelingsindex in Oost-Azië in 1990 en 2018"},
 "desc": {"b2": "Twee kaarten van Oost-Azië (1990 en 2018) met per regio de VN-ontwikkelingsindex (legenda van 0,40 tot "
                "0,95; landsgrenzen, regiogrenzen, geen gegevens). In de kaart van 2018 zijn de landen a tot en met d "
                "aangegeven en de regio's X (in China) en Y (in Zuid-Korea). Schaal 0-375-750 km."},
 "q": {
  1: ([S], ["VN-ontwikkelingsindex", "HDI", "welzijnsniveau", "centrum-periferiemodel", "juist/onjuist", "kaart lezen"],
      "Uitspraken over de (regionale) VN-ontwikkelingsindex in Oost-Azië beoordelen."),
  2: ([S], ["centrum-periferiemodel", "wereldsysteem", "BRIC-land", "nieuw industrieland", "periferie", "kaart lezen"],
      "Landen in Oost-Azië indelen als BRIC-land, perifeer land, centrumland of nieuw industrieland."),
  3: ([S], ["wereldsysteem", "schaalniveau", "centrum-periferiemodel", "regionale ongelijkheid"],
      "De positie van China en Zuid-Korea in het wereldsysteem en van twee regio's op nationaal schaalniveau aangeven."),
  4: ([S], ["regionale ongelijkheid", "open-deurpolitiek", "speciale economische zones", "China", "redeneren"],
      "Beredeneren hoe het politiek-economische beleid van China sinds 1990 de regionale ongelijkheid heeft vergroot."),
 }},
"Wereldstad Istanbul": {
 "labels": {"b3": "bron 3: de Bosporus en het Istanbulkanaal"},
 "desc": {"b3": "Satellietfoto van de Bosporus en een kaart 'Ligging van het nieuw aan te leggen Istanbulkanaal' tussen de "
                "Zwarte Zee en de Zee van Marmara. Legenda: bebouwing, locaties voor nieuw aan te leggen eilanden, kanaal "
                "(in aanbouw), bruggen (in planning); met de luchthavens (o.a. Atatürk luchthaven, Sabiha Gökçen "
                "luchthaven, luchthaven in planning). Inzetkaart: ligging kaartfragment in Turkije."},
 "q": {
  5: ([S], ["wereldstad", "mondiaal knooppunt", "primate city", "argumenten", "kaart lezen"],
      "Argumenten geven voor en tegen de claim dat Istanbul een wereldstad is."),
  6: ([S], ["sociaal-culturele polarisatie", "migratiestromen", "wereldstad", "levensstijl", "redeneren"],
      "Beredeneren hoe internationale en nationale migratiestromen in Istanbul tot sociaal-culturele polarisatie leiden."),
  7: ([S], ["schaalniveau", "belangentegenstelling", "infrastructuur", "stedelijke ontwikkeling", "argumenten"],
      "Argumenten noemen die de burgemeester van Istanbul kan hebben tegen de aanleg van het Istanbulkanaal."),
  8: ([S], ["geopolitiek", "economische dimensie", "zee-engte", "scheepvaart", "kaart lezen"],
      "Aangeven welke economische kansen en geopolitieke bedreiging het Istanbulkanaal voor Rusland betekent."),
 },
 "kaarten": [("zet", [5, 8]), ("eu", [8])]},
"Endogene krachten in Yellowstone National Park": {
 "labels": {"b4": "bron 4: Yellowstone National Park",
            "b5": "bron 5: de terrasstructuren van Mammoth Hot Springs",
            "b6": "bron 6: de Old Faithful geiser"},
 "desc": {"b4": "Kaart 'Aardbevingen sinds 1973 in Yellowstone National Park' op een satellietbeeld, met aardbevingen (hoe "
                "groter de cirkel, hoe hoger de magnitude), breuken, de grens van Yellowstone National Park en water; "
                "schaal 0-17-34 km. Inzetkaart 'ligging kaartfragment' met hoogte in meters (0-200 tot hoger dan 2.000).",
          "b5": "Foto van de kalkterrassen van Mammoth Hot Springs.",
          "b6": "Foto van een uitbarsting van de Old Faithful geiser met toeschouwers."},
 "q": {
  9: ([A], ["hotspot", "mantelpluim", "continentale korst", "oceanische korst", "vulkanisme", "oorzaak-gevolgrelatie"],
      "Uitleggen waarom hotspotvulkanisme bij continentale korst minder vaak voorkomt dan bij oceanische korst."),
  10: ([A], ["aardbevingen", "subductiezone", "hotspot", "magnitude", "haarddiepte", "kaart vergelijken"],
       "Drie verschillen geven tussen aardbevingen bij subductiezones en aardbevingen bij hotspots."),
  11: ([A], ["gesteentekringloop", "hydrologische kringloop", "kalksteen", "oplossen", "afzetting", "volgorde"],
       "De stappen in het ontstaan van de kalkterrassen van Mammoth Hot Springs in de juiste volgorde zetten."),
  12: ([A], ["geiser", "hotspot", "grondwater", "druk", "magma", "beschrijven in stappen"],
       "In twee stappen het regelmatige uitbarstingspatroon van een geiser beschrijven."),
 },
 "kaarten": [("pt", [10])]},
"Paleogeografie van Nederland": {
 "labels": {"c1": "Paleogeografie (inleiding bij de opgave)",
            "b7": "bron 7: de Hogeberg op Texel"},
 "desc": {"b7": "Foto van de Hogeberg op Texel: een beboste heuvel achter een vlak grasland."},
 "links": {14: ["c1"], 15: ["c1"], 16: ["c1"]},
 "q": {
  13: ([A, L], ["Saalien", "stuwwallen", "landijs", "rivierloop", "geomorfologie", "oorzaak-gevolgrelatie"],
       "Uitleggen hoe stuwwallen uit het Saalien de huidige loop van de grote rivieren in Nederland hebben bepaald."),
  14: ([A], ["Weichselien", "ijstijd", "klimaten van Köppen", "toendraklimaat", "paleogeografie"],
       "Het klimaat van Nederland tijdens de laatste ijstijd (Weichselien) kiezen."),
  15: ([A, L], ["Subatlanticum", "strandwallen", "veenvorming", "zeeklei", "kustontwikkeling", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom in West-Nederland vanaf het Subatlanticum veen in plaats van zeeklei werd afgezet."),
  16: ([A], ["Saalien", "stuwwal", "keileem", "geologische kaart", "landijs", "kaart lezen"],
       "De ontstaansperiode van de Hogeberg op Texel en de regio van vergelijkbare heuvels in Fryslân geven."),
 },
 "kaarten": [("npg", [13, 14, 15, 16]), ("ngl", [13, 16]), ("nn", [16])]},
"'Wie is de mol?' in Colombia": {
 "labels": {"b8": "bron 8: het televisieprogramma 'Wie is de mol?'",
            "b9": "bron 9: Zuid-Amerika, tektoniek en vulkanisme",
            "b10": "bron 10: klimaatdiagrammen van Medellín en Cartagena",
            "b11": "bron 11: Adios Colombia"},
 "text": {"q17": "In 2019 speelde het programma 'Wie is de Mol?' zich af in Colombia. Hieronder staan drie uitspraken over "
                 "Colombia (a tot en met c) en zes begrippen (1 tot en met 6).\n"
                 "a Het percentage mensen met een volledig Europese, Afrikaanse of inheemse achtergrond daalt.\n"
                 "b Een volksraadpleging in Cajamarca in maart 2017 voorkwam de uitvoering van een groot mijnbouwproject.\n"
                 "c In een onderzoek gaf 20% van de huishoudens aan dat hun stem in de verkiezingen mede bepaald wordt door "
                 "gunsten, geschenken of banen in ruil voor hun stem.\n"
                 "1 bevolkingsparticipatie\n2 cliëntelisme\n3 elite\n4 etniciteit\n5 latifundia\n6 mestizering\n"
                 "2p 17 Noteer de letters a tot en met c onder elkaar op je antwoordblad. Schrijf achter elke letter het "
                 "daarbij behorende begrip. Let op: er blijven drie begrippen over."},
 "desc": {"b8": "Kaart 'Route van 'Wie is de mol?' in 2019' door Colombia (van Medellín via o.a. Barichara, Bucaramanga, "
                "Santa Fe de Bogotá naar de Caribische kust bij Santa Marta en Cartagena), met hoogte in meters (0-200 tot "
                "2.000-5.000), route per bus en route per vliegtuig; schaal 0-125-250 km.",
          "b9": "Kaart van Zuid-Amerika met platen (Caribische plaat, Noord-Andesplaat, Nazcaplaat, Zuid-Amerikaanse plaat), "
                "type plaatgrens (divergent, transform, convergent/subductie), hoofdbewegingsrichting van de plaat, "
                "aardbevingsrisico (laag-hoog), aardbevingen na 1980 naar kracht op de schaal van Richter (6-7, 7-8, 8-9, 9 "
                "of meer), vulkanen (met jaar van de meest recente uitbarsting) en hotspots.",
          "b10": "Twee klimaatdiagrammen (neerslag in mm per maand en temperatuur in °C): Medellín met het hele jaar veel "
                 "neerslag en twee neerslagpieken (rond april-mei en oktober-november); Cartagena met een droge periode van "
                 "december tot april, een natte periode van mei tot november en een hogere temperatuur dan Medellín.",
          "b11": "Met twee foto's: Bogotá (een hangbrug met een oude bus) en Medellín (uitzicht over de stad vanaf een "
                 "kabelbaan)."},
 "q": {
  17: ([G], ["mestizering", "cliëntelisme", "bevolkingsparticipatie", "etniciteit", "begrippen koppelen"],
       "Uitspraken over Colombia koppelen aan begrippen zoals mestizering, bevolkingsparticipatie en cliëntelisme."),
  18: ([G, A], ["Andes", "cordillera", "vulkanisme", "plooiingsgebergte", "ouderdom gebergte", "kaart vergelijken"],
       "Twee geologische verschillen geven tussen de Centrale en de Oostelijke Cordillera in Colombia."),
  19: ([G, A], ["klimaatdiagram lezen", "hoogteligging", "ITCZ", "neerslagpieken", "breedteligging", "temperatuur"],
       "Drie klimatologische verschillen tussen Medellín en Cartagena geven en verklaren."),
  20: ([G], ["mentale kaart", "beeldvorming", "geografisch beeld", "stereotypen", "redeneren"],
       "Beredeneren hoe een televisieprogramma zowel het geografische als het mentale beeld van Colombia versterkt."),
 },
 "kaarten": [("za", [18, 19]), ("kl", [19])]},
"Chili en Bolivia": {
 "labels": {"b12": "bron 12: Chili en Bolivia",
            "b13": "bron 13: export van Chili en Bolivia in 1995 en 2017",
            "b14": "bron 14: bnp per hoofd van Chili en Bolivia",
            "b15": "bron 15: economische ongelijkheid in Chili en Bolivia"},
 "text": {"b13": "bron 13\nExport van Chili in 1995 en 2017\n"
                 "totale waarde 1995: 15,9 miljard dollar | totale waarde 2017: 70,1 miljard dollar\n"
                 "geraffineerd koper 24% | kopererts 24%\n"
                 "kopererts 12% | geraffineerd koper 21%\n"
                 "houtpulp 7,6% | visfilet 4,1%\n"
                 "dierlijk meel 3,9% | houtpulp 3,8%\n"
                 "druiven 3,2% | ruwe koper 2,1%\n"
                 "Export van Bolivia in 1995 en 2017\n"
                 "totale waarde 1995: 1,2 miljard dollar | totale waarde 2017: 8,59 miljard dollar\n"
                 "zinkerts 14% | petroleum, gas 32%\n"
                 "goud 11% | zinkerts 17%\n"
                 "tin (ruw) 10% | goud 13%\n"
                 "gezaagd hout 7,9% | edele metalen 6,5%\n"
                 "petroleum, gas 7,7% | sojameel 5,5%"},
 "desc": {"b14": "Lijngrafiek van het bnp per hoofd (x $1.000) van Chili en Bolivia van 1980 tot 2018: Chili stijgt van "
                 "ongeveer 9 naar ongeveer 22, Bolivia van ongeveer 4 naar ongeveer 7.",
          "b15": "Twee staafdiagrammen (Chili en Bolivia) met het aandeel in het totale bezit (%) van de armste 50%, de "
                 "groep 50 - 90% en de rijkste 10% in 2000, 2006, 2009, 2011, 2013 en 2015. In beide landen bezit de "
                 "armste 50% in alle jaren ongeveer 15 tot 22% van het totale bezit."},
 "q": {
  21: ([G], ["democratisering", "dictatuur", "politieke stabiliteit", "Zuid-Amerika", "jaren 80"],
       "De politieke verandering noemen die veel Zuid-Amerikaanse landen sinds de jaren 80 hebben doorgemaakt."),
  22: ([G], ["neoliberalisme", "vrije markt", "exportvalorisatie", "grondstofafhankelijkheid", "exportpakket"],
       "Het verschil in staatsinvloed op de economie tussen Chili en Bolivia en het uitblijven van exportvalorisatie in Chili aangeven."),
  23: ([G], ["Lorenzcurve", "economische ongelijkheid", "bnp per hoofd", "maatschappelijke onrust", "grafiek lezen"],
       "De Lorenzcurve noemen en met grafieken verklaren waarom in Chili en Bolivia maatschappelijke onrust uitbrak."),
  24: ([G], ["landlocked", "ligging", "Andes", "Altiplano", "economische ontwikkeling", "kaart lezen"],
       "Twee belemmeringen door de ligging van Bolivia voor verdere economische ontwikkeling geven."),
 },
 "kaarten": [("za", [24])]},
"Bevolkingsontwikkeling in de grote steden": {
 "labels": {"b16": "bron 16: ranglijst van relatief snelst groeiende steden",
            "b17": "bron 17: beschikbare banen mét en zonder grensbarrières"},
 "desc": {"b16": "Twee ranglijsten van de 50 grootste Nederlandse steden naar relatieve bevolkingsgroei, 1968 - 1983 "
                 "(1 Zoetermeer, 2 Spijkenisse, 3 Purmerend, 4 Hoorn, 5 Alphen aan den Rijn, 6 Haarlemmermeer, 7 Alkmaar, "
                 "8 Oss, 9 Gouda, 10 Ede, ... 46 Utrecht, 47 Schiedam, 48 Rotterdam, 49 Amsterdam, 50 Den Haag) en 2008 - "
                 "2018 (1 Utrecht, 2 Amsterdam, 3 Amstelveen, 4 Den Haag, 5 Almere, 6 Groningen, 7 Amersfoort, 8 Arnhem, "
                 "9 Nijmegen, 10 Eindhoven, ... 49 Sittard-Geleen, 50 Heerlen), met lijnen die de verschuiving per stad "
                 "laten zien.",
          "b17": "Twee kaarten van Nederland per gemeente met het aantal banen dat binnen acceptabele reistijd bereikbaar is "
                 "(x1.000; van 0 - 250 tot meer dan 1.750), links mét en rechts zonder grensbarrières. Zonder "
                 "grensbarrières hebben vooral gemeenten in Limburg en andere grensgebieden veel meer banen binnen bereik."},
 "q": {
  25: ([L], ["groeikernenbeleid", "compacte stad", "spreiding", "Randstad", "ruimtelijk beleid", "bron vergelijken"],
       "De verandering in ruimtelijk beleid rond 1990 aangeven en terugzien in de ranglijsten van groeiende steden."),
  26: ([L], ["creatieve stad", "gentrificatie", "sociale ongelijkheid", "ruimtelijke ongelijkheid", "redeneren"],
       "Beredeneren waarom de ruimtelijke en sociale ongelijkheid in steden met een grote creatieve sector groter kan worden."),
  27: ([L], ["schaalniveau", "grensbarrières", "werkgelegenheid", "bereikbaarheid", "Limburg", "kaart vergelijken"],
       "Beredeneren waarom het schaalniveau belangrijk is bij het bepalen van het aantal bereikbare banen per gemeente."),
  28: ([L], ["ruimtelijk beleid", "Randstad", "verstedelijking", "krimp", "argumenteren"],
       "Een keuze maken en beargumenteren voor ruimtelijk beleid dat steden binnen of buiten de Randstad laat groeien."),
 },
 "kaarten": [("nl", [25, 27])]},
"Zeespiegelstijging en deltascenario’s": {
 "labels": {"b18": "bron 18: zeespiegelstijging en deltascenario's",
            "b19": "bron 19: toekomstscenario's"},
 "desc": {"b18": "Grafiek 'Verwachte zeespiegelstijging' (m, ten opzichte van 1995) van 1995 tot 2100 met drie banden: "
                 "versnellende zeespiegelstijging RCP8,5 (projectie voor 4 °C opwarming in 2100), versnellende "
                 "zeespiegelstijging RCP4,5 (projectie voor 2 °C opwarming in 2100) en de deltascenario's (tot ongeveer "
                 "1 m in 2100).",
          "b19": "Assenkruis met vier toekomstscenario's a tot en met d: horizontaal matige - snelle klimaatverandering, "
                 "verticaal laag - hoog overstromingsrisicobewustzijn. a: matige klimaatverandering en hoog "
                 "risicobewustzijn; b: snelle klimaatverandering en hoog risicobewustzijn; c: matige klimaatverandering en "
                 "laag risicobewustzijn; d: snelle klimaatverandering en laag risicobewustzijn."},
 "q": {
  29: ([L], ["zeespiegelstijging", "deltascenario's", "RCP-scenario", "landijs", "juist/onjuist", "grafiek lezen"],
       "Uitspraken over zeespiegelstijging en de deltascenario's beoordelen."),
  30: ([L], ["relatieve zeespiegelstijging", "bodemdaling", "absolute zeespiegelstijging", "Nederland"],
       "Aangeven waarom Nederland ook rekening houdt met relatieve zeespiegelstijging."),
  31: ([L], ["verzilting", "zoute kwel", "rivierafvoer", "zomer", "zeespiegelstijging", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom verzilting in West-Nederland vooral in de zomer optreedt."),
  32: ([L], ["toekomstscenario's", "overstromingsrisicobewustzijn", "klimaatverandering", "waterbeleid", "Deltaprogramma"],
       "Het gunstigste toekomstscenario voor Nederland kiezen en twee manieren noemen waarop de overheid dat kan bereiken."),
 }},
}
