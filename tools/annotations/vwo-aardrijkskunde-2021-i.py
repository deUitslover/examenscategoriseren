# Annotaties (STAP 1B, 3-4) voor VWO-AK-21-I-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/VWO-AK-21-I-O.pdf vwo-aardrijkskunde-2021-i
#   python3 tools/ak_emit.py output/vwo-aardrijkskunde-2021-i tools/annotations/vwo-aardrijkskunde-2021-i.py
SOURCE = "VWO Aardrijkskunde 2021-I"
KPDF = "pdfs/VWO-AK-21-I-K.pdf"

S = "Samenhang en verscheidenheid in de wereld"
A = "De aarde als natuurlijk systeem; samenhangen en diversiteit"
G = "Afbakening en gebiedskenmerken (Zuid-Amerika)"
L = "Nationale en regionale vraagstukken"

# page = 0-based index in the -K.pdf; rotate=90: map printed sideways on the sheet
KAARTEN = {
    "lasf": dict(page=15, rotate=90, slug="verenigde-staten-steden-los-angeles-en-san-francisco",
                 title="Verenigde Staten Steden Los Angeles en San Francisco",
                 desc="Verenigde Staten Steden Los Angeles en San Francisco (Grote Bosatlas 55e editie, kaartblad 210). "
                      "Kaarten: A. Los Angeles: verspreiding van bevolkingsgroepen; B. Los Angeles: hispanics; "
                      "C. Los Angeles: gentrificatie in etnische enclaves; D. San Francisco en omgeving: stedelijke groei sinds 1865; "
                      "E. San Francisco en omgeving: edge cities. Legenda kaart A: raciale samenstelling van de bevolking in 2010 "
                      "(o.a. blank, zwart, Aziatisch, gemengd en grote minderheden). De kaarten laten zien waar in Los Angeles de verschillende "
                      "bevolkingsgroepen wonen."),
    "nywa": dict(page=16, rotate=90, slug="verenigde-staten-steden-new-york-en-washington-dc",
                 title="Verenigde Staten Steden New York en Washington D.C.",
                 desc="Verenigde Staten Steden New York en Washington D.C. (Grote Bosatlas 55e editie, kaartblad 211). "
                      "Kaarten: A. New York: verspreiding van bevolkingsgroepen; B. New York: hispanics; C. New York; "
                      "D. Washington-Baltimore (stedelijke bebouwing, internationale luchthaven, edge city, o.a. Rosslyn, "
                      "Pentagon City, Crystal City); E. Edge city Tysons Corner. Legenda kaart A: raciale samenstelling van de "
                      "bevolking in 2010 (o.a. blank, zwart, Aziatisch, gemengd en grote minderheden). De kaarten laten de spreiding van "
                      "bevolkingsgroepen in New York en de edge cities rond Washington D.C. zien."),
    "pt": dict(page=11, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 1e editie, kaartblad 218A), schaal 1: 90.000.000. Legenda o.a.: "
                    "plaatgrens, ontstaan van nieuwe plaatgrenzen, oceanische rug met dwarsbreuken en centrale kloof, trog, "
                    "actieve subductie (met richting), transforme plaatgrens, slenk, divergente beweging van platen, "
                    "beweging van platen met richting in cm/jaar, epicentra van aard- en zeebevingen, zware tot zeer zware "
                    "bevingen, catastrofale aardbeving met jaartal, tsunamirisico, vulkaan uit het kwartair, hotspot in de "
                    "aardmantel, keten van dode vulkanen. De wereldkaart toont de tektonische platen met hun namen en de "
                    "bewegingen langs de plaatgrenzen."),
    "zoa": dict(page=8, slug="zuidoost-azie", title="Zuidoost-Azië",
                desc="Zuidoost-Azië (Grote Bosatlas 55e editie, kaartblad 158/159), schaal 1: 16.000.000, met inzetkaart "
                     "A. Java en Bali (1: 7.500.000). Natuurkundige overzichtskaart met hoogte- en dieptekleuren, rivieren, "
                     "plaatsen, verkeer en grenzen; symbolen o.a. werkzame vulkaan en epicentrum aardbeving. De kaart laat "
                     "het reliëf van de kustgebieden van Java en Sumatra rond de Straat Sunda zien."),
    "al": dict(page=14, slug="azie-landschappen", title="Azië Landschappen",
               desc="Azië Landschappen (Grote Bosatlas 55e editie, kaartblad 146/147), schaal 1: 42.000.000. Legenda: "
                    "(sub)tropische vochtige loofbossen, (sub)tropische droge loofbossen, (sub)tropische naaldbossen, "
                    "gematigde loof- en gemengde bossen, gematigde naaldbossen, boreale bossen (taiga), (sub)tropische "
                    "graslanden, savannes en struiken, gematigde graslanden (steppe), regelmatig overstroomde graslanden, "
                    "montane graslanden, toendra en ijs, mediterrane bossen, woestijnen en droge struiken, mangrove. "
                    "De kaart toont de landschapszones van Azië, waaronder de taiga in Siberië."),
    "kl": dict(page=12, slug="aarde-klimaat-luchtdruk-en-winden", title="Aarde Klimaat",
               desc="Aarde Klimaat (Grote Bosatlas 55e editie, kaartblad 240B en 240D): luchtdruk en winden in januari en "
                    "luchtdruk en winden in juli, schaal 1: 200.000.000. Legenda: gebied met hoge luchtdruk, gebied met lage "
                    "luchtdruk, isobaar (luchtdruk in hectoPascal), bestendige wind, veranderlijke wind, plaatselijke wind, "
                    "gebied met veelvuldig optredende windstilte. De kaarten tonen o.a. het hogedrukgebied boven Azië in "
                    "januari, de moessonwinden en de passaten."),
    "za": dict(page=6, rotate=90, slug="zuid-amerika", title="Zuid-Amerika",
               desc="Zuid-Amerika (Alcarta 1e editie, kaartblad 204/205), schaal 1: 20.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen, verkeer en grenzen. De kaart toont "
                    "o.a. het Andesgebergte, het Amazonebekken, het Hoogland van Guyana en het Hoogland van Brazilië."),
    "kz": dict(page=13, slug="aarde-klimaatgebieden-zeestromen", title="Aarde Klimaatgebieden / Zeestromen",
               desc="Aarde Klimaatgebieden / Zeestromen (Grote Bosatlas 55e editie, kaartblad 244), schaal 1: 90.000.000, "
                    "met inzetkaart A. Stromingssysteem. Legenda: A. tropische regenklimaten (Af, Aw en As), B. droge "
                    "klimaten (BS, BW), C. maritieme klimaten van de gematigde zone (Cs, Cw, Cf), D. continentale "
                    "klimaten (Df, Dw), E. polaire klimaten (ET, EF en EH); zeestromen: relatief warme zeestroom, relatief "
                    "koude zeestroom, koude kustwateren (opstijgend diepwater). De kaart toont de klimaatgebieden volgens "
                    "Köppen en de zeestromen, zoals de Peru- of Humboldtstroom."),
    "zn": dict(page=10, slug="zuid-nederland", title="Zuid-Nederland",
               desc="Zuid-Nederland (Grote Bosatlas 55e editie, kaartblad 24/25), schaal 1: 600.000. Topografische "
                    "kaart met bodemgebruik (akkerbouw, grasland, bos, woongebied enz.), rivieren, kanalen, dijken, "
                    "waterkeringen en verkeer. De kaart toont de grote rivieren (Waal, Maas) in Zuid-Nederland en het "
                    "gebied stroomopwaarts van Heesselt en Varik."),
}

EX = {
"Ontwikkeling en migratie in Afrika": {
 "labels": {"b1": "bron 1: veranderingen in de VN-ontwikkelingsindex in Afrika en migratie naar bestemmingen buiten Afrika",
            "b2": "bron 2: migratiesaldi in Afrika",
            "b3": "bron 3: bruto nationaal product (bnp) per inwoner",
            "b4": "bron 4: economische ontwikkeling en migratie in Afrika"},
 "desc": {"b1": "Kaart van Afrika met per land de score op de VN-ontwikkelingsindex (in drie categorieën: I (<0,4), II (0,4-0,6), "
                "III (>0,6)), de verandering tussen 2000 en 2015 (verslechtering, enige verbetering, sterke verbetering, zeer sterke "
                "verbetering) en met cirkels het aantal intercontinentale emigranten per 1.000 inwoners in 2015 (5, 10, 50, 100, 250).",
          "b2": "Kaart van Afrika met per land het aantal immigranten minus aantal emigranten per 1.000 inwoners, 2010-2015. "
                "Legenda: vertrekoverschot 0-5, 5-10, 10-15, 15 of meer; vestigingsoverschot 0-5, 5-10, 10 of meer.",
          "b3": "Wereldkaart met het bruto nationaal product per inwoner in 2014 in klassen (minder dan 2500, 2500-10000, "
                "10000-15000, 15000-30000, 30000 of meer, geen gegevens) en met stippen het bruto nationaal product "
                "(1 stip is 1000 miljard euro).",
          "b4": "Grafiek: een migratietransitiemodel (de transitie van een emigratieland naar een immigratieland), met op de "
                "horizontale as de economische ontwikkeling en op de verticale as migratie; de lijn emigratie stijgt eerst snel en "
                "daalt daarna, de lijn immigratie stijgt geleidelijk en snijdt de emigratielijn."},
 "q": {
  1: ([S], ["VN-ontwikkelingsindex", "indicatoren", "dimensies", "ontwikkelingspeil", "levensverwachting"],
      "Twee indicatoren van de VN-ontwikkelingsindex uit verschillende dimensies noemen."),
  2: ([S], ["VN-ontwikkelingsindex", "kaart lezen", "intercontinentale migratie", "Afrika", "juist/onjuist"],
      "Uitspraken over ontwikkeling en migratie in Afrika beoordelen met een kaart."),
  3: ([S], ["migratie", "pushfactoren", "armoede", "migratiesaldo", "bnp per inwoner"],
      "Met gegevens van twee landen aantonen dat armoede niet de enige oorzaak van migratie is en een andere oorzaak noemen."),
  4: ([S], ["migratietransitiemodel", "economische ontwikkeling", "emigratie", "immigratie", "migratiesaldo"],
      "De invloed van economische ontwikkeling op migratie beschrijven in de drie fases van het migratietransitiemodel."),
 }},
"Ruimtelijke segregatie in Washington D.C.": {
 "labels": {"b5": "bron 5: ruimtelijke segregatie in Washington D.C."},
 "desc": {"b5": "Kaart van Washington D.C. met per wijk een combinatie van inkomen en aandeel minderheden (van hoog inkomen, "
                "weinig minderheden tot laag inkomen, overwegend minderheden), met het Witte Huis, het Capitool, de Potomac en "
                "Rosslyn. Legenda: afnemend inkomen, toenemend aandeel minderheden, water, park/groenvoorziening, wegen, grens "
                "Washington D.C. Schaal 0-1,5-3 km."},
 "kaarten": [("lasf", [6]), ("nywa", [6, 8])],
 "q": {
  5: ([S], ["wereldsteden", "politieke wereldstad", "internationaal stedelijk netwerk", "hoogopgeleide migranten", "redeneren"],
      "Beredeneren waarom in Washington D.C. veel hoogopgeleide buitenlanders wonen vanuit de functie van de stad in het internationale stedelijke netwerk."),
  6: ([S], ["bevolkingsgroepen", "spreidingspatroon", "hispanics", "migratie", "kaart vergelijken"],
      "Aangeven welke bevolkingsgroepen in Los Angeles meer vertegenwoordigd zijn dan in New York en Washington D.C. en waardoor."),
  7: ([S], ["ruimtelijke segregatie", "spreidingspatroon", "inkomen", "minderheden", "kaart lezen"],
      "Het patroon van ruimtelijke segregatie in Washington D.C. beschrijven met gegevens uit een kaart."),
  8: ([S], ["edge city", "suburbanisatie", "stedelijke kern", "begripsomschrijving", "kaart vergelijken"],
      "Het begrip edge city omschrijven en een verschil geven tussen Rosslyn en andere edge cities."),
 }},
"De uitbarsting van Anak Krakatau": {
 "labels": {"b6": "bron 6: Krakatau en Anak Krakatau",
            "b7": "bron 7: dwarsdoorsnede Anak Krakatau en omgeving",
            "b8": "bron 8: Indonesië: door tsunami getroffen gebied, 22 december 2018"},
 "desc": {"b6": "Twee foto's van Anak Krakatau vóór en na de uitbarsting van 22 december 2018.",
          "b7": "Kaartje van Anak Krakatau met de eilanden Sertung, Krakatau Kecil en Krakatau Besar (Rakata), de dieptelijn -250 "
                "en de lijn A-B van de dwarsdoorsnede. Legenda: kustlijn voor de uitbarsting van 1883, huidige kustlijn, actieve "
                "eruptiekrater (Anak Krakatau = 'Kind van Krakatau'), dwarsdoorsnede. Daaronder de dwarsdoorsnede A-B (hoogte in "
                "m van -300 tot 300, afstand 0-16 km, richting noordoosten) met zeeniveau, de caldera, Anak Krakatau en Krakatau Kecil.",
          "b8": "Kaart van de Straat Sunda tussen Sumatra en Java met Anak Krakatau en het door de tsunami getroffen gebied langs de "
                "kust. Serang: 12 doden, 30 gewonden, 28 vermisten. Pandeglang: 207 doden, 755 gewonden, 7 vermisten, 11.453 "
                "ontheemden. Legenda: getroffen gebied. Schaal 0-15-30 km."},
 "kaarten": [("pt", [9]), ("zoa", [12])],
 "q": {
  9: ([A], ["subductie", "vulkanisme", "convergente plaatgrens", "tektonische platen", "magma"],
      "Het ontstaan van de vulkaanketen waartoe Anak Krakatau behoort in twee stappen beschrijven met de namen van de platen."),
  10: ([A], ["explosief vulkanisme", "caldera", "dwarsdoorsnede", "oorzaak-gevolgrelatie"],
       "Uitleggen hoe de diepere plek (caldera) in de zeebodem bij Anak Krakatau is ontstaan."),
  11: ([A], ["tsunami", "vulkaanuitbarsting", "aardverschuiving", "tsunamiwaarschuwing", "hazard"],
       "Het ontstaan van de tsunami door de uitbarsting van Anak Krakatau beschrijven en verklaren waarom een waarschuwing uitbleef."),
  12: ([A], ["tsunami", "kustvlakte", "gebiedskenmerk", "kwetsbaarheid", "kaart lezen"],
       "Een gebiedskenmerk geven waardoor de tsunami de regio Pandeglang harder trof dan de regio Serang."),
 }},
"De Trans-Siberische spoorlijn": {
 "labels": {"b9": "bron 9: infrastructuur Rusland",
            "b10": "bron 10: foto's van vier spoorlijnen die deel uitmaken van de Trans-Siberische Lijn",
            "b11": "bron 11: klimaatgrafieken a tot en met d",
            "b12a": "bron 12a: jaarlijkse neerslag Azië",
            "b12b": "bron 12b: temperatuur en neerslag in januari Azië",
            "b12c": "bron 12c: temperatuur en neerslag in juli Azië"},
 "desc": {"b9": "Kaart van Rusland met de infrastructuur: de Trans-Siberische Lijn van Moskou naar Vladivostok, de "
                "Bajkal-Amur-Magistrale, de Trans-Mantsjoerische Lijn en de Trans-Mongolische Lijn, andere spoorlijnen en "
                "plaatsen zoals Omsk, Ulan Ude en Chabarovsk.",
          "b10": "Vier foto's (foto a tot en met d) van treinen in verschillende landschappen langs de Trans-Siberische Lijn: "
                 "foto a een trein door een bebost dal met een rivier, foto b een trein door een kale, heuvelachtige steppe, "
                 "foto c een trein door een vlak grasland, foto d een trein door een heuvelachtig, deels bebost gebied.",
          "b11": "Vier klimaatgrafieken (a, b, c en d) met per maand de neerslag (mm, 0-450) en de temperatuur (°C, -50 tot 40).",
          "b12a": "Kaart van Azië met de gemiddelde jaarlijkse neerslag in mm.",
          "b12b": "Kaart van Azië met de gemiddelde neerslag in januari in mm en isothermen (temperatuur in januari).",
          "b12c": "Kaart van Azië met de gemiddelde neerslag in juli in mm en isothermen (temperatuur in juli)."},
 "kaarten": [("al", [13]), ("pt", [15]), ("kl", [16])],
 "q": {
  13: ([A], ["landschapszones", "taiga", "steppe", "foto's interpreteren", "kaart lezen"],
       "Met foto's en kaarten de spoorlijn op een foto en het landschap langs de Bajkal-Amur-Magistrale herkennen."),
  14: ([A], ["klimaatgrafiek lezen", "landklimaat", "temperatuurverloop", "neerslag", "continentaliteit"],
       "Vier klimaatgrafieken koppelen aan plaatsen langs de Trans-Siberische Lijn."),
  15: ([A], ["riftvallei", "slenk", "divergente plaatgrens", "Bajkalmeer", "endogene processen"],
       "Het ontstaan van het Bajkalmeer als slenk door het uit elkaar trekken van de Euraziatische plaat beschrijven."),
  16: ([A], ["hogedrukgebied", "luchtdrukverdeling", "wintermoesson", "aflandige wind", "temperatuur"],
       "Het ontstaan van de koude winters in Vladivostok beschrijven vanuit de luchtdrukverdeling boven Azië."),
 }},
"Een geografisch beeld van Zuid-Amerika": {
 "labels": {},
 "q": {
  17: ([G], ["formele regio", "inkomensongelijkheid", "gini-coëfficiënt", "afbakening", "economische dimensie"],
       "Kenmerken van Zuid-Amerika als formele regio geven en landen noemen die politiek-historisch tot een andere regio horen."),
  18: ([G], ["gated communities", "favela's", "inkomensongelijkheid", "grootgrondbezit", "platteland"],
       "Woonwijken van rijken en armen benoemen en de inkomensongelijkheid op het Zuid-Amerikaanse platteland verklaren."),
  19: ([G], ["ontwikkelingsmogelijkheden", "dimensies", "natuurlijke hulpbronnen", "demografische transitie", "belemmeringen"],
       "Kenmerken uit verschillende dimensies geven die ontwikkeling in Zuid-Amerika bevorderen en een belemmering noemen."),
 }},
"De fysische geografie van Zuid-Amerika": {
 "labels": {"b13": "bron 13: drie landschapsfoto's in Zuid-Amerika",
            "b14": "bron 14: geologische bouw en gebergtevorming",
            "b15": "bron 15: oorspronkelijke plantengroei en landschappen in Zuid-Amerika"},
 "desc": {"b13": "Drie foto's: Roraima-tafelberg in het Hoogland van Guyana; Cordilleras de los Andes, Peru; Rio Branco in het "
                 "Amazonebekken.",
          "b14": "Wereldkaart van de geologische bouw en gebergtevorming. Legenda: alpien (jong) plooiingsgebied (tertiair), "
                 "hercynisch plooiingsgebied (carboon), caledonisch plooiingsgebied, oud schild (precambrium), schild "
                 "bedekt door jongere ongeplooide sedimenten, overig gebied bedekt met of weinig geplooide sedimenten, riftzone, "
                 "diepzeetrog. Met o.a. het Guyana-schild en het Braziliaanse schild.",
          "b15": "Kaart van Zuid-Amerika met de oorspronkelijke plantengroei en landschappen (hoge breedte, gematigde breedte, "
                 "subtropen, tropen, droge gebieden), met o.a. tropisch regenwoud in het Amazonebekken, hooggebergtegrasland in "
                 "de Andes en woestijn langs de kust van Peru (Sechura). Schaal 1: 65.000.000."},
 "kaarten": [("za", [20, 21, 22]), ("pt", [20]), ("kz", [22]), ("kl", [22])],
 "q": {
  20: ([G, A], ["actieve continentrand", "passieve continentrand", "subductie", "cordillera", "oude continentale korst"],
       "Fysisch-geografische kenmerken van Zuid-Amerika indelen bij de actieve of de passieve continentrand."),
  21: ([G, A], ["sedimentatie", "erosie", "hoogteverschil", "jong gebergte", "Amazonebekken"],
       "Twee oorzaken geven waardoor de Andes meer sediment aan het Amazonebekken levert dan de hooglanden van Brazilië en Guyana."),
  22: ([G, A], ["landschapszones", "lijzijde", "koude zeestroom", "passaat", "ITCZ", "woestijn"],
       "Het ontstaan van de woestijn Sechura verklaren met breedteligging, luchtstromen, gebergte en zeestromen."),
 }},
"Herstructurering in Zaandam": {
 "labels": {"b16": "bron 16: herstructurering Zaandam",
            "b17": "bron 17: Zaanstad",
            "b18": "bron 18: het Hembrugterrein",
            "b19": "bron 19: vier toekomstscenario's voor de wijk Poelenburg"},
 "desc": {"b16": "Foto: industrieel erfgoed langs de Zaan (de Lassiefabriek).",
          "b17": "Topografische kaart van Zaanstad en het noorden van Amsterdam met de gemeentegrens en markant industrieel "
                 "erfgoed uit de 19e en begin 20e eeuw: 1 Wormerwand, 2 Lassiefabriek, 3 zeepziederij De Adelaar, "
                 "4 Honigfabriek, 5 Verkadefabriek, 6 Hembrugterrein, 7 stoommeelfabriek De Vrede. Met o.a. Poelenburg, "
                 "het Noordzeekanaal en Amsterdam. Schaal 0-1-2 km.",
          "b18": "Luchtfoto van het Hembrugterrein: een bebost terrein aan het water met oude industriegebouwen.",
          "b19": "Assenstelsel met vier kwadranten (a, b, c, d): horizontale as van lager opgeleiden naar hoger opgeleiden, "
                 "verticale as van lage werkloosheid naar hoge werkloosheid; a = lager opgeleiden en hoge werkloosheid, "
                 "b = hoger opgeleiden en hoge werkloosheid, c = lager opgeleiden en lage werkloosheid, d = hoger opgeleiden en "
                 "lage werkloosheid."},
 "q": {
  23: ([L], ["metropoolvorming", "Randstad", "Noordvleugel", "agglomeratie", "stedelijke ontwikkeling"],
       "Aangeven hoe stedelijke ontwikkelingen in Zaandam kunnen bijdragen aan metropoolvorming."),
  24: ([L], ["huizenprijzen", "economische dimensie", "draagvlak voorzieningen", "suburbanisatie", "redeneren"],
       "Beredeneren hoe Zaanstad economisch kan profiteren van de gestegen huizenprijzen in Amsterdam."),
  25: ([L], ["herstructurering", "creatieve sector", "schaalniveaus", "locatiefactoren", "industrieel erfgoed"],
       "Op twee schaalniveaus aangeven waarom het Hembrugterrein geschikt is voor de creatieve sector."),
  26: ([L], ["aandachtswijk", "gentrificatie", "sociaaleconomische samenstelling", "toekomstscenario", "argumenteren"],
       "Toekomstscenario's voor de bevolkingssamenstelling van Poelenburg beoordelen en beargumenteren."),
 }},
"De hoogwatergeul bij Heesselt en Varik": {
 "labels": {"b20": "bron 20: hoogwatergeul bij Heesselt en Varik gaat niet door"},
 "desc": {"b20": "Topografische kaart van de Waal bij Heesselt en Varik met de geplande hoogwatergeul (legenda), de Waal, de Maas "
                 "en plaatsen als Tiel, Dreumel, Heerewaarden, Rossum, Alem en Zaltbommel, en een inzetkaartje met de ligging van "
                 "het kaartfragment in Nederland. Schaal 0-1-2 km."},
 "kaarten": [("zn", [29])],
 "q": {
  27: ([L], ["meander", "hoogwatergeul", "Ruimte voor de Rivier", "vertragingstijd", "afvoercapaciteit"],
       "Aangeven waarom vroeger een meander werd afgesneden, waarom nu hoogwatergeulen worden aangelegd en wat het effect op de vertragingstijd is."),
  28: ([L], ["hoogwatergeul", "overstromingsrisico", "waterstand", "rivierverruiming", "kaart lezen"],
       "Aangeven in welke plaatsen het overstromingsrisico door de hoogwatergeul het meest zou afnemen en waardoor."),
  29: ([L], ["overstromingsrisico", "piekafvoer", "waterberging", "stroomopwaarts", "oorzaak-gevolgrelatie"],
       "Uitleggen dat maatregelen stroomopwaarts het overstromingsrisico bij Heesselt en Varik al hadden verkleind."),
  30: ([L], ["dijkdoorbraak", "overstromingsrisico", "evacuatie", "kwetsbaarheid", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom een dijkdoorbraak bij de hoogwatergeul een groot risico vormde voor de inwoners van Heesselt en Varik."),
 }},
}
