# Annotaties (STAP 1B, 3-4) voor HAVO-AK-24-I-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/HAVO-AK-24-I-O.pdf havo-aardrijkskunde-2024-i \
#       --renum 21:2:16 --renum 22:3:17 --tail 29@753 --tail 14@428
#   python3 tools/ak_emit.py output/havo-aardrijkskunde-2024-i tools/annotations/havo-aardrijkskunde-2024-i.py
SOURCE = "HAVO Aardrijkskunde 2024-I"
KPDF = "pdfs/HAVO-AK-24-I-K.pdf"

W = "Samenhangen en verschillen in de wereld"
A = "Samenhangen en verschillen op aarde"
G = "Gebiedskenmerken"
L = "Nationale en regionale vraagstukken"

# page = 0-based index in the -K.pdf; rotate=90: map printed sideways on the sheet
KAARTEN = {
    "la": dict(page=11, slug="aarde-landschap", title="Aarde Landschap",
               desc="Aarde Landschap (Alcarta 2e editie, kaartblad 232B), schaal 1: 90.000.000. Wereldkaart van de "
                    "landschapszones en vegetatietypen (o.a. tropisch regenwoud, vochtige en droge savanne, woestijn, "
                    "steppe, gematigd bos, taiga, toendra en ijs). De kaart toont o.a. de landschapszones direct ten "
                    "zuiden van de Sahara, waar de karitébomen groeien."),
    "we": dict(page=2, slug="wereld", title="Wereld",
               desc="Wereld (Grote Bosatlas 56e editie, kaartblad 218/219), schaal 1: 75.000.000. Staatkundige "
                    "wereldkaart met landen, hoofdsteden, grote steden, oceanen en zeestraten. De kaart toont o.a. de "
                    "scheepvaartroutes en smalle doorgangen tussen Oost-Azië, Europa en Noord-Amerika (Suezkanaal, "
                    "Straat Malakka, Bab al Mandab, Straat van Gibraltar, Het Kanaal en Panamakanaal)."),
    "ma": dict(page=6, slug="midden-amerika", title="Midden-Amerika",
               desc="Midden-Amerika (Grote Bosatlas 56e editie, kaartblad 196/197), schaal 1: 17.500.000, met een "
                    "inzetkaart van de Kleine Antillen (schaal 1: 19.000.000). Natuurkundige overzichtskaart met hoogte- "
                    "en dieptekleuren, gebergten, rivieren, plaatsen en grenzen. De kaart toont o.a. de ligging van "
                    "Havana, Kralendijk, Managua en Mexico-Stad, de bergen van de Dominicaanse Republiek en het eiland "
                    "Saba."),
    "ld": dict(page=13, slug="aarde-luchtdruk-en-wind", title="Aarde Luchtdruk en wind",
               desc="Aarde Luchtdruk en wind (Alcarta 2e editie, kaartblad 228/229), schaal 1: 180.000.000. Vier "
                    "wereldkaarten van de luchtdruk en de overheersende winden in januari, maart, juli en september (hoge- "
                    "en lagedrukgebieden, isobaren, windrichting en windkracht, ligging van de ITCZ), met "
                    "luchtdrukdiagrammen en een schema van de algemene luchtcirculatie. De kaarten tonen o.a. de "
                    "noordoostpassaat boven het Caribisch gebied en de verschuiving van de ITCZ boven Zuid-Amerika."),
    "pt": dict(page=10, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 2e editie, kaartblad 220A), schaal 1: 90.000.000. Wereldkaart met de "
                    "lithosfeerplaten, plaatgrenzen (oceanische rug, subductie, transformbreuk), bewegingsrichting van de "
                    "platen, hotspots, aardbevingen en vulkanen. De kaart toont o.a. de Caribische plaat met de "
                    "subductiezone bij de Kleine Antillen, en de hotspots midden op de Pacifische plaat."),
    "kz": dict(page=12, slug="aarde-klimaatgebieden-en-zeestromen", title="Aarde Klimaatgebieden en zeestromen",
               desc="Aarde Klimaatgebieden en zeestromen (Alcarta 2e editie, kaartblad 224/225), schaal 1: 90.000.000. "
                    "Wereldkaart met de klimaatgebieden volgens Köppen (A-, B-, C-, D- en E-klimaten met subtypen) en de "
                    "warme en koude zeestromen. De kaart toont o.a. het tropische klimaat van Frans-Polynesië en de koude "
                    "zeestromen langs de westkust van Afrika en Zuid-Amerika."),
    "br": dict(page=7, slug="brazilie", title="Brazilië",
               desc="Brazilië (Grote Bosatlas 56e editie, kaartblad 210), schaal 1: 20.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen en grenzen van de deelstaten. De "
                    "kaart toont o.a. de Pantanal als laaggelegen vlakte omgeven door hooglanden, en de ligging van de "
                    "dunbevolkte deelstaat Roraima aan de grens met Venezuela."),
    "mn": dict(page=9, slug="midden-nederland", title="Midden-Nederland",
               desc="Midden-Nederland (Grote Bosatlas 56e editie, kaartblad 20/21), schaal 1: 700.000. Topografische kaart "
                    "met bodemgebruik (o.a. akkerbouw, grasland, bebouwing), rivieren, wegen, spoorwegen en plaatsen. De "
                    "kaart toont o.a. de Noordoostpolder met Emmeloord, het overheersend agrarische bodemgebruik en het "
                    "ontbreken van een spoorlijn."),
    "hb": dict(page=14, rotate=90, slug="nederland-actueel-hoogtebestand", title="Nederland Actueel hoogtebestand",
               desc="Nederland Actueel hoogtebestand (Grote Bosatlas 56e editie, kaartblad 15), schaal 1: 1.200.000. "
                    "Hoogtekaart van Nederland in kleuren van ruim 6 meter onder tot ruim 300 meter boven NAP. De kaart "
                    "toont o.a. het grote laaggelegen gebied (diepe polders) achter de dijk bij Nieuwerkerk aan den "
                    "IJssel, tussen Rotterdam en Gouda."),
}

EX = {
"De productieketen van sheaboter": {
 "labels": {"b1": "bron 1: sheaboter",
            "b2": "bron 2: de productieketen van sheaboter"},
 "desc": {"b1": "Negen foto's van karitébomen, kariténoten, sheaboter en de traditionele verwerking van de noten door "
                "vrouwen in een dorp.",
          "b2": "Kaart 'De productieketen van kariténoot naar sheaboter' van West-Afrika. Legenda: gebied waar de "
                "karitébomen groeien (strook direct ten zuiden van de Sahara), binnen Afrika, buiten Afrika, kariténoten, "
                "sheaboter, distributie. De keten: notenverzamelaars (10% eigen gebruik, 90% naar handelaren), "
                "handmatige verwerking in de dorpen, handelaren, machinale verwerking binnen en buiten Afrika (45% "
                "en 45%), raffinage (zuivering), scheiden naar vetgehalte, en daarna 90% naar voedselproducten en 10% "
                "naar cosmetische producten voor gebruikers buiten Afrika."},
 "kaarten": [("la", [1])],
 "q": {
  1: ([A], ["landschapszones", "tropische zone", "semi-aride zone", "savanne", "kaart lezen"],
      "De twee landschapszones noemen waarin karitébomen groeien."),
  2: ([W], ["dimensies", "bevolkingsgroei", "welvaart", "afzetmarkt", "plantaardige vetten"],
      "Vanuit de demografische en de economische dimensie een reden geven voor de toenemende vraag naar plantaardige vetten."),
  3: ([W], ["productieketen", "centrum-periferie", "ruilvoetverslechtering", "grondstoffen", "verwerking"],
      "Uitleggen waarom de productieketen van sheaboter een traditionele centrum-periferieverhouding laat zien en een maatregel tegen ruilvoetverslechtering geven."),
  4: ([W], ["productieketen", "schaalvergroting", "duurzaamheid", "palmolie", "redenering"],
      "Beredeneren waarom sheaboter palmolie waarschijnlijk niet zal verdringen als belangrijkste plantaardige vet."),
 }},
"De blokkade van het Suezkanaal": {
 "labels": {"b3": "bron 3: de blokkade van het Suezkanaal in 2021",
            "b4": "bron 4: koloniën in 1914"},
 "desc": {"b3": "Kaart 'Het schip Ever Given blokkeert het Suezkanaal': satellietbeeld van het Suezkanaal tussen de "
                "Middellandse Zee en de Golf van Suez, met de locatie van de blokkade door de Ever Given, een uitvergrote "
                "foto van het vastgelopen schip en een kaartje met de ligging van het kaartfragment.",
          "b4": "Wereldkaart van de koloniën en invloedssferen in 1914, met per koloniale mogendheid een kleur en een "
                "legenda met de afhankelijke gebieden en invloedssferen. De Britse koloniën liggen vooral rond de "
                "Indische Oceaan."},
 "kaarten": [("we", [6, 7])],
 "q": {
  5: ([W], ["kolonialisme", "industrialisatie", "grondstoffen", "afzetmarkt", "redenering"],
      "Beredeneren waarom controle over het Suezkanaal voor Groot-Brittannië van groot belang was gezien de economische ontwikkeling."),
  6: ([W], ["tijdruimtecompressie", "transporttechnologie", "containers", "scheepvaartroutes"],
      "Uitleggen hoe de aanleg van het Suezkanaal en het gebruik van containers tot tijdruimtecompressie hebben geleid."),
  7: ([W], ["zeestraten", "scheepvaartroutes", "wereldhandel", "kaart lezen", "Panamakanaal"],
      "Twee andere smalle doorgangen op de route China-Rotterdam en de doorgang op de route China-oostkust VS noemen."),
  8: ([W], ["de-industrialisatie", "reshoring", "kwetsbaarheid handelsroutes", "outsourcing", "redenering"],
      "Beredeneren waarom de blokkade van het Suezkanaal de de-industrialisatie in West-Europa kan vertragen."),
 }},
"De fysische geografie van Midden-Amerika": {
 "labels": {"b5": "bron 5: klimaatgrafieken van vier plaatsen in Midden-Amerika",
            "b6": "bron 6: klimaten (volgens Köppen) in Midden-Amerika",
            "b7": "bron 7: tektoniek en vulkanisme in Midden-Amerika",
            "b8": "bron 8: dwarsdoorsnedes op vier plaatsen langs de Caribische plaat"},
 "desc": {"b5": "Vier klimaatgrafieken a tot en met d met de maandelijkse neerslag (mm, staafjes) en temperatuur (°C, "
                "lijn). a: warm (ongeveer 27 °C), droog van november tot april en nat van mei tot oktober; b: iets "
                "koeler (ongeveer 17-20 °C), regenseizoen in de zomer; c: 22-28 °C, het hele jaar neerslag met een "
                "maximum in juni en september-oktober; d: het hele jaar ongeveer 28 °C met weinig neerslag.",
          "b6": "Kaart van Midden-Amerika en het Caribisch gebied (gedraaid afgedrukt) met de klimaten volgens Köppen. "
                "Legenda: Af, Aw, BW, BS, Cs, Cw, Cf, D, E. Op de kaart staan o.a. Havana, Kralendijk, Managua, "
                "Mexico-Stad, de Dominicaanse Republiek en Saba.",
          "b7": "Kaart van Midden-Amerika en het Caribisch gebied (gedraaid afgedrukt) met de tektonische platen "
                "(Noord-Amerikaanse plaat, Caribische plaat, Cocosplaat, Zuid-Amerikaanse plaat, Noord-Andesplaat, "
                "Pacifische plaat, Riveraplaat), typen plaatgrenzen met bewegingsrichting, vulkanen (actief na 1900), "
                "aardbevingen sinds 1900 naar magnitude en de aardbevingsdichtheid."},
 "text": {"b8": "bron 8\nDwarsdoorsnedes op vier plaatsen langs de Caribische plaat\nVier dwarsdoorsneden a tot en met d "
                "met op de horizontale as de afstand in km vanaf de plaatgrens en op de verticale as de diepte (0 tot "
                "-300 km), met de haarden van aardbevingen (naar schaal van Richter), actieve vulkanen en de plaatgrens. "
                "In a en b liggen de aardbevingshaarden schuin aflopend tot 200-300 km diepte; in c en d liggen ze "
                "verspreid en ondiep.\nLegenda: actieve vulkaan, plaatgrens, aardbevingen naar schaal van Richter"},
 "kaarten": [("ma", [9, 10, 11]), ("ld", [10]), ("pt", [11])],
 "q": {
  9: ([A], ["klimaatgrafiek lezen", "Köppen", "klimaatkenmerken", "kaart lezen"],
      "Vier plaatsen in Midden-Amerika koppelen aan de juiste klimaatgrafiek."),
  10: ([A], ["passaat", "stuwingsregen", "regenschaduw", "reliëf", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom het klimaat in het noorden van de Dominicaanse Republiek verschilt van dat in het zuiden."),
  11: ([A], ["subductie", "convergente plaatgrens", "stratovulkaan", "magma", "tektonische platen"],
       "In drie stappen beschrijven hoe Mount Scenery op Saba is ontstaan."),
  12: ([A], ["plaatgrenzen", "dwarsdoorsnede lezen", "subductie", "transforme plaatgrens", "aardbevingshaarden"],
       "De dwarsdoorsneden kiezen die horen bij de plaatgrens Cocosplaat-Caribische plaat en Noord-Amerikaanse plaat-Caribische plaat."),
 }},
"De vorming van een atol": {
 "labels": {"b9": "bron 9: de Genootschapseilanden",
            "b10": "bron 10: het ontstaan van een atol",
            "b11": "bron 11: de spreiding van koraalriffen"},
 "desc": {"b9": "Kaartje van de Genootschapseilanden in de zuidelijke Stille Oceaan met foto's van de eilanden Tupai "
                "(atol), Mehetia (vulkaankegel), Bora Bora (eiland met koraalrif) en Tahiti (groot vulkanisch eiland), "
                "en een kaartje met de ligging ten westen van Peru.",
          "b10": "Schematische tekening in vier stappen: Magma komt omhoog (vulkaan, gesteente a); Het eiland zinkt in en "
                 "erodeert. Aan de rand ontstaat een koraalrif; Het eiland wordt nog lager. Het koraal vormt een "
                 "barrièrerif (gesteente b); Het eiland duikt onder. Een atol blijft over.",
          "b11": "Wereldkaart met de spreiding van koraalriffen. Legenda type koraalrif: atol, overig koraalrif. De "
                 "koraalriffen liggen vooral in de tropische zeeën, met veel atollen in de Stille en Indische Oceaan en "
                 "vrijwel geen koraalriffen voor de westkust van Afrika en Zuid-Amerika."},
 "kaarten": [("pt", [13]), ("kz", [15, 16])],
 "q": {
  13: ([A], ["hotspot", "vulkanisme", "vulkanische eilanden", "plaatbeweging"],
       "De oorzaak van het vulkanisme op de Genootschapseilanden en het jongste eiland noemen."),
  14: ([A], ["gesteentekringloop", "basalt", "stollingsgesteente", "kalksteen", "sedimentgesteente"],
       "Een tabel invullen met de naam en hoofdgroep van gesteente a en de hoofdgroep van gesteente b."),
  15: ([A], ["chemische verwering", "tropisch klimaat", "temperatuur", "neerslag", "oorzaak-gevolgrelatie"],
       "Met twee klimaatkenmerken uitleggen welke vorm van verwering op de Genootschapseilanden overheerst."),
  16: ([A], ["koude zeestromen", "koraalriffen", "zeewatertemperatuur", "kaart vergelijken"],
       "Twee oorzaken geven waarom er voor de westkust van Afrika en Zuid-Amerika nauwelijks koraalriffen zijn."),
 }},
"De Pantanal": {
 "labels": {"b12": "bron 12: de Pantanal"},
 "desc": {"b12": "Luchtfoto van de Pantanal: een vlak, groen moerasgebied met veel meren en plassen."},
 "kaarten": [("br", [17]), ("ld", [18])],
 "q": {
  17: ([G, A], ["Pantanal", "reliëf", "moerasgebied", "afwatering", "oorzaak-gevolgrelatie"],
       "Uitleggen hoe het reliëf in het zuidwesten van Brazilië bepalend is voor het ontstaan van de Pantanal."),
  18: ([G, A], ["ITCZ", "hogedrukgebied", "droge periode", "neerslag", "Pantanal"],
       "De periode met weinig neerslag in de Pantanal kiezen en verklaren met de verschuiving van de ITCZ."),
  19: ([G], ["landroof", "landgrabbing", "plantagelandbouw", "grondbezit"],
       "Het begrip geven voor het gedwongen afstaan van land door lokale boeren."),
  20: ([G], ["biodiversiteit", "monocultuur", "plantagelandbouw", "oorzaak-gevolgrelatie"],
       "Uitleggen welk effect plantagelandbouw heeft op de biodiversiteit."),
  21: ([G], ["plantagelandbouw", "overstromingen", "bosbranden", "waterhuishouding", "oorzaak-gevolgrelatie"],
       "Uitleggen hoe plantagelandbouw rond de Pantanal de kans op overstromingen of bosbranden vergroot."),
 }},
"Bevolkingsgroei en verstedelijking in Brazil": {
 "labels": {"b13": "bron 13: de opkomst van middelgrote steden in Brazilië",
            "b14": "bron 14: bevolkingsgroei per deelstaat en van steden met meer dan 250.000 inwoners in Brazilië (2020)"},
 "desc": {"b13": "Drie kaartjes van Brazilië met de belangrijkste migratiestromen naar de steden in periode 1 (1940 - 1970), "
                 "periode 2 (1970 - 1990) en periode 3 (vanaf 1990).",
          "b14": "Kaart van Brazilië met de bevolkingsgroei (%) per jaar per deelstaat (0 - 1, 1 - 1,5, 1,5 - 2, 2 - 2,5, "
                 "2,5 - 3, meer dan 3) en de groei per jaar van steden met meer dan 250.000 inwoners (0 - 1, 1 - 1,5, "
                 "1,5 - 2, 2 - 2,5, 2,5 - 3, meer dan 3). De deelstaat Roraima (Boa Vista) heeft de grootste groei; "
                 "veel kuststeden groeien minder hard dan hun deelstaat."},
 "kaarten": [("br", [23])],
 "q": {
  22: ([G], ["verstedelijkingsgraad", "bevolkingsgroei", "kaart lezen", "economisch kerngebied", "Amazonegebied"],
       "Bij drie uitspraken over verstedelijking en bevolkingsgroei in Brazilië aangeven of ze juist of onjuist zijn."),
  23: ([G], ["relatieve bevolkingsgroei", "geboortecijfer", "migratiesaldo", "bevolkingsdichtheid", "vluchtelingen"],
       "Drie oorzaken geven van de grote relatieve bevolkingsgroei in de deelstaat Roraima."),
  24: ([G], ["selectieve migratie", "stedelijke voorzieningen", "leeftijdsopbouw", "inkomen", "redenering"],
       "Met een demografisch en een economisch kenmerk van migranten beredeneren welke voorzieningen in de stad nodig zijn."),
  25: ([G], ["suburbanisatie", "urbanisatie", "kuststeden", "kaart lezen"],
       "Met een kaart aantonen dat de meeste kuststeden in Brazilië nu met suburbanisatie te maken hebben."),
 }},
"Komt de Lelylijn naar Emmeloord?": {
 "labels": {"b15": "bron 15: landaanwinning vanaf 1300",
            "b16": "bron 16: Emmeloord in de Noordoostpolder",
            "b17": "bron 17: foto's van vier wijken in Emmeloord",
            "b18": "bron 18: de Lelylijn"},
 "text": {"b16": "bron 16 (in de PDF staat bij deze bron \"bron 2\")\nEmmeloord in de Noordoostpolder\nDe "
                 "Noordoostpolder is een van de zes gemeenten in de provincie Flevoland en wat betreft oppervlakte een "
                 "van de grootste gemeenten van Nederland. Er wonen 50.000 mensen, van wie ruim de helft in de centrale "
                 "plaats Emmeloord.\nBouwjaar bebouwing in Emmeloord",
          "b17": "bron 17 (in de PDF staat bij deze bron \"bron 3\")\nFoto’s van vier wijken in Emmeloord"},
 "desc": {"b15": "Kaart van Nederland met de landaanwinning vanaf 1300, met per eeuw een kleur (14e en 15e eeuw tot en "
                 "met 20e eeuw) en de namen en jaartallen van de grote droogmakerijen en IJsselmeerpolders, waaronder de "
                 "Noordoostpolder.",
          "b16": "Kaart 'Bouwjaar bebouwing in Emmeloord' met de bebouwing gekleurd naar bouwjaar (0 - 1900, 1900 - 1920, "
                 "1920 - 1945, 1945 - 1965, 1965 - 1975, 1975 - 1978, 1978 - 1982, 1982 - 1990, 1990 - 2000, "
                 "2000 - 2005, 2006 - 2014, 2015 - 2020), met vier wijken aangegeven met de letters a tot en met d.",
          "b17": "Vier foto's (1 tot en met 4) van straten met woningen in vier wijken van Emmeloord, uit verschillende "
                 "bouwperioden.",
          "b18": "Kaart 'Mogelijke route Lelylijn' van Nederland en omgeving met bestaande treinverbindingen, internationale "
                 "treinverbindingen en treinverbindingen in overweging (de Lelylijn van de Randstad via Lelystad en "
                 "Emmeloord naar Groningen, en verder naar Bremen en Hamburg)."},
 "kaarten": [("mn", [27])],
 "q": {
  26: ([L], ["kaartlegenda", "bouwjaar", "inpoldering", "kaart lezen"],
       "Uitleggen waarom de standaard legenda van de bouwjaarkaart voor Emmeloord minder geschikt is."),
  27: ([L], ["inpoldering", "bodemgebruik", "landbouw", "bereikbaarheid", "spoorverbinding"],
       "Beredeneren waarom aansluiting op het spoor vanwege het landgebruik in de Noordoostpolder niet nodig werd gevonden."),
  28: ([L], ["wijkprofiel", "bouwperiode", "woningkenmerken", "kaart en foto vergelijken"],
       "Vier wijken in Emmeloord koppelen aan de juiste foto."),
  29: ([L], ["schaalniveaus", "ontgroening", "regionale ongelijkheid", "bereikbaarheid", "broeikasgassen"],
       "Een tabel invullen over vraagstukken op verschillende schaalniveaus waaraan de Lelylijn kan bijdragen."),
 }},
"Waterveiligheid in Nederland": {
 "labels": {"b19": "bron 19: de Watersnoodramp van 1953",
            "b20": "bron 20: het schip de Twee Gebroeders voorkomt een catastrofe bij Nieuwerkerk aan den IJssel"},
 "desc": {"b19": "Kaart 'Overstroomd gebied tijdens de Watersnoodramp in 1953' van Zuidwest-Nederland met het overstroomde "
                 "gebied (gearceerd), de Noordzee, de zeearmen en rivieren (Haringvliet, Grevelingen, Oosterschelde, "
                 "Westerschelde, Lek, Waal, Maas) en de plaatsen Nieuwerkerk aan den IJssel, Rotterdam, Dordrecht, "
                 "Middelburg, Bergen op Zoom en Antwerpen.",
          "b20": "Zwart-witfoto van het schip de Twee Gebroeders dat in het gat in de dijk is gevaren."},
 "kaarten": [("hb", [31])],
 "q": {
  30: ([L], ["springtij", "noordwesterstorm", "piekafvoer", "overstromingsrisico", "opstuwing"],
       "Beschrijven waardoor de combinatie van springtij, noordwesterstorm en hoge piekafvoer tot grote overstromingsdreiging leidt."),
  31: ([L], ["dijkdoorbraak", "laaggelegen polders", "dijkring", "hoogtekaart lezen"],
       "Uitleggen waarom een dijkdoorbraak bij Nieuwerkerk aan den IJssel veel meer slachtoffers zou hebben gemaakt."),
  32: ([L], ["waterbeleid", "Ruimte voor de Rivier", "hoogwater 1995", "rivierengebied", "Deltawerken"],
       "Aangeven waardoor in 1995 het denken over waterveiligheid veranderde en wat er toen veranderde."),
  33: ([L], ["bovenloop", "benedenloop", "piekafvoer", "debiet", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom een overstroming in de bovenloop de kans op een overstroming in de benedenloop verkleint."),
 }},
}
