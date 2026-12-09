# Annotaties (STAP 1B, 3-4) voor HAVO-AK-22-I-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/HAVO-AK-22-I-O.pdf havo-aardrijkskunde-2022-i
#   python3 tools/ak_emit.py output/havo-aardrijkskunde-2022-i tools/annotations/havo-aardrijkskunde-2022-i.py
SOURCE = "HAVO Aardrijkskunde 2022-I"
KPDF = "pdfs/HAVO-AK-22-I-K.pdf"

W = "Samenhangen en verschillen in de wereld"
A = "Samenhangen en verschillen op aarde"
G = "Gebiedskenmerken"
L = "Nationale en regionale vraagstukken"

# page = 0-based index in the -K.pdf
KAARTEN = {
    "mo": dict(page=6, slug="midden-oosten-en-zuid-azie", title="Midden-Oosten en Zuid-Azië",
               desc="Midden-Oosten en Zuid-Azië (Grote Bosatlas 55e editie, kaartblad 148/149), schaal 1: 18.000.000. "
                    "Natuurkundige overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen, verkeer en grenzen, "
                    "van de Hoorn van Afrika en het Arabisch Schiereiland tot India. De kaart toont o.a. de ligging van "
                    "Djibouti aan de smalle zeestraat tussen de Rode Zee en de Golf van Aden, op de scheepvaartroute "
                    "naar het Suezkanaal."),
    "kg": dict(page=10, slug="aarde-klimaatgebieden-zeestromen", title="Aarde Klimaatgebieden / Zeestromen",
               desc="Aarde Klimaatgebieden / Zeestromen (Grote Bosatlas 55e editie, kaartblad 244), schaal 1: 90.000.000. "
                    "Wereldkaart met de klimaatgebieden volgens Köppen (A-, B-, C-, D- en E-klimaten met subtypen), "
                    "warme en koude zeestromen, en een inzetkaart over de oceanische circulatie. De kaart toont o.a. waar "
                    "savanneklimaten en steppeklimaten liggen en welke kusten aan een koude zeestroom liggen."),
    "kl": dict(page=11, slug="aarde-klimaat", title="Aarde Klimaat",
               desc="Aarde Klimaat (Grote Bosatlas 55e editie, kaartblad 240A-D), schaal 1: 200.000.000. Vier kaarten: "
                    "temperatuur en neerslag in januari en in juli, en luchtdruk en winden in januari en in juli (gebieden "
                    "met hoge en lage luchtdruk, isobaren, bestendige en veranderlijke winden). De kaarten tonen o.a. de "
                    "jaarlijkse verschuiving van de luchtdrukgebieden tussen januari en juli en de neerslag en temperatuur "
                    "in de Himalaya in januari en juli."),
    "fg": dict(page=8, slug="aarde-fysische-geografie", title="Aarde Fysische geografie",
               desc="Aarde Fysische geografie (Alcarta 1e editie, kaartblad 214/215), schaal 1: 90.000.000. Natuurkundige "
                    "wereldkaart met hoogte- en dieptekleuren, gebergten, laaglanden en oceanen. De kaart toont o.a. de "
                    "ligging van gebergten en het binnenland van de continenten, ver van zee."),
    "br": dict(page=5, slug="brazilie", title="Brazilië",
               desc="Brazilië (Grote Bosatlas 55e editie, kaartblad 228), schaal 1: 20.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, stuwdammen en stuwmeren, deelstaten, plaatsen, "
                    "wegen, nationale parken en grenzen. De kaart toont o.a. de noordoostkust van Brazilië bij São Luís "
                    "en de rivier de Parnaíba die daar in zee uitmondt."),
    "nn": dict(page=7, slug="noord-nederland", title="Noord-Nederland",
               desc="Noord-Nederland (Grote Bosatlas 55e editie, kaartblad 20-21), schaal 1: 600.000. Topografische kaart "
                    "met bodemgebruik (o.a. akkerbouw, grasland, bos, natuurgebied, woongebied, bedrijventerrein), wegen, "
                    "spoorwegen, kanalen, grenzen en plaatsen. De kaart toont o.a. het IJsselmeer, het Markermeer "
                    "en de omliggende polders van Flevoland en Noord-Holland."),
}

EX = {
"China in de Hoorn van Afrika": {
 "labels": {"b1": "bron 1: China opent eerste marinebasis in het buitenland",
            "b2": "bron 2: de Chinese parelkettingstrategie"},
 "desc": {"b2": "Kaart van de landen rond de Indische Oceaan met o.a. Iran, Pakistan, India, China, Myanmar, Thailand, "
                "Maleisië, Indonesië, Saoedi-Arabië en de Hoorn van Afrika (Eritrea, Djibouti, Jemen, Ethiopië, Somalië, "
                "Kenia). Legenda: Chinese haven (parel), Amerikaanse marinebasis, gebied met piratenactiviteit, "
                "belangrijke scheepvaartroute, Hoorn van Afrika. Er liggen Chinese havens in o.a. Pakistan, Sri Lanka, "
                "Bangladesh en Myanmar, maar niet in India."},
 "kaarten": [("mo", [2])],
 "q": {
  1: ([W], ["investeringen", "grondstoffen", "afzetmarkt", "opkomst van China", "Afrika"],
      "Twee redenen geven waarom China steeds meer in Afrika investeert."),
  2: ([W], ["scheepvaartroutes", "zeestraat", "geopolitiek", "piraterij", "kaart lezen"],
      "Drie redenen geven waarom China zijn marinebasis juist in Djibouti heeft aangelegd."),
  3: ([W], ["politieke dimensie", "geopolitiek", "machtsverhoudingen", "opkomst van China"],
      "Vanuit de politieke dimensie aangeven waarom de Verenigde Staten de Chinese parelkettingstrategie als bedreigend ervaren."),
  4: ([W], ["geopolitiek", "concurrentie", "buurlanden", "opkomst van China", "redenering"],
      "Beredeneren waarom China wel havens heeft aangelegd in de buurlanden van India maar niet in India zelf."),
 }},
"Globalisering van het internet": {
 "labels": {"b3": "bron 3: opkomst en ontwikkeling van het internet",
            "b4": "bron 4: internetverkeer in 1993, tien jaar na introductie",
            "b5": "bron 5: percentage van de bevolking dat het internet gebruikt in 2017"},
 "desc": {"b4": "Wereldkaart met lijnen van het internetverkeer in 1993. De meeste verbindingen lopen tussen Noord-Amerika "
                "en Europa; er zijn enkele lijnen naar Zuid-Amerika, Afrika, Azië en Australië.",
          "b5": "Wereldkaart met per land het percentage van de bevolking dat het internet gebruikt in 2017. Legenda: geen "
                "gegevens, 0% tot 100% in stappen van 10%. Hoge percentages in Noord-Amerika, Europa en Australië, lage "
                "percentages in grote delen van Afrika."},
 "q": {
  5: ([W], ["culturele globalisering", "culturele identiteit", "regionale ongelijkheid", "economische globalisering"],
      "Bepalen of drie uitspraken over culturele en economische globalisering juist of onjuist zijn."),
  6: ([W], ["diffusie", "globalisering", "ict-technologie", "centrum-periferie", "kaart lezen"],
      "Met drie bronnen in drie stappen het diffusieproces van de globalisering van het internet beschrijven."),
  7: ([W], ["migratie", "migratienetwerken", "informatie", "communicatie", "internet"],
      "Twee redenen geven waarom het internet bijdraagt aan een toename van mondiale migratiestromen."),
  8: ([W], ["sociale media", "censuur", "politieke dimensie", "globalisering"],
      "Een reden geven waarom overheden de toegang tot sociale media beperken."),
 }},
"Graslanden in de wereld": {
 "labels": {"b6": "bron 6: graslanden in de wereld",
            "b7": "bron 7: klimaatgrafiek van een van de vier locaties in bron 6"},
 "desc": {"b6": "Wereldkaart 'Twee typen graslanden' met de ligging van steppen en savannes, de evenaar en de keerkringen "
                "(23½° N.B. en 23½° Z.B.) en de locaties a (Noord-Amerika), b (Zuid-Amerika), c (Afrika) en d (Australië). "
                "Legenda: steppe, savanne.",
          "b7": "Klimaatgrafiek met de temperatuur (°C, lijn) en neerslag (mm, staven) per maand. De temperatuur ligt het "
                "hele jaar tussen ongeveer 27 en 31 °C; er valt veel neerslag van november tot en met april en vrijwel geen "
                "neerslag van juni tot en met september."},
 "kaarten": [("kg", [9, 10]), ("kl", [10, 11]), ("fg", [10])],
 "q": {
  9: ([A], ["klimaatgrafiek lezen", "savanne", "klimaten van Köppen", "zuidelijk halfrond", "kaart vergelijken"],
      "Bepalen bij welke van vier locaties een klimaatgrafiek hoort."),
  10: ([A], ["steppe", "hogedrukgebied", "continentaliteit", "regenschaduw", "koude zeestroom", "aflandige wind"],
       "Drie oorzaken geven waardoor in gebieden met steppen weinig neerslag valt."),
  11: ([A], ["savanne", "ITCZ", "verschuiving luchtdrukgebieden", "regentijd en droge tijd", "oorzaak-gevolgrelatie"],
       "Met de jaarlijkse verschuiving van de luchtdrukgebieden uitleggen waarom savannes tussen de keerkringen liggen."),
  12: ([A], ["verwoestijning", "klimaatverandering", "overbeweiding", "landdegradatie", "oorzaak-gevolgrelatie"],
       "Een natuurlijke oorzaak voor verwoestijning van graslanden geven en uitleggen hoe de mens bijdraagt aan verwoestijning."),
 }},
"De Mount Everest": {
 "labels": {"b8": "bron 8: de Mount Everest",
            "b9": "bron 9: Zuid-Azië platentektoniek",
            "b10": "bron 10: Zuid-Azië: jaartemperatuur en jaarlijkse neerslag"},
 "text": {"b8": "bron 8\nDe Mount Everest\nDe Mount Everest is met 8.848 m de hoogste berg op aarde. De voet van de berg "
                "bestaat uit metamorf gesteente en de top bestaat uit kalksteen. In het kalksteen worden fossielen gevonden "
                "die tot 400 miljoen jaar oud zijn. De Mount Everest ligt in het noordoosten van Nepal op de grens met China. "
                "Nepal is een arm land in de Himalaya. Het beklimmen van de Mount Everest wordt steeds populairder. De Mount "
                "Everest kan eigenlijk alleen veilig beklommen worden in de maanden april en mei. Gedurende deze periode is "
                "de kans op helder en windstil weer het grootst.\nLigging Mount Everest\nFile-klimmen op de Mount Everest"},
 "desc": {"b8": "Kaartje met de ligging van de Mount Everest in Nepal op de grens met China, en een foto van een lange rij "
                "klimmers op een besneeuwde graat van de Mount Everest.",
          "b9": "Kaart van Zuid-Azië met de Euraziatische plaat, de Iraanse plaat, de Arabische plaat, de Indisch-Australische "
                "plaat, de Chinese plaat en de Afrikaanse plaat. Legenda: platentektoniek (plaatgrens: convergent, "
                "subductie, transform, vermoedelijke plaatgrens, beweging van platen in cm/jaar), aardbevingsrisico (zeer "
                "hoog tot zeer laag), zware aardbevingen sinds 1970 (sterkte 7,0 en hoger, 6,0 - 6,9 op de schaal van "
                "Richter; gebied met een zware aardbeving met jaartal, o.a. Kasjmir 2005, Nepal 2015, Gujarat 2001), "
                "schaal 1 : 36.000.000.",
          "b10": "Kaart van Zuid-Azië met de jaarlijkse neerslag (langjarig gemiddelde in mm/jaar: 100, 250, 500, 1000, 2000, "
                 "3000, 4000; meer dan 75% van de jaarlijkse neerslag valt in de periode van de zomermoesson), temperatuur "
                 "(10°-isotherm in januari, 30°-isotherm in juli, lagere en hogere temperatuur), wintermoesson en "
                 "zomermoesson (pijlen), een hogedrukgebied (H) en een lagedrukgebied (L), schaal 1 : 36.000.000."},
 "kaarten": [("kl", [15])],
 "q": {
  13: ([A], ["platentektoniek", "convergente plaatgrens", "gebergtevorming", "Indisch-Australische plaat", "Euraziatische plaat"],
       "Met de namen van de tektonische platen aangeven waardoor de Mount Everest elk jaar hoger wordt."),
  14: ([A], ["gesteentekringloop", "metamorfose", "kalksteen", "sedimentatie", "mariene afzetting"],
       "Het proces noemen waardoor het metamorfe gesteente ontstond en het milieu waarin het kalksteen is afgezet."),
  15: ([A], ["moesson", "zomermoesson", "temperatuur", "neerslag", "klimaatkaart lezen"],
       "Aangeven waarom de maanden vóór april en na mei ongunstig zijn voor het beklimmen van de Mount Everest."),
  16: ([W], ["dimensies", "toerisme", "belangenconflict", "economische dimensie", "Nepal"],
       "Beredeneren dat bij minder klimvergunningen op de Mount Everest argumenten uit twee dimensies botsen."),
 }},
"Handelspartners van Brazilië": {
 "labels": {"b11": "bron 11: handelspartners Brazilië in 1997 en 2017",
            "b12": "bron 12: aandeel in de wereldhandel 2015"},
 "text": {"b11": "bron 11\nHandelspartners Brazilië in 1997 en 2017\n"
                 "Vier cirkeldiagrammen met het aandeel per werelddeel.\n"
                 "totale export 1997 (53,7 miljard dollar): Europa 31%, Zuid-Amerika 24%, Noord-Amerika 22%, Azië 18%, "
                 "Afrika 3%, overig 1% en 1%\n"
                 "totale import 1997 (63 miljard dollar): Europa 30%, Noord-Amerika 27%, Zuid-Amerika 20%, Azië 19%, "
                 "Afrika 3%, overig 1%\n"
                 "totale export 2017 (219 miljard dollar): Azië 43%, Europa 18%, Noord-Amerika 18%, Zuid-Amerika 16%, "
                 "Afrika 4%, overig 1%\n"
                 "totale import 2017 (141 miljard dollar): Azië 36%, Europa 25%, Noord-Amerika 21%, Zuid-Amerika 13%, "
                 "Afrika 4%, overig 1%\n"
                 "Legenda: Azië, Europa, Noord-Amerika, Zuid-Amerika, Afrika, Oceanië, ongeclassificeerd."},
 "desc": {"b12": "Cartogram van de wereld waarin de oppervlakte van elk land zijn aandeel in de wereldhandel in 2015 weergeeft "
                 "(vierkantje = 1% van het totale handelsvolume). De kleur geeft de gemiddelde jaarlijkse groei van het "
                 "bnp per hoofd van de bevolking 2005-2015 (in procenten) weer. Landen waarvan het aandeel in de "
                 "wereldhandel sinds 2005 is toegenomen tot meer dan 1,0% zijn dik omlijnd, waaronder Brazilië. Landen "
                 "met een aandeel van minder dan 0,5% zijn samengevoegd in één blok per werelddeel (o.a. rest van "
                 "Latijns-Amerika)."},
 "q": {
  17: ([G, W], ["handelsbalans", "triade", "global shift", "handelspartners", "diagram lezen"],
       "Met cirkeldiagrammen bepalen of uitspraken over de handelsbalans en handelspartners van Brazilië juist zijn."),
  18: ([G], ["welvaart", "welvaartsverschillen", "bevolkingsomvang", "indicatoren", "handelsvolume"],
       "Twee redenen geven waarom je uit de omvang van de Braziliaanse handel geen conclusies kunt trekken over de welvaart."),
  19: ([G], ["centrumpositie", "positie in Zuid-Amerika", "handel binnen Zuid-Amerika", "semi-periferie", "argumenteren"],
       "Twee argumenten geven tegen de claim dat Brazilië een centrumpositie heeft binnen Zuid-Amerika."),
  20: ([G], ["wereldhandel", "export van grondstoffen", "economische groei", "China", "argumenteren"],
       "Beargumenteren of het aandeel van Brazilië in de wereldhandel in 2025 boven 1% blijft."),
 }},
"Duinen in Brazilië: Lençóis Maranhenses": {
 "labels": {"b13": "bron 13: Lençóis Maranhenses",
            "b14": "bron 14: ontstaan van het duingebied van Lençóis Maranhenses"},
 "desc": {"b13": "Kaartjes met de ligging van Lençóis Maranhenses in de deelstaat Maranhão aan de noordoostkust van Brazilië, "
                 "ten oosten van São Luís, en een foto van witte zandduinen met blauwe meertjes ertussen in april.",
          "b14": "Blokdiagram van het duingebied met wind en regen vanaf zee, met meertjes tussen de duinen in april en "
                 "droge duinen in oktober. Daaronder een diagram met per maand de neerslag (in mm, staven) en de relatieve "
                 "kracht van de wind (geen tot sterk). De meeste neerslag valt van januari tot en met juni; de wind is het "
                 "sterkst van september tot en met december."},
 "links": {21: ["b14"]},
 "kaarten": [("br", [21])],
 "q": {
  21: ([G, A], ["exogene processen", "erosie", "sedimenttransport", "zeestromen", "duinvorming", "Parnaíba"],
       "De vijf stappen van het ontstaan van Lençóis Maranhenses ordenen en de rivier noemen die het zand aanvoert."),
  22: ([G, A], ["zandbodem", "infiltratie", "droge periode", "wind", "vegetatie"],
       "Twee oorzaken geven waardoor in Lençóis Maranhenses ondanks veel neerslag nauwelijks vegetatie groeit."),
  23: ([G], ["beeldvorming", "mental map", "stereotype", "toerisme", "Amazonegebied"],
       "Beredeneren dat het geringe aantal buitenlandse toeristen samenhangt met het mentale beeld van de Braziliaanse natuur."),
 }},
"Waterbeleid IJsselmeer": {
 "labels": {"b15": "bron 15: gemeten waterstanden en huidig streefpeil in het IJsselmeer",
            "b16": "bron 16: ligging Markerwadden",
            "b17": "bron 17: de Markerwadden in 2017 en 2020"},
 "desc": {"b15": "Lijngrafiek met de hoogte t.o.v. NAP (in meter, -0,50 tot 0,50) van januari tot en met december. Legenda: "
                 "huidig streefpeil (-0,40 m in de winter, -0,20 m in de zomer), gemiddelde waterstand, maximale / minimale "
                 "gemeten waterstand.",
          "b16": "Kaart van het Markermeer en het IJsselmeer met de Houtribdijk tussen Enkhuizen en Lelystad, de plaatsen "
                 "Hoorn, Volendam en Urk, en de Markerwadden in het Markermeer.",
          "b17": "Twee luchtfoto's van de Markerwadden: in 2017 een kale zandige eilandrand in aanleg, in 2020 begroeide "
                 "eilanden met moerasgebied."},
 "kaarten": [("nn", [27])],
 "q": {
  24: ([L], ["IJsselmeerpeil", "spuien", "afvoer", "noordwesterstorm", "piekafvoer"],
       "Aangeven waarom spuisluizen in de Afsluitdijk nodig zijn en welke combinatie van oorzaken hoge waterstanden in het IJsselmeer geeft."),
  25: ([L], ["waterstand", "seizoenen", "IJsselmeerpeil", "grafiek lezen"],
       "Met een grafiek aangeven in welke twee seizoenen de maximale waterstanden het meest afwijken van het gemiddelde."),
  26: ([L], ["streefpeil", "zoetwaterbuffer", "waterberging", "droogte", "integraal waterbeheer"],
       "Uitleggen waarom het streefpeil van het IJsselmeer in de zomer hoger is dan in de winter."),
  27: ([L], ["inpoldering", "Markerwadden", "natuurontwikkeling", "ruimtelijke ordening", "kaart lezen"],
       "Een reden geven voor het droogleggen van het Markermeer in de jaren 70 en 80 en een reden voor de aanleg van de Markerwadden."),
 }},
"Sittard: Zitterd Revisited": {
 "labels": {"b18": "bron 18: Sittard",
            "b19": "bron 19: plattegrond (1995) met foto's van het centrum van Sittard",
            "b20": "bron 20: Sittard: Zitterd Revisited",
            "b21": "bron 21: luxe appartementen bij Schootsvelden"},
 "desc": {"b18": "Kaart 'Ligging Sittard' met de historische binnenstad, het station en de grens met Duitsland, met een "
                 "inzetkaart van de ligging in Limburg. Legenda: station, spoorlijn, wegen, bebouwing, groenvoorziening, "
                 "landsgrens.",
          "b19": "Plattegrond van het centrum van Sittard in 1995 met vier foto's: ziekenhuis, garagebedrijven/drukkerijen, "
                 "middelbare school en markt - historische binnenstad. Legenda: gebouwen, bebouwd/ingericht gebied, "
                 "groenvoorziening, hoofdwegen, spoorlijnen.",
          "b20": "Maquette van Zitterd Revisited met Ligne, het voormalig ziekenhuisterrein en Schootsvelden. Legenda: "
                 "nieuwbouwprojecten, belangrijke historische bouwwerken / monumenten, parken, spoorlijn.",
          "b21": "Luchtfoto van een hoge appartemententoren bij Schootsvelden met de historische binnenstad, Ligne en het "
                 "voormalig ziekenhuisterrein op de achtergrond."},
 "q": {
  28: ([L], ["suburbanisatie", "bereikbaarheid", "ruimtegebrek", "voorzieningen", "stadsrand"],
       "Twee redenen geven waarom gesloopte scholen en een ziekenhuis niet in het centrum van Sittard werden herbouwd."),
  29: ([L], ["demografische krimp", "woningvraag", "binnenstedelijk bouwen", "leefbaarheid", "redenering"],
       "Beredeneren waarom op vrijgekomen terreinen in veel steden appartementen worden gebouwd, maar in Sittard niet."),
  30: ([L], ["bewonerskenmerken", "doelgroep", "luxe appartementen", "vergrijzing", "demografische krimp"],
       "Met twee bewonerskenmerken de doelgroep van luxe appartementen in Sittard noemen en verklaren waarom voor hen gebouwd is."),
  31: ([L], ["leefbaarheid", "herstructurering", "openbare ruimte", "voorzieningenniveau", "argumenteren"],
       "Twee keuzes in het project Zitterd Revisited beargumenteren die de leefbaarheid in en rond de binnenstad verbeteren."),
 }},
}
