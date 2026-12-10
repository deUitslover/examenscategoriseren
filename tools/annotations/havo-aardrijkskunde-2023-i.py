# Annotaties (STAP 1B, 3-4) voor HAVO-AK-23-I-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/HAVO-AK-23-I-O.pdf havo-aardrijkskunde-2023-i --bron-at 6:5 --tail 12@727 --tail 31@755
# (--bron-at 6:5: de kaart "Bruto regionaal product, Nigeria" bovenaan p6 heeft geen kop "bron 5";
#  --tail 12@727 / 31@755: de antwoordtabel onder vraag 12 en vraag 31 hoort bij die vraag)
#   python3 tools/ak_emit.py output/havo-aardrijkskunde-2023-i tools/annotations/havo-aardrijkskunde-2023-i.py
SOURCE = "HAVO Aardrijkskunde 2023-I"
KPDF = "pdfs/HAVO-AK-23-I-K.pdf"

W = "Samenhangen en verschillen in de wereld"
A = "Samenhangen en verschillen op aarde"
G = "Gebiedskenmerken"
L = "Nationale en regionale vraagstukken"

# page = 0-based index in the -K.pdf; rotate=90: map printed sideways on the sheet
KAARTEN = {
    "pt": dict(page=9, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 2e editie, kaartblad 220A), schaal 1: 90.000.000. Wereldkaart met de "
                    "lithosfeerplaten, plaatgrenzen (oceanische rug, subductie, transformbreuk), bewegingsrichting van de "
                    "platen, aardbevingen, vulkanen en hotspots. De kaart toont o.a. de Midden-Atlantische Rug met de "
                    "dwarsbreuken (transformbreuken) en de ligging van de Azoren tussen de Noord-Amerikaanse, de "
                    "Euraziatische en de Afrikaanse plaat."),
    "kl": dict(page=11, slug="aarde-klimaat", title="Aarde Klimaat",
               desc="Aarde Klimaat (Grote Bosatlas 55e editie, kaartblad 240A-D), schaal 1: 200.000.000. Vier wereldkaarten: "
                    "temperatuur en neerslag in januari en in juli, en luchtdruk en winden in januari en in juli (hoge- en "
                    "lagedrukgebieden, isobaren, overheersende winden en de ligging van de ITCZ). De kaarten tonen o.a. de "
                    "verschuiving van de drukgebieden en de neerslag tussen januari en juli boven Brazilië en de matigende "
                    "invloed van de oceaan op de temperatuur."),
    "zo": dict(page=4, slug="zuidoost-azie", title="Zuidoost-Azië",
               desc="Zuidoost-Azië (Alcarta 2e editie, kaartblad 168/169), schaal 1: 20.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen en grenzen. De kaart toont o.a. de "
                    "Filipijnen met het eiland Bohol en de laaggelegen kustgebieden en hoger gelegen binnenlanden van de "
                    "eilanden."),
    "br": dict(page=5, slug="brazilie", title="Brazilië",
               desc="Brazilië (Grote Bosatlas 56e editie, kaartblad 210), schaal 1: 20.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen naar inwonertal, stedelijke "
                    "agglomeraties, verkeer en grenzen van de deelstaten. De kaart toont o.a. de grote stedelijke gebieden "
                    "in het zuidoosten (São Paulo, Rio de Janeiro), de hoofdstad Brasília, het Amazonegebied en de "
                    "deelstaat Rondônia."),
    "bm": dict(page=12, slug="brazilie-mijnbouw-industrie-en-dienstverlening",
               title="Brazilië Mijnbouw, industrie en dienstverlening",
               desc="Brazilië Mijnbouw, industrie en dienstverlening (Alcarta 2e editie, kaartblad 210C), schaal "
                    "1: 30.000.000. Kaart met economische gebieden, mijnbouw (o.a. ijzererts, bauxiet, goud, aardolie), "
                    "industrie (o.a. ijzer- en staalindustrie) en energie (o.a. waterkrachtcentrales). De kaart toont o.a. "
                    "de ijzer- en staalindustrie en de waterkrachtcentrales in het stroomgebied van de Paraná."),
    "mg": dict(page=10, slug="aarde-minerale-grondstoffen", title="Aarde Minerale grondstoffen",
               desc="Aarde Minerale grondstoffen (Grote Bosatlas 56e editie, kaartblad 240), schaal 1: 90.000.000. "
                    "Wereldkaart met de winning van minerale grondstoffen per land en de belangrijkste handelsstromen van "
                    "ijzererts, steenkool en aardolie. De kaart toont o.a. welke landen veel ijzererts winnen en "
                    "exporteren (o.a. Brazilië, Australië, India, Zuid-Afrika, Canada, Zweden) en welke landen ijzererts "
                    "importeren (o.a. China)."),
    "nn": dict(page=7, slug="noord-nederland", title="Noord-Nederland",
               desc="Noord-Nederland (Grote Bosatlas 56e editie, kaartblad 18/19), schaal 1: 600.000. Topografische kaart "
                    "met hoogte, bodemgebruik, wegen, spoorwegen, plaatsen, waterwegen en provinciegrenzen. De kaart toont "
                    "Friesland met het IJsselmeer, het Lauwersmeer op de grens van Friesland en Groningen, en de "
                    "hogere zandgronden in het zuidoosten van Friesland."),
    "nl": dict(page=6, rotate=90, slug="nederland", title="Nederland",
               desc="Nederland (Alcarta 2e editie, kaartblad 14A), schaal 1: 1.200.000. Staatkundige kaart van Nederland "
                    "met provincies, plaatsen naar inwonertal, spoorwegen, autosnelwegen en belangrijke waterwegen. De "
                    "kaart toont o.a. het IJsselmeer met de provincies eromheen en Lelystad."),
    "ng": dict(page=13, rotate=90, slug="nederland-grondsoorten", title="Nederland Grondsoorten",
               desc="Nederland Grondsoorten (Grote Bosatlas 56e editie, kaartblad 24), schaal 1: 1.200.000. Kaart met de "
                    "grondsoorten van Nederland (o.a. zeeklei, rivierklei, veen, zand, löss). De kaart toont o.a. de "
                    "klei- en veengebieden in het noorden en westen van Friesland en de zandgronden in het zuidoosten."),
}

EX = {
"De Big Tech": {
 "labels": {"b1": "bron 1: van internetbedrijven tot de Big Tech",
            "b2": "bron 2: onderzeekabels en datacentra"},
 "desc": {"b1": "Staafdiagram 'Waarde van de grootste bedrijven in 2007 en 2017 (in miljarden dollar)', met vlag van het land "
                "en sector. 2007: 1 PetroChina (China, olie en gas) 546; 2 ExxonMobil (VS, olie en gas) 466; 3 General "
                "Electric (VS, divers) 331; 4 China Mobile (China, telecommunicatie) 309; 5 Gazprom (Rusland, olie en gas) "
                "307; 6 ICBC (China, banksector) 290; 7 Microsoft (VS, software) 253; 8 Petrobras (Brazilië, olie en gas) "
                "237; 9 Royal Dutch Shell (Nederland, olie en gas) 221; 10 Berkshire Hathaway (VS, investeringen) 217. "
                "2017: 1 Apple (VS, computerhardware) 927; 2 Amazon (VS, internethandel) 778; 3 Alphabet (VS, digitale "
                "dienstverlening) 766; 4 Microsoft (VS, software) 751; 5 Meta (VS, digitale dienstverlening) 542; "
                "6 Alibaba (China, internethandel) 499; 7 Berkshire Hathaway (VS, investeringen) 492; 8 Tencent Holdings "
                "(China, digitale dienstverlening) 491; 9 JPMorgan Chase (VS, banksector) 388; 10 ExxonMobil (VS, olie en "
                "gas) 344.",
          "b2": "Wereldkaart met onderzeekabels en datacentra. Legenda: kabels in eigendom of mede-eigendom van Alphabet, "
                "Microsoft, Amazon of Meta; overige bedrijven; Amazon datacentrum, Meta datacentrum, Alphabet datacentrum. "
                "De datacentra liggen vooral in de Verenigde Staten, Europa en Oost- en Zuidoost-Azië."},
 "q": {
  1: ([W], ["multinationale onderneming", "Big Tech", "vestigingen in meerdere landen", "bron gebruiken"],
      "Met een gegeven uit de bronnen aantonen dat de Big Tech multinationale ondernemingen zijn."),
  2: ([W], ["digitale dienstverlening", "kenniseconomie", "Verenigde Staten", "China", "grootste bedrijven", "diagram lezen"],
      "Aangeven welke verandering in het type bedrijven in de top tien plaatsvond en waarom Amerikaanse bedrijven daarbij voordeel hebben."),
  3: ([W], ["globalisering", "tijd-ruimtecompressie", "ict-technologie", "mondiale netwerken", "redenering"],
      "Beredeneren dat de Big Tech bijdragen aan globalisering met het begrip tijd-ruimtecompressie."),
  4: ([W], ["dimensies", "onderzeekabels", "kwetsbaarheid", "natuurrampen", "risico", "datacentra"],
      "Vanuit de dimensie natuur en een andere dimensie nadelen en risico's van het wereldwijde netwerk van onderzeekabels geven."),
 }},
"Ontwikkeling van de wereldbevolking": {
 "labels": {"b3": "bron 3: ontwikkeling van de bevolking per werelddeel tot 2100",
            "b4": "bron 4: bevolkingsdiagram Nigeria (1990, 2019 en 2100)",
            "b5": "bron 5: bruto regionaal product, Nigeria",
            "b6": "bron 6: talen en godsdiensten, Nigeria"},
 "text": {"b5": "bron 5\nBruto regionaal product, Nigeria"},
 "desc": {"b3": "Wereldkaart 'De verwachte bevolkingsomvang in 2100 ten opzichte van 2018' met cirkels voor de "
                "bevolkingsomvang per land in 2018 en 2100 (aantal inwoners in miljoenen: 10, 50, 100, 250, 1.000) en een "
                "kleur voor het verschil in 2100 ten opzichte van 2018 (in %): -80 tot -50, -50 tot -10, -10 tot 10, "
                "10 tot 50, 50 tot 100, 100 tot 750. In Afrika (o.a. Nigeria, Niger, Ethiopië, Tanzania) groeit de "
                "bevolking het sterkst; in Europa en Azië (o.a. China, Japan) daalt de bevolking.",
          "b4": "Bevolkingsdiagram van Nigeria (vrouwen links, mannen rechts, leeftijdsgroepen 0-4 tot 95+, aantallen x "
                "1.000.000) voor 1990, 2019 en 2100. In 1990 en 2019 een brede basis (jonge bevolking); in 2100 een veel "
                "grotere bevolking die in alle leeftijdsgroepen tot ongeveer 60 jaar bijna even groot is.",
          "b5": "⚠️ CONTROLEREN: deze kaart heeft in de PDF geen kop 'bron 5'; volgens de volgorde (bron 4 en bron 6) en "
                "vraag 8 ('Gebruik de bronnen 4 tot en met 6') is dit bron 5.\nKaart van Nigeria per deelstaat met het "
                "bruto regionaal product per inwoner, in euro's, 2010: minder dan 800, 800 - 1200, 1200 - 2000, "
                "2000 - 2800, 3865. Het brp is het hoogst in het zuiden en in het federale hoofdstadgebied, het laagst in "
                "het noorden en noordoosten. Schaal 0-120-240 km.",
          "b6": "Kaart van Nigeria met taalfamilies (Afro-Aziatisch in het noorden, Niger-Congo in het midden en zuiden, "
                "Nilo-Saharaans in het noordoosten) en godsdiensten (islam in het noorden, christendom in het zuiden, "
                "natuurgodsdiensten verspreid in het midden en zuiden), met o.a. Sokoto, Kano, Maiduguri, Kaduna, Abuja, "
                "Lagos, Ibadan en Port Harcourt. Schaal 0-120-240 km."},
 "q": {
  5: ([W], ["bevolkingskrimp", "vruchtbaarheidscijfer", "werelddelen", "kaart lezen"],
      "Met een kaart aangeven in welke twee werelddelen de bevolking tot 2100 het sterkst zal dalen."),
  6: ([W], ["vergrijzing", "demografische druk", "bevolkingsbeleid", "immigratie", "pensioenleeftijd"],
      "Twee maatregelen geven die overheden kunnen nemen tegen de demografische problemen van een dalende bevolking."),
  7: ([W], ["demografisch transitiemodel", "bevolkingsgroei", "leeftijdsopbouw", "sterftecijfer", "bevolkingsdiagram lezen"],
      "Twee oorzaken geven waardoor de bevolking van Nigeria ondanks een dalend kindertal blijft groeien."),
  8: ([W], ["bevolkingsgroei", "voedselvoorziening", "etnische conflicten", "godsdienst", "regionale ongelijkheid", "kaart vergelijken"],
      "Uitdagingen van de bevolkingsgroei in Nigeria geven en met kaarten aangeven waarom die tot etnische conflicten kan leiden."),
 }},
"De azoren": {
 "labels": {"b7": "bron 7: geologische ouderdom van de eilanden van de Azoren",
            "b8": "bron 8: wolkvorming boven de berg Pico op het eiland Pico (Azoren)",
            "b9": "bron 9: klimaatdiagrammen van Horta en Lissabon"},
 "desc": {"b7": "Kaart van de Azoren met de ouderdom van de eilanden in miljoenen jaren: Corvo 0,71, Flores 2,16, Graciosa 2,5, "
                "São Jorge 0,55, Faial 0,73 (met Horta), Pico 0,25, Terceira 3,52, São Miguel 4,01, Formigas 4,65, Santa "
                "Maria 8,12. Legenda: breuklijnen, mogelijke breuklijn microplaat, plaatbeweging (in mm per jaar: 20 en "
                "23), aardbeving. Met een inzetkaart 'ligging kaartfragment' (westkust van Europa en Noord-Afrika). Schaal "
                "0-40-80 km.",
          "b8": "Foto van de kegelvormige berg Pico met een grote, platte (lensvormige) wolk boven de top.",
          "b9": "Twee klimaatdiagrammen met neerslag (mm, staven) en temperatuur (°C, lijn). Horta (op het eiland Faial): "
                "het hele jaar neerslag, het meest in de winter en het minst in juli; kleine temperatuurschommeling over het jaar. "
                "Lissabon: neerslag vooral in de winter, de zomer (juni - augustus) is bijna droog; grotere "
                "temperatuurschommeling dan in Horta."},
 "kaarten": [("pt", [9, 10]), ("kl", [12])],
 "q": {
  9: ([A], ["divergente plaatgrens", "Midden-Atlantische Rug", "transformbreuk", "aardbevingen", "spanning"],
      "In twee stappen beschrijven hoe bij de Midden-Atlantische Rug bij de Azoren lichte aardbevingen ontstaan."),
  10: ([A], ["hotspot", "Midden-Atlantische Rug", "ouderdom gesteente", "vulkanisme", "kaart lezen"],
       "Met de ouderdom van twee eilanden aantonen dat niet alle Azoren boven de Midden-Atlantische Rug zijn ontstaan."),
  11: ([A], ["stuwingsregen", "stijgende lucht", "afkoeling", "condensatie", "wolkvorming"],
       "In twee stappen beschrijven hoe de wolk boven de berg Pico ontstaat."),
  12: ([A], ["zeeklimaat", "matigende invloed van zee", "temperatuurverschil", "klimaatdiagram lezen", "neerslag"],
       "Een ander klimaatverschil tussen Horta en Lissabon geven en de oorzaken van de verschillen in neerslag en temperatuur."),
 }},
"De chocoladeheuvels op de Filipijnen": {
 "labels": {"b10": "bron 10: chocoladeheuvels op Filipijnen",
            "b11": "bron 11: het ontstaan van de chocoladeheuvels",
            "b12": "bron 12: klimaatdiagram van Bohol",
            "b13": "bron 13: geologische verschijnselen op het eiland Bohol"},
 "text": {"b10": "bron 10\nChocoladeheuvels op Filipijnen\nIn het midden van het Filipijnse eiland Bohol bevindt zich een "
                 "plateau van 50 km², waarop zo’n 1.200 kalkstenen heuvels liggen. De kegels zijn tussen de 30 en 50 meter "
                 "hoog en begroeid met gras. In een bepaalde periode van het jaar krijgen deze kalksteenheuvels een bruine "
                 "kleur.\nLigging van het eiland Bohol in Filipijnen"},
 "desc": {"b10": "Foto van de groene, kegelvormige chocoladeheuvels in een bosrijk landschap, en een kaartje van de ligging van "
                 "het eiland Bohol in de Filipijnen aan de Zuid-Chinese Zee (legenda: landsgrens; schaal 0-450-900 km).",
          "b11": "Vier blokdiagrammen van het ontstaan van de chocoladeheuvels: 40 miljoen jaar geleden een koraalrif in "
                 "de zee (Zuid-Chinese Zee) met sedimentgesteente, mantel, oceanische korst en meer en tropisch "
                 "regenwoud; 20 miljoen jaar geleden een laag kalksteen onder zee; 10 miljoen jaar geleden de "
                 "kalksteen aan het oppervlak; tegenwoordig kalksteenheuvels.",
          "b12": "Klimaatdiagram van Bohol met neerslag (mm, staven) en temperatuur (°C, lijn, het hele jaar hoog en "
                 "vrijwel gelijk). De minste neerslag valt in februari - april, de meeste in juni - november.",
          "b13": "Geologische kaart van het eiland Bohol (Straat van Celu in het noordwesten). Legenda: puinwaaier, "
                 "kustsediment; mariene en continentale sedimenten afgewisseld met kalksteen; mariene sedimenten, "
                 "plaatselijk bedekt met tufsteen; metamorfe gesteenten; stollingsgesteenten; zandsteen; pre-Kwartair "
                 "gesteente; chocoladeheuvels; grot; waterbron; beek; nederzetting. Schaal 0-10-20 km."},
 "kaarten": [("zo", [16])],
 "q": {
  13: ([A], ["kalksteen", "koraalrif", "sedimentatie", "opheffing", "erosie", "verwering"],
       "In drie stappen beschrijven hoe de kalksteenheuvels van Bohol zijn ontstaan."),
  14: ([A], ["droge tijd", "vegetatie", "klimaatdiagram lezen", "oorzaak-gevolgrelatie", "neerslag"],
       "Met het klimaatdiagram uitleggen in welke periode de chocoladeheuvels bruin kleuren."),
  15: ([A], ["kalksteen", "grotten", "sedimentgesteente", "stollingsgesteente", "geologische kaart lezen"],
       "Bij drie uitspraken over de geologische kaart van Bohol aangeven of ze juist of onjuist zijn."),
  16: ([A], ["sedimentatie", "puinwaaier", "kustsediment", "reliëf", "kaart lezen"],
       "Aangeven welk sediment op Bohol het meest recent is afgezet en waarom het juist daar ligt."),
 }},
"Extreme droogte in Brazilië": {
 "labels": {"b14": "bron 14: extreme droogte in Brazilië"},
 "desc": {"b14": "Kaart 'Droogte in de periode april − september 2021' van Brazilië met de mate van droogte of natheid. "
                 "Legenda: uitzonderlijke droogte, extreme droogte, ernstige droogte, gemiddelde droogte, droogte, normaal, "
                 "nat, gemiddelde natheid, ernstige natheid, extreme natheid, uitzonderlijke natheid. Op de kaart: Selvas, "
                 "Caatinga, Cerrado en de rivier Paraná. De ergste droogte ligt in het zuiden (stroomgebied van de "
                 "Paraná); het westen van het Amazonegebied is nat. Schaal 0-650-1300 km."},
 "kaarten": [("kl", [17, 18]), ("br", [18]), ("bm", [19]), ("mg", [20])],
 "q": {
  17: ([G, A], ["cerrado", "droge tijd", "hogedrukgebied", "dalende lucht", "ITCZ", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom in de Cerrado in mei - september weinig neerslag valt."),
  18: ([G], ["droogte", "verstedelijking", "Amazonegebied", "caatinga", "kaart vergelijken"],
       "Bij drie uitspraken over de droogte in Brazilië aangeven of ze juist of onjuist zijn."),
  19: ([G], ["debiet", "hydro-elektriciteit", "binnenvaart", "ijzer- en staalindustrie", "productiekosten"],
       "Twee oorzaken geven waardoor een lager debiet van de Paraná de ijzerprijs in Brazilië kan laten stijgen."),
  20: ([G, W], ["BRICS-landen", "ijzererts", "grondstoffenexport", "centrumlanden", "wereldhandel", "kaart lezen"],
       "Met de kaart van minerale grondstoffen aangeven voor welke BRICS-landen en centrumlanden een hoge ijzerprijs gunstig of ongunstig is."),
 }},
"Regionale verschillen in Brazilië": {
 "labels": {"b15": "bron 15: administratieve indeling van Brazilië",
            "b16": "bron 16: zeven thematische kaarten van Brazilië"},
 "desc": {"b15": "Kaart van Brazilië met de deelstaten en het federale district, ingedeeld in vijf regio's. Legenda: Regio "
                 "Noord (o.a. Amazonas, Pará, Acre, Rondônia, Roraima, Amapá, Tocantins), Regio Noordoost (o.a. Maranhão, "
                 "Piauí, Ceará, Bahia, Pernambuco), Regio Centraal-West (Mato Grosso, Mato Grosso do Sul, Goiás, Distrito "
                 "Federal), Regio Zuidoost (Minas Gerais, Espírito Santo, Rio de Janeiro, São Paulo), Regio Zuid (Paraná, "
                 "Santa Catarina, Rio Grande do Sul). Schaal 0-350-700 km.",
          "b16": "Zeven kaarten van Brazilië per deelstaat: Sociaaleconomische ongelijkheid (inkomensverdeling volgens de "
                 "GINI-index, schaal 0 tot 1, 2019: 0,42 - 0,50 - 0,54 - 0,58; Brazilië gemiddeld 0,54); Bruto regionaal "
                 "product (relatief, in euro's per inwoner, per staat, 2018: 3.000 - 5.000 - 8.000 - 11.000 - 20.000; "
                 "Brazilië gemiddeld 7.830); Stedelijke bevolking (in procenten van de totale bevolking, per staat, 2015: "
                 "60 - 75 - 85 - 90 - 97; Brazilië gemiddeld 85); Verstedelijkingstempo (jaarlijkse groei van de "
                 "stedelijke bevolking in procenten per staat, 2000-2015: 2,6 - 3,0 - 3,6 - 5,0 - 8,8; Brazilië gemiddeld "
                 "3,6); werknemers in de landbouw (in procenten van totale aantal werknemers, 2019: 1,2 - 5,0, 5,0 - 9,0, "
                 "9,0 - 15,0, 15,0 - 21,6; Brazilië gemiddeld 9,2); werknemers in de industrie (2019: 10,4 - 15,0, "
                 "15,0 - 20,0, 20,0 - 25,0, 25,0 - 30,5; Brazilië gemiddeld 20,1); werknemers in de dienstverlening (2019: "
                 "60,4 - 65,0, 65,0 - 70,0, 70,0 - 80,0, 80,0 - 87,6; Brazilië gemiddeld 70,7)."},
 "kaarten": [("br", [21, 22])],
 "q": {
  21: ([G], ["sociale ongelijkheid", "Gini-coëfficiënt", "Brasília", "regionale indeling", "kaart vergelijken"],
       "Aangeven waarom de sociale ongelijkheid in het federale district groot is en een argument geven om Rondônia bij Centraal-West in te delen."),
  22: ([G], ["informele sector", "verstedelijking", "grote steden", "werkgelegenheid"],
       "Aangeven waarom het aandeel werkenden in de informele sector in São Paulo en Rio de Janeiro groot is."),
  23: ([G], ["grootgrondbezit", "mechanisatie", "schaalvoordelen", "exportlandbouw", "werkgelegenheid"],
       "Beredeneren waarom in de exporterende landbouwregio Centraal-West het aandeel werknemers in de landbouw klein is."),
  24: ([G, W], ["centrum-periferie", "regionale verschillen", "zuidoost vs. noordoost", "thematische kaarten", "kaart vergelijken"],
       "Met thematische kaarten aangeven welke regio's van Brazilië samen de centrumregio en de perifere regio vormen."),
 }},
"Hitte in Amersfoort": {
 "labels": {"b17": "bron 17: ruimtelijke ontwikkeling in Amersfoort",
            "b18-19": "bron 18 en 19: het hitte-eilandeffect in Amersfoort en Amersfoort bouwperiode",
            "b20": "bron 20: straten in vier wijken van Amersfoort",
            "b21": "bron 21: luchtfoto van de wijk Schothorst"},
 "text": {"b18-19": "bron 18\nHet hitte-eilandeffect in Amersfoort\nHitte-eilanden zijn plekken in steden waar de "
                    "temperatuur enkele graden hoger is dan in de omgeving. Deze kaart laat het temperatuurverschil zien "
                    "tussen de stad Amersfoort en het omliggende platteland.\n"
                    "bron 19\nAmersfoort bouwperiode\nDe binnenstad van Amersfoort dateert uit de Middeleeuwen. In de "
                    "eeuwen daarna vonden stadsuitbreidingen vooral aan de zuidkant en westkant van de binnenstad plaats. "
                    "In de twintigste eeuw werd vooral gebouwd aan de noordkant van de stad."},
 "desc": {"b17": "Twee foto's: 'Westbuitensingel rond 1950' (een gracht met bomen) en 'dezelfde plek (Stadsring) rond 2020' "
                 "(een drukke weg met verkeerslichten).",
          "b18-19": "Bron 18: kaart van Amersfoort met het stedelijk hitte-eilandeffect (°C): minder dan 0,2, 0,2 - 0,4, "
                    "0,4 - 0,6, 0,6 - 0,8, 0,8 - 1,0, 1,0 - 1,2, 1,2 - 1,4, 1,4 - 1,6, 1,6 - 1,8, 1,8 - 2,0, meer dan 2,0. "
                    "Op de kaart: Vathorst, Schothorst, Liendert, Soesterkwartier, Binnenstad en Westbuitensingel / "
                    "Stadsring; het grootste effect in en rond de Binnenstad en het Soesterkwartier. Bron 19: kaart van "
                    "Amersfoort met het bouwjaar van de huizen: 2020, 2015, 2000, 1975, 1950, 1925, 1900, 1850, 1800, "
                    "1750, 1700 of eerder, niet bekend. Schaal 0-750-1500 m.",
          "b20": "Vier straatfoto's a, b, c en d: a een nieuwbouwstraat met rijtjeshuizen en ruime stoepen; b een straat met "
                 "oudere rijtjeshuizen en geparkeerde auto's; c een brede weg met flatgebouwen en grasvelden; d een smalle "
                 "straat met oude huizen in een historische binnenstad.",
          "b21": "Luchtfoto van de wijk Schothorst met laagbouw en flats, veel groen, bomen en water."},
 "q": {
  25: ([L], ["sustainable city", "duurzame stad", "hitte-eilandeffect", "autoverkeer", "stadsvernieuwing"],
       "De reden geven voor het dempen van grachten in de jaren 50 en 60 en twee redenen waarom het uitgraven van de singel past bij een sustainable city."),
  26: ([L], ["wijkprofiel", "bouwperiode", "woningkenmerken", "foto interpreteren", "kaart lezen"],
       "Foto's van straten koppelen aan vier wijken van Amersfoort."),
  27: ([L], ["hitte-eilandeffect", "bebouwingsdichtheid", "bouwperiode", "groen in de stad", "kaart vergelijken"],
       "Het verband tussen bebouwingsdichtheid en het hitte-eilandeffect geven en aantonen met twee wijken van Amersfoort."),
 }},
"Wetterskip Fryslân": {
 "labels": {"b22": "bron 22: Wetterskip Fryslân",
            "b23": "bron 23: het Woudagemaal"},
 "desc": {"b22": "Kaart van Friesland en de Waddeneilanden met het beheergebied van Wetterskip Friesland, de grens van de "
                 "provincie Friesland, steden (o.a. Leeuwarden, Harlingen, Sneek, Drachten, Heerenveen), meren en plassen, "
                 "kanalen en het Woudagemaal in het zuidwesten aan het IJsselmeer. In het noordoosten valt het beheergebied "
                 "niet samen met de provinciegrens. Schaal 0-10-20 km.",
          "b23": "Luchtfoto van het Woudagemaal: een stoomgemaal met een hoge schoorsteen aan een kanaal, met het IJsselmeer "
                 "op de achtergrond."},
 "kaarten": [("nn", [28, 30, 31]), ("nl", [30]), ("ng", [31])],
 "q": {
  28: ([L], ["waterschap", "beheergebied", "Lauwersmeer", "waterbeheer", "kaart lezen"],
       "De reden geven waarom het beheergebied van Wetterskip Fryslân in het noordoosten niet samenvalt met de provinciegrens."),
  29: ([L], ["integraal waterbeheer", "actoren", "waterkwaliteit", "droogte", "waterbeleid"],
       "Twee kenmerken van integraal waterbeleid geven."),
  30: ([L], ["neerslagregiem", "droogte", "IJsselmeerpeil", "waterbuffer", "Rijkswaterstaat", "wateraanvoer"],
       "Aangeven waarom door een veranderd neerslagregiem vaker water wordt ingelaten en waarom het waterschap dat niet alleen mag beslissen."),
  31: ([L], ["landdegradatie", "verdroging", "verzilting", "grondsoorten", "zeespiegelstijging", "kaart lezen"],
       "Een andere vorm van landdegradatie in Friesland geven en aangeven in welke delen verdroging en die vorm vaker voorkomen."),
 }},
}
