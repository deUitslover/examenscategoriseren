# Annotaties (STAP 1B, 3-4) voor HAVO-AK-26-I-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/HAVO-AK-26-I-O.pdf havo-aardrijkskunde-2026-i --tail 9@265 --bron-at 17:13
#   python3 tools/ak_emit.py output/havo-aardrijkskunde-2026-i tools/annotations/havo-aardrijkskunde-2026-i.py
# --tail 9@265: de antwoordkeuzes A-D van vraag 9 staan ONDER "(1 punt)" en horen bij vraag 9.
# --bron-at 17:13: p17 heeft de kop "bron 13 Zuid-Amerika, temperatuur en neerslag" op één regel
#   (geen losse "bron 13"-regel), daarom als bron 13 aangewezen.
SOURCE = "HAVO Aardrijkskunde 2026-I"
KPDF = "pdfs/HAVO-AK-26-I-K.pdf"

W = "Samenhangen en verschillen in de wereld"
A = "Samenhangen en verschillen op aarde"
G = "Gebiedskenmerken"
L = "Nationale en regionale vraagstukken"

# page = 0-based index in the -K.pdf
KAARTEN = {
    "mig": dict(page=12, clip=(40, 25, 720, 380), slug="wereld-migratiesaldo", title="Wereld Migratiesaldo",
                desc="Wereld Migratiesaldo (Alcarta 2e editie, kaartblad 251F), schaal 1: 180.000.000. Wereldkaart met "
                     "het migratiesaldo per land (per 1.000 inwoners, jaargemiddelde 2015-2020). Legenda: meer dan 3 "
                     "(maximum 31), 1 tot 3, -1 tot 1, -3 tot -1, minder dan -3 (minimum -31), geen gegevens. De kaart "
                     "toont dat o.a. Noord-Amerika, West- en Noord-Europa, Australië en de Golfstaten een positief "
                     "migratiesaldo hebben."),
    "pt": dict(page=9, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 2e editie, kaartblad 220), schaal 1: 90.000.000. Wereldkaart met de "
                    "lithosfeerplaten, plaatgrenzen (oceanische rug, subductiezone, transformbreuk), bewegingsrichting "
                    "van de platen, hotspots, aardbevingen en vulkanen. De kaart toont o.a. de subductiezone ten zuiden "
                    "van Java, waar de Indisch-Australische plaat onder de Chinese (Euraziatische) plaat beweegt."),
    "afb": dict(page=10, slug="168a-afrika-bodemgebruik-en-natuurlijke-hulpbronnen",
                title="Afrika Bodemgebruik en natuurlijke hulpbronnen (168A)",
                desc="Afrika Bodemgebruik en natuurlijke hulpbronnen (Grote Bosatlas 56e editie, kaartblad 168A), schaal "
                     "1: 40.000.000. Kaart van Afrika met het bodemgebruik (o.a. bos, akkerbouw, plantages, "
                     "nomadische veeteelt / extensieve veeteelt, woestijn en halfwoestijn) en de delfstoffen en "
                     "energiebronnen. De kaart toont o.a. het bodemgebruik in Kenia en Tanzania, waar veel (nomadische) "
                     "veeteelt voorkomt."),
    "lw": dict(page=11, slug="aarde-luchtdruk-en-wind", title="Aarde Luchtdruk en wind",
               desc="Aarde Luchtdruk en wind (Alcarta 2e editie, kaartblad 228/229), schaal 1: 180.000.000. Vier "
                    "wereldkaarten (januari, maart, juli, september) met de luchtdruk aan zeeniveau, hoge- en "
                    "lagedrukgebieden, overheersende windrichtingen en de ligging van de ITCZ. De kaarten tonen dat de "
                    "ITCZ in maart en september over Oost-Afrika (het zuiden van Kenia) trekt."),
    "br": dict(page=6, slug="brazilie", title="Brazilië",
               desc="Brazilië (Grote Bosatlas 56e editie, kaartblad 210), schaal 1: 20.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen, wegen en grenzen. De kaart toont "
                    "o.a. het Amazonelaagland, het Hoogland van Brazilië en het Hoogland van Guyana, en de ligging van "
                    "de nationale parken uit bron 11 ten opzichte van het reliëf."),
    "hb": dict(page=13, rotate=90, clip=(230, 70, 1150, 785), slug="nederland-actueel-hoogtebestand", title="Nederland Actueel hoogtebestand",
               desc="Nederland Actueel hoogtebestand (Alcarta 2e editie, kaartblad 17), schaal 1: 1.200.000. Kaart van "
                    "Nederland met de hoogte ten opzichte van NAP in kleuren (van diep onder NAP tot ruim boven NAP), "
                    "rivieren en de aangrenzende delen van België en Duitsland. De kaart toont o.a. het hoogteverschil "
                    "in het stroomgebied van de Vecht, de Veluwe en de Sallandse Heuvelrug tussen de IJssel en de Vecht."),
    "mn": dict(page=8, slug="midden-nederland", title="Midden-Nederland",
               desc="Midden-Nederland (Grote Bosatlas 56e editie, kaartblad 20/21), schaal 1: 700.000. Topografische kaart "
                    "met bodemgebruik, rivieren, dijken, wegen, spoorwegen en plaatsen. De kaart toont o.a. de Vecht "
                    "tussen Ommen en Zwolle, het Zwarte Water, het Ketelmeer en het IJsselmeer, en de ligging van de "
                    "gemeenten Velsen (IJmuiden, aan het Noordzeekanaal), Tiel en Schiedam."),
}

EX = {
"De wereld van Nutella": {
 "labels": {"b1": "bron 1: Nutella",
            "b2": "bron 2: vier kaarten over de productieketen van Nutella (2022)"},
 "desc": {"b1": "Foto 'Een Nutella-café in Canada': een toonbank met Nutella-potten en het logo 'nutella café'.",
          "b2": "Vier wereldkaarten (a, b, c, d) over de productieketen van Nutella. Kaart a en c tonen hoeveelheden in "
                "1.000.000 kilo per land (a: minder dan 8 tot 100 en meer, met hoge waarden in Turkije en de Verenigde "
                "Staten; c: minder dan 25 tot 500 en meer, met hoge waarden in o.a. Ivoorkust, Ghana, Brazilië en "
                "Indonesië). Kaart b en d tonen per land 'aanwezig' of 'niet aanwezig' (b: veel landen in Europa, "
                "Amerika, Azië en Australië; d: een kleiner aantal landen, o.a. in Europa, Rusland, Brazilië en "
                "Australië)."},
 "q": {
  1: ([W], ["productieketen", "afzetgebied", "kaart vergelijken", "grondstoffen", "multinationale onderneming"],
      "Vier kaarten van bron 2 koppelen aan afzetgebied, fabrieken, cacao- en hazelnootproductie van Nutella."),
  2: ([W], ["offshoring", "productieketen", "voedingsmiddelenindustrie", "versheid", "redenering"],
      "Beredeneren waarom offshoring in de voedingsmiddelenindustrie moeilijker is dan in de kledingindustrie."),
  3: ([W], ["afzetmarkt", "bevolkingsgroei", "koopkracht", "dimensies", "demografische dimensie"],
      "Een economische en een demografische reden geven waarom Ferrero niet in Europa wil uitbreiden."),
  4: ([W], ["culturele diffusie", "amerikanisering", "globalisering", "multinationale onderneming", "argumenteren"],
      "Een argument voor en tegen de stelling geven dat de culturele diffusie van Nutella amerikanisering is."),
 }},
"De Passport Power Index": {
 "labels": {"b3": "bron 3: de Passport Power Index",
            "b4": "bron 4: de Passport Power van de Verenigde Arabische Emiraten",
            "b5": "bron 5: positie op de Passport Power Index van vier landen (2006 - 2025)"},
 "desc": {"b3": "Wereldkaart 'Passport Power Index per land (2024)'. Legenda: aantal landen dat toegankelijk is met een "
                "paspoort uit dit land, met de positie op de Passport Power Index ranglijst: 181 - 195 landen (1 t/m "
                "10), 165 - 180 (11 t/m 20), 150 - 164 (21 t/m 30), 130 - 149 (31 t/m 40), 100 - 129 (41 t/m 50), "
                "85 - 99 (51 t/m 60), 70 - 84 (61 t/m 70), 60 - 69 (71 t/m 80), 50 - 59 (81 t/m 90), minder dan 50 "
                "landen (lager dan positie 90), geen gegevens. Noord-Amerika, Europa, Australië en een deel van "
                "Zuid-Amerika scoren hoog; veel landen in Afrika en Azië laag.",
          "b4": "Lijngrafiek van de positie op de ranglijst van de Verenigde Arabische Emiraten van 2011 tot 2025: 65 "
                "(2011), 64, 56, 55, 42, 38, 38, 21 (2018), 15, 18, 16, 15, 15, 9 en 8 (2025).",
          "b5": "Lijngrafiek van de positie (1 tot 120) van vier landen a, b, c en d van 2006 tot 2025. Lijn a staat "
                "steeds rond positie 1-5; lijn b daalt van ongeveer 25 naar ongeveer 45; lijn c stijgt van ongeveer 80 "
                "naar ongeveer 60; lijn d daalt van ongeveer 85 naar ongeveer 115 en eindigt rond 100."},
 "q": {
  5: ([W], ["politieke globalisering", "centrum-periferie", "mondiaal schaalniveau", "kaart lezen", "verdragen"],
      "Aangeven hoe politieke globalisering paspoorttoegang vergroot en dat de index een centrum-periferieverhouding toont."),
  6: ([W], ["migratiesaldo", "verband", "kaart vergelijken", "Zuid-Amerika", "atlaskaart"],
      "Het verband tussen migratiesaldo en positie op de Passport Power Index en het werelddeel met uitzonderingen geven."),
  7: ([W], ["fossiele brandstoffen", "welvaart", "internationale relaties", "redenering"],
      "Beredeneren waarom fossiele brandstoffen de Verenigde Arabische Emiraten op de Passport Power Index lieten stijgen."),
  8: ([W], ["grafiek lezen", "ontwikkeling landen", "politieke instabiliteit", "Passport Power Index"],
      "Afghanistan, China, Duitsland en Venezuela koppelen aan de juiste lijn in de grafiek."),
 },
 "kaarten": [("mig", [6])]},
"Vulkanisme op Java, Indonesië": {
 "labels": {"b6": "bron 6: het Bromo-Tengger Semeru National Park",
            "b7": "bron 7: satellietbeeld van het Bromo-Tengger-Semeru National Park"},
 "desc": {"b6": "Foto 'Nieuwe vulkanen in de Tenggercaldera met op de achtergrond de Semeru': de rokende Bromo en andere "
                "kegels in een vlakte, met de hoge Semeru op de achtergrond.",
          "b7": "Satellietbeeld (met noordpijl en schaal 0 - 300 - 600 m) met de Tenggercaldera, de Bromo, de vlakte met "
                "sedimenten en, zuidelijker, de Semeru. Kaartje 'Ligging satellietbeeld op Java, Indonesië' met "
                "Javazee, Indische Oceaan, Jakarta, Bandung, Soerabaja, Bali, Bromo (2.581 m) en Semeru (3.676 m). "
                "Legenda hoogte in meters: 0 - 200, 200 - 500, 500 - 1.000, 1.000 - 2.000, 2.000 - 3.000, hoger dan "
                "3.000."},
 "q": {
  9: ([A], ["kijkrichting", "satellietbeeld", "foto en kaart vergelijken", "noordpijl"],
      "Met de foto en het satellietbeeld bepalen in welke kijkrichting de foto van de caldera gemaakt is."),
  10: ([A], ["subductie", "convergente plaatgrens", "vulkanisme", "tektonische platen", "magma"],
       "In twee stappen het ontstaan van de vulkanische zone op Java beschrijven met de namen van de platen."),
  11: ([A], ["caldera", "verwering", "erosie", "sedimentatie", "exogene processen"],
       "In twee stappen beschrijven hoe in de caldera een dikke laag sedimenten is ontstaan."),
  12: ([A], ["boreale zone", "naaldbos", "hoogteligging", "temperatuurafname", "landschapszones"],
       "De landschapszone met naaldbossen noemen en uitleggen waarom op de Semeru toch naaldbomen groeien."),
  13: ([A], ["aardverschuiving", "massabeweging", "hellingshoek", "neerslag", "aardbevingen"],
       "Twee andere oorzaken geven waardoor op de hellingen van de Semeru vaak aardverschuivingen ontstaan."),
 },
 "kaarten": [("pt", [10])]},
"Just digg it!": {
 "labels": {"b8": "bron 8: water bunds in het zuiden van Kenia",
            "b9": "bron 9: foto’s van vier jaren na het graven van water bunds bij het Kuku Group Ranch project",
            "b10": "bron 10: klimaatdiagram van een plaats vlak bij het Kuku Group Ranch-project"},
 "desc": {"b8": "Foto 'Het graven van water bunds': een man graaft met een houweel halvemaanvormige kuilen in een droge, "
                "rode bodem met verspreide bomen.",
          "b9": "Vier luchtfoto's van hetzelfde terrein in juni 2018, juni 2019, juni 2020 en juni 2022: de kale rode "
                "bodem met halvemaanvormige water bunds raakt steeds meer begroeid.",
          "b10": "Klimaatdiagram met neerslag in mm (staven) en temperatuur in °C (lijn). De temperatuur ligt het hele "
                 "jaar rond 20-23 °C. De neerslag heeft twee pieken: in maart-mei (hoogste in april, ongeveer 400 mm) en "
                 "in november-december (ongeveer 240 mm); in juni-september valt weinig neerslag (ongeveer 50-80 mm)."},
 "q": {
  14: ([A], ["verwoestijning", "overbeweiding", "landdegradatie", "bodemerosie", "redenering in stappen"],
       "In drie stappen beschrijven hoe het bodemgebruik in Kenia en Tanzania tot verwoestijning kan leiden."),
  15: ([A], ["vegetatie", "verdamping", "CO₂-opslag", "klimaatverandering", "schaalniveaus"],
       "Aangeven hoe vegetatie op lokaal en op mondiaal schaalniveau voor verkoeling kan zorgen."),
  16: ([A], ["water bunds", "infiltratie", "bodemvocht", "oppervlakkige afstroming", "landdegradatie tegengaan"],
       "Twee oorzaken geven waardoor de vegetatie in de water bunds beter groeit."),
  17: ([A], ["ITCZ", "neerslagpieken", "klimaatdiagram lezen", "zenitstand", "evenaar"],
       "In twee stappen het ontstaan van de twee jaarlijkse neerslagpieken in het zuiden van Kenia beschrijven."),
 },
 "kaarten": [("afb", [14]), ("lw", [17])]},
"Nationale parken in Brazilië": {
 "labels": {"b11": "bron 11: nationale parken in Brazilië",
            "b12": "bron 12: foto’s genomen in drie nationale parken in Brazilië",
            "b13": "bron 13: Zuid-Amerika, temperatuur en neerslag",
            "b14": "bron 14: jaartal eerste aangewezen nationale park per deelstaat"},
 "desc": {"b11": "Kaart 'Nationale parken in Brazilië' met de nationale parken (groen) en drie parken met een cijfer: "
                 "1 in het westen, 2 aan de oostkust en 3 (Tijuca, bij Rio de Janeiro); in het noorden Montanhas de "
                 "Tumucumaque. Schaal 0 - 400 - 800 km.",
          "b12": "Drie foto's: foto a: een wandelaar op een rots boven een stad aan zee met beboste heuvels; foto b: een "
                 "tafelberg en rotsen in een droog, open landschap met struiken; foto c: een brede rivier in een dicht "
                 "tropisch regenwoud gezien vanaf een uitkijkpunt.",
          "b13": "Twee kaarten van Zuid-Amerika, 'in januari' en 'in juli', met de neerslag in mm (minder dan 25, 25 - "
                 "50, 50 - 100, 100 - 200, 200 - 300, 300 of meer) en isothermen (10 °C tot 25 °C), de evenaar en de "
                 "Steenbokskeerkring, en plaatsen als Caracas, Bogotá, Paramaribo, Manaus, Belém, Recife, Salvador, "
                 "Brasília, Rio de Janeiro, Asunción, Porto Alegre, Buenos Aires, Santiago, La Paz en Lima. In januari "
                 "valt in het binnenland van Brazilië veel neerslag; in juli ligt de natste zone ten noorden van de "
                 "evenaar en is het midden en zuiden van Brazilië droger.",
          "b14": "Kaart van Brazilië met per deelstaat het jaartal waarin het eerste nationale park is aangewezen (van "
                 "1937 in het zuidoosten tot na 2000 in het westen). Schaal 0 - 375 - 550 km."},
 "q": {
  18: ([G], ["nationale parken", "kaart en foto koppelen", "landschap", "Brazilië"],
       "Met de kaart van de nationale parken bepalen welke foto bij cijfer 2 hoort."),
  19: ([G, A], ["klimaatverschillen", "breedteligging", "ITCZ", "neerslag", "temperatuur"],
       "Twee klimaatverschillen tussen Montanhas de Tumucumaque en Tijuca en de oorzaak daarvan geven."),
  20: ([G], ["economisch kerngebied", "Amazonegebied", "kaart vergelijken", "ontsluiting", "bevolkingsdichtheid"],
       "Twee verschillen tussen nationale parken in het kerngebied en in het Amazonegebied geven, met een reden."),
  21: ([G], ["beeldvorming", "stereotiep beeld", "dimensie natuur", "Brazilië", "redenering"],
       "Beredeneren hoe de overheid met nationale parken het stereotiepe natuurbeeld van Brazilië kan beïnvloeden."),
  22: ([G], ["exploitatie", "particuliere bedrijven", "toerisme", "schaalniveau", "grensoverschrijdende samenwerking"],
       "Een voordeel van particuliere exploitatie en de reden voor samenwerking op een hoger schaalniveau geven."),
  23: ([G], ["good governance", "corruptie", "natuurbescherming", "exploitatie", "redenering"],
       "Beredeneren waarom good governance belangrijk is bij het verkopen van exploitatierechten van nationale parken."),
  24: ([G], ["inheemse gemeenschappen", "duurzaam beheer", "lokale kennis", "nationale parken"],
       "Aangeven waarom inheemse gemeenschappen een waardevolle rol kunnen spelen in het beheer van nationale parken."),
  25: ([G], ["bereikbaarheid", "ontbossing", "wegenaanleg", "Amazonegebied", "redenering"],
       "Beredeneren waarom betere bereikbaarheid van nationale parken ook de natuur buiten de parken onder druk zet."),
 },
 "links": {23: ["b11"], 25: ["b11"]},
 "kaarten": [("br", [18])]},
"De Overijsselse Vecht": {
 "labels": {"b15": "bron 15: de Overijsselse Vecht",
            "b16": "bron 16: beheergebied Waterschap Drents-Overijsselse Delta"},
 "desc": {"b15": "Kaart 'Stroomgebied van de Vecht' met het stroomgebied (grijs) en het stroomstelsel (blauw) in Nederland "
                 "en Duitsland, met Zwolle, Zwarte Water, Ommen, Hardenberg, Almelo, Emmen, Nordhorn, Bad Bentheim, "
                 "Enschede, Gronau, de IJssel en het Twentekanaal. Schaal 0 - 6 - 12 km.",
          "b16": "Kaart van het beheergebied van het Waterschap Drents-Overijsselse Delta (groen) met de gemeentegrenzen "
                 "en provinciegrenzen, van Assen en Midden-Drenthe in het noorden tot Deventer in het zuiden, met o.a. "
                 "Kampen, Zwolle, Dalfsen, Ommen, Meppel en Raalte; inzetkaartje met de ligging in Nederland."},
 "q": {
  26: ([L], ["verval", "waterscheiding", "stroomstelsel", "kanalisatie", "hoogtekaart lezen"],
       "Van drie uitspraken over de Vecht (verval, waterscheiding, stroomstelsel) aangeven of ze juist zijn."),
  27: ([L], ["IJsselmeerpeil", "zoetwatervoorraad", "zeespiegelstijging", "afwatering", "Vecht"],
       "Aangeven waarom het IJsselmeerpeil verhoogd is en waardoor dat het waterpeil in de Vecht verhoogt."),
  28: ([L], ["vasthouden en bergen", "stroomgebied", "piekafvoer", "overstromingsrisico", "oorzaak-gevolgrelatie"],
       "Uitleggen hoe maatregelen stroomopwaarts het overstromingsrisico tussen Zwolle en Ommen beperken."),
  29: ([L], ["waterschap", "Rijkswaterstaat", "schaalniveaus", "stroomgebied", "integraal waterbeheer"],
       "Aangeven waarom Rijkswaterstaat invloed moet hebben en waarom het waterschap op een ander schaalniveau samenwerkt."),
 },
 "links": {28: ["b15"]},
 "kaarten": [("hb", [26]), ("mn", [29])]},
"Leefbaarheidsverschillen in Nederland": {
 "labels": {"b17": "bron 17: stedelijkheid",
            "b18": "bron 18: leefbaarheid"},
 "desc": {"b17": "Kaart van Nederland 'Gemiddelde omgevingsadressendichtheid* per gemeente (adressen per km², 1 januari "
                 "2021)'. Legenda: zeer sterk stedelijk (2500 of meer), sterk stedelijk (1500-2500), matig stedelijk "
                 "(1000-1500), weinig stedelijk (500-1000), niet stedelijk (minder dan 500). *Onder "
                 "omgevingsadressendichtheid verstaat het CBS het aantal adressen binnen een cirkel met een straal van "
                 "een kilometer rondom een adres, gedeeld door de oppervlakte van de cirkel.",
          "b18": "Kaart 'Leefbaarheid, afwijking ten opzichte van het Nederlands gemiddelde' per gemeente (2022), met "
                 "Velsen, Schiedam en Tiel aangegeven. Legenda: groot negatief, negatief, weinig negatief, gemiddeld, "
                 "weinig positief, positief, groot positief. Schaal 0 - 30 - 60 km."},
 "q": {
  30: ([L], ["stedelijkheid", "leefbaarheid", "voorzieningenniveau", "kaart vergelijken", "schaalniveau"],
       "Aangeven hoe stedelijkheid de leefbaarheid positief beïnvloedt en waarom de kaarten toch geen duidelijk verband tonen."),
  31: ([L], ["drempelwaarde", "voorzieningenniveau", "autogebruik", "reikwijdte", "landelijk gebied"],
       "Met het begrip drempelwaarde beredeneren waarom toenemend autogebruik het voorzieningenniveau op het platteland verlaagde."),
  32: ([L], ["overlast", "onveiligheid", "zware industrie", "werkgelegenheid", "atlaskaart"],
       "De oorzaak van overlast in Velsen, Tiel en Schiedam en een positief effect van die oorzaak geven."),
  33: ([L], ["leefbaarheid", "sociale cohesie", "Waddeneilanden", "voorzieningenniveau", "fysieke omgeving"],
       "Voor de Waddeneilanden een niet-bijdragende factor, een reden voor hoge sociale cohesie en een andere factor geven."),
 },
 "kaarten": [("mn", [32])]},
}
