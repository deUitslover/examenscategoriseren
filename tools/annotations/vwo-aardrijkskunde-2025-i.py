# Annotaties (STAP 1B, 3-4) voor VWO-AK-25-I-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/VWO-AK-25-I-O.pdf vwo-aardrijkskunde-2025-i
#   python3 tools/ak_emit.py output/vwo-aardrijkskunde-2025-i tools/annotations/vwo-aardrijkskunde-2025-i.py
SOURCE = "VWO Aardrijkskunde 2025-I"
KPDF = "pdfs/VWO-AK-25-I-K.pdf"

S = "Samenhang en verscheidenheid in de wereld"
A = "De aarde als natuurlijk systeem; samenhangen en diversiteit"
G = "Afbakening en gebiedskenmerken (Zuid-Amerika)"
L = "Nationale en regionale vraagstukken"

KAARTEN = {
    "we": dict(page=2, slug="wereld", title="Wereld",
               desc="Wereld (Grote Bosatlas 56e editie, kaartblad 218/219), schaal 1: 75.000.000. Staatkundige "
                    "wereldkaart met landen, hoofdsteden en grote steden. De kaart toont de grote Aziatische landen "
                    "(China, India, Japan) en de vele kleinere landen in Zuid- en Zuidoost-Azië."),
    "ma": dict(page=7, slug="midden-amerika", title="Midden-Amerika",
               desc="Midden-Amerika (Grote Bosatlas 56e editie, kaartblad 196/197), schaal 1: 17.500.000. "
                    "Natuurkundige overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen en grenzen. De kaart "
                    "toont de boog van vulkanische eilanden van de Kleine Antillen (o.a. Saint Vincent) met Barbados "
                    "ten oosten daarvan aan de Atlantische Oceaan."),
    "mn": dict(page=9, slug="midden-nederland", title="Midden-Nederland",
               desc="Midden-Nederland (Grote Bosatlas 56e editie, kaartblad 20/21), schaal 1: 700.000. Kaart met "
                    "bodemgebruik (o.a. bebouwing, grasland, akkerbouw, bos, heide, zand en duinen), dieptelijnen in "
                    "de Noordzee, wegen en plaatsen. De kaart toont de Hollandse kust met de duinenrij bij Den Haag."),
    "pt": dict(page=10, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 2e editie, kaartblad 220A), schaal 1: 90.000.000. Wereldkaart met "
                    "de lithosfeerplaten, plaatgrenzen (divergent, convergent, transform), bewegingsrichting van de "
                    "platen, diepzeetroggen, vulkanen en aardbevingen. De kaart toont dat de Zuid-Amerikaanse plaat "
                    "ten oosten van de Kleine Antillen onder de Caribische plaat schuift."),
    "lw": dict(page=11, slug="aarde-luchtdruk-en-wind", title="Aarde Luchtdruk en wind",
               desc="Aarde Luchtdruk en wind (Alcarta 1e editie, kaartblad 228A), schaal 1: 200.000.000. Vier "
                    "wereldkaarten (januari, maart, juli, september) met de gemiddelde luchtdruk op zeeniveau, "
                    "overheersende windrichtingen en de ligging van de ITCZ. De kaarten tonen de noordoostpassaat in "
                    "het Caribisch gebied en de verschuiving van de ITCZ door het jaar heen."),
    "kz": dict(page=12, slug="aarde-klimaatgebieden-en-zeestromen", title="Aarde Klimaatgebieden en zeestromen",
               desc="Aarde Klimaatgebieden en zeestromen (Grote Bosatlas 56e editie, kaartblad 230), schaal 1: "
                    "90.000.000. Wereldkaart met de klimaatgebieden volgens Köppen en de warme en koude zeestromen. De "
                    "kaart toont de koude Labradorstroom langs Groenland en Newfoundland, de warme Golfstroom en de "
                    "klimaten van Noordoost-Amerika en Groenland."),
    "zn": dict(page=5, rotate=90, slug="zuid-amerika-natuurkundig", title="Zuid-Amerika Natuurkundig",
               desc="Zuid-Amerika Natuurkundig (Grote Bosatlas 56e editie, kaartblad 202). "
                    "Natuurkundige overzichtskaart met hoogte- en dieptekleuren, rivieren, gebergten en plaatsen. De "
                    "kaart toont het Hoogland van Guyana met de Roraima, de rivieren naar Guyana en Suriname, het "
                    "Amazonebekken en de Chapada Diamantina en Serra do Espinhaço in Oost-Brazilië."),
    "zs": dict(page=6, rotate=90, slug="zuid-amerika-staatkundig", title="Zuid-Amerika Staatkundig",
               desc="Zuid-Amerika Staatkundig (Grote Bosatlas 56e editie, kaartblad 203), schaal 1: 25.000.000. "
                    "Staatkundige kaart met landen, provincies, hoofdsteden en grote steden. De kaart toont de "
                    "ligging van Chili met Iquique en de Atacamawoestijn in het noorden van het land."),
    "zl": dict(page=13, rotate=90, slug="zuid-amerika-landschappen", title="Zuid-Amerika Landschappen",
               desc="Zuid-Amerika Landschappen (Grote Bosatlas 56e editie, kaartblad 204), schaal 1: 25.000.000. "
                    "Kaart met de landschapstypen (o.a. tropisch regenwoud, savanne, woestijn, gebergte) en "
                    "landschapsvormen van Zuid-Amerika. De kaart toont het Hoogland van Guyana met tafelbergen te "
                    "midden van regenwoud en savanne."),
}

EX = {
"BRICS en G7": {
 "labels": {"b1": "bron 1: de samenwerkingsverbanden BRICS en G7",
            "b2": "bron 2: top 10 landen met het hoogste bbp, in miljard dollar"},
 "desc": {"b1": "Wereldkaart met de G7-landen (blauw), de oorspronkelijke BRICS-landen (rood) en de nieuwe "
                "BRICS-landen (oranje). Legenda: G7-landen, oorspronkelijke BRICS-landen, nieuwe BRICS-landen."},
 "text": {"b2": "bron 2\nTop 10 landen met het hoogste bbp, in miljard dollar\n"
                "In 2023: Verenigde Staten 28.781; China 18.532; Duitsland 4.591; Japan 4.110; … X … 3.937; "
                "Verenigd Koninkrijk 3.495; Frankrijk 3.130; Brazilië 2.331; Italië 2.328; Canada 2.242.\n"
                "In 2050 (verwacht): China 49.853; Verenigde Staten 34.102; … X … 28.021; Indonesië 7.275; "
                "Japan 6.779; Brazilië 6.532; Duitsland 6.138; Mexico 5.563; Verenigd Koninkrijk 5.369; Rusland 5.127."},
 "q": {
  1: ([S], ["samenwerkingsverbanden", "BRICS", "G7", "homogeniteit", "politieke dimensie", "culturele dimensie"],
      "Een politiek en een cultureel kenmerk geven waaruit blijkt dat de G7 homogener is dan BRICS."),
  2: ([S], ["BRICS", "geopolitiek", "blokvorming", "politieke dimensie", "motieven"],
      "Vanuit een andere dan de economische dimensie aangeven waarom Saudi-Arabië en Iran tot BRICS toetraden."),
  3: ([S], ["bbp", "demografische opbouw", "demografisch dividend", "beroepsbevolking", "tabel lezen"],
      "Het land X uit de bbp-tabel herkennen en uitleggen hoe de demografische opbouw de bbp-groei bevordert."),
  4: ([S], ["geopolitiek", "hegemonie", "multipolaire wereld", "vergrijzing", "argumenteren"],
      "Economische, politieke en demografische argumenten geven voor en tegen China als grootste geopolitieke speler."),
 }},
"Ontwikkelingen in de ruimtevaart": {
 "labels": {"b3": "bron 3: raketlanceringen naar de ruimte",
            "b4": "bron 4: budget voor raketlanceringen per land en van de Europese Unie in 2021 (in miljoenen dollars)"},
 "desc": {"b3": "Staafdiagram van het aantal raketlanceringen per jaar van 1957 tot ca. 2020, boven de as de "
                "niet-commerciële en onder de as de commerciële raketlanceringen. Legenda: landen in Europa, "
                "Verenigde Staten, India, China, Sovjet-Unie / Rusland, Japan, overige landen. Tot 1990 domineren de "
                "Verenigde Staten en de Sovjet-Unie; daarna komen China, India, Japan, Europa en commerciële lanceringen op.",
          "b4": "Wereldkaartje en cirkeldiagram met het budget voor raketlanceringen in 2021 (in miljoenen dollars), "
                "o.a. Verenigde Staten 54.589, China 10.286, Japan 4.214, Frankrijk 3.952, Rusland 3.567, EU 2.574, "
                "Duitsland 2.377, India 1.963, Italië 1.481, Verenigd Koninkrijk 1.464, Zuid-Korea 679, Canada 490, "
                "Spanje 399, België 331, Australië 324, Zwitserland 252, Indonesië 189, Nederland 167."},
 "text": {"q5": "Gebruik bron 3.\n3p 5 Toon met bron 3 aan dat in het ruimtetijdperk\n"
                "− de mondiale geopolitieke situatie in de periode 1960 - 1990 te herkennen is;\n"
                "− een overgang plaatsvindt naar een multipolaire wereld;\n"
                "− de rol van staten veranderd is."},
 "q": {
  5: ([S], ["geopolitiek", "Koude Oorlog", "bipolaire wereld", "multipolaire wereld", "rol van staten", "diagram lezen"],
      "Met een diagram van raketlanceringen geopolitieke veranderingen en de veranderende rol van staten aantonen."),
  6: ([S], ["tijdruimtecompressie", "satellieten", "schaalniveau", "ict", "technologie"],
      "Twee voorbeelden op verschillende schaalniveaus geven van tijdruimtecompressie door satellieten."),
  7: ([S], ["regionale samenwerking", "blokvorming", "geopolitieke rivaliteit", "ontwikkelingsverschillen", "kaart lezen"],
      "Redenen geven waarom een gemeenschappelijk ruimtevaartprogramma in Azië minder voor de hand ligt dan in Europa."),
  8: ([S], ["ruimtepuin", "ruimtetoerisme", "regulering", "soevereiniteit", "mondiaal vraagstuk"],
      "Beredeneren waarom het reguleren van ruimtetoerisme of het opruimen van ruimtepuin lastig is."),
 },
 "kaarten": [("we", [7])]},
"De uitbarsting van La Soufrière": {
 "labels": {"b5": "bron 5: de uitbarsting van La Soufrière op Saint Vincent",
            "b6": "bron 6: vijf fasen in het ontstaan van explosief vulkanisme bij La Soufrière (in willekeurige volgorde)",
            "b7": "bron 7: bathymetrische kaart Caribisch gebied (zeediepte)",
            "b8": "bron 8: Midden-Amerika Tektoniek en vulkanisme"},
 "desc": {"b5": "Foto van de aswolk boven La Soufrière en een kaart 'Verspreiding van de vulkanische assen bij de "
                "uitbarsting van La Soufrière in april 2021' met Martinique, St. Lucia, St. Vincent en de Grenadines, "
                "Grenada en Barbados. Legenda: hoogte van de asdeeltjes ≤10, 15, ≥20 km. De as is vooral oostwaarts "
                "richting Barbados verspreid. Inzetkaartje: ligging kaartfragment.",
          "b7": "Bathymetrische kaart van het Caribisch gebied met de Puerto Rico-trog, Puerto Rico, St. Vincent, "
                "Barbados, Tobago en Trinidad. Legenda: diepte in meters (-200, -500, -1.000, -3.000).",
          "b8": "Kaart (gedraaid afgedrukt) van de tektoniek en het vulkanisme in Midden-Amerika en het Caribisch gebied "
                "met de Noord-Amerikaanse plaat, Caribische plaat, Cocosplaat, Pacifische plaat en Zuid-Amerikaanse "
                "plaat, plaatgrenzen en bewegingsrichtingen. Legenda: vulkanen actief na 1900 (met jaartal laatste "
                "uitbarsting, o.a. Soufrière St. Vincent 2021), hotspot, aardbevingen sinds 1980 naar magnitude, "
                "aardbevingsrisico (laag - hoog), type plaatgrenzen."},
 "q": {
  9: ([A], ["subductie", "explosief vulkanisme", "slab pull", "magmavorming", "volgorde"],
      "De fasen van het ontstaan van explosief vulkanisme bij een subductiezone in de juiste volgorde zetten."),
  10: ([A], ["pyroklastische stroom", "hazard management", "vulkanisme", "natuurrampen"],
       "Een pyroklastische stroom omschrijven en het begrip voor beleid ter voorkoming van rampschade noemen."),
  11: ([A], ["noordoostpassaat", "straalstroom", "vulkanische as", "luchtcirculatie", "kaart lezen"],
       "Beschrijven waardoor de vulkanische as tegen de overheersende passaat in toch in Barbados terechtkwam."),
  12: ([A], ["subductie", "accretiewig", "sedimenten", "plaatgrens", "eilandboog"],
       "Beschrijven hoe het niet-vulkanische eiland Barbados is ontstaan bij een subductiezone."),
 },
 "kaarten": [("lw", [11]), ("pt", [12]), ("ma", [12])]},
"Iceberg Alley": {
 "labels": {"b9": "bron 9: Iceberg Alley",
            "b10": "bron 10: klimaatgrafieken van de vier aangegeven plaatsen op de kaart in bron 9 (in willekeurige volgorde)"},
 "desc": {"b9": "Kaart van Oost-Canada en Groenland met Hudsonbaai, Labradorzee, Newfoundland, Halifax, de plaats waar "
                "de Titanic zonk, de ijsbergen en de route van Iceberg Alley; de cijfers 1 tot en met 4 geven vier "
                "plaatsen aan. Foto: IJsberg voor de kust van Newfoundland.",
          "b10": "Vier klimaatgrafieken (a tot en met d) met de gemiddelde maandneerslag (staafjes, mm) en de "
                 "gemiddelde maandtemperatuur (lijn, °C) van de vier plaatsen op de kaart in bron 9."},
 "q": {
  13: ([A], ["klimaatgrafiek lezen", "Köppen", "zeestromen", "continentaliteit", "kaart vergelijken"],
       "Vier klimaatgrafieken koppelen aan vier plaatsen in Oost-Canada en Groenland."),
  14: ([A], ["ijsbergen", "klimaatverandering", "landijs", "gletsjers", "opwarming"],
       "Een oorzaak geven waardoor opwarming het aantal ijsbergen kan laten toenemen en een waardoor het kan afnemen."),
  15: ([A], ["koude zeestroom", "Labradorstroom", "ijsbergen", "zeestromen", "kaart lezen"],
       "Aangeven waardoor ijsbergen tot ver naar het zuiden kunnen komen."),
  16: ([A], ["thermohaliene circulatie", "zoutgehalte", "dichtheid zeewater", "Golfstroom", "smelten landijs"],
       "Beschrijven hoe het smelten van de Groenlandse ijskap de thermohaliene circulatie kan beïnvloeden."),
 },
 "kaarten": [("kz", [13, 15, 16])]},
"Het drielandenpunt Venezuela, Guyana en Brazilië": {
 "labels": {"b11": "bron 11: geologische kaart van Brazilië",
            "b12": "bron 12: de Roraima tafelberg",
            "b13": "bron 13: goudafzettingen in een deel van Zuid-Amerika"},
 "desc": {"b11": "Geologische kaart van Brazilië. Legenda: sedimentgesteenten (Kwartair, Tertiair, Krijt, Jura, Trias, "
                 "Carboon / Perm, Devoon, Siluur, Cambrium / Ordovicium, Paleozoïcum); stollingsgesteenten en metamorfe "
                 "gesteenten (stollingsgesteenten uit het Mesozoïcum, intrusies uit het Paleozoïcum, Precambrium).",
          "b12": "Foto van de Roraima tafelberg met steile wanden boven een groen, golvend landschap.",
          "b13": "Kaart van Venezuela, Guyana, Suriname, Frans-Guyana en Noord-Brazilië met Georgetown, Paramaribo en "
                 "Cayenne. Legenda: grote hoeveelheid goudafzetting, kleine hoeveelheid goudafzetting. De meeste "
                 "goudafzettingen liggen in Guyana, Suriname en Frans-Guyana."},
 "q": {
  17: ([G, A], ["geologische kaart", "sedimentgesteenten", "Precambrisch schild", "insnijding", "kaart vergelijken"],
       "Uitspraken over de geologie van Brazilië met een geologische kaart en de atlas beoordelen."),
  18: ([G, A], ["ITCZ", "passaatwinden", "lijzijde", "neerslag", "savanne"],
       "Beschrijven waardoor in de Guyanasavanne in oktober-maart weinig neerslag valt."),
  19: ([G], ["tafelberg", "isolatie", "endemische soorten", "ecosysteem", "oorzaak-gevolgrelatie"],
       "Uitleggen waardoor op de Roraima tafelberg een uniek ecosysteem is ontstaan."),
  20: ([G, A], ["goudafzetting", "stolling van magma", "verwering", "erosie", "rivierafzetting"],
       "Beschrijven hoe gouddeeltjes uit goudaders in het Hoogland van Guyana in Guyana en Suriname terechtkwamen."),
 },
 "kaarten": [("zn", [17, 18, 19, 20]), ("lw", [18]), ("zl", [19])]},
"De fast fashion desert in Chili": {
 "labels": {"b14": "bron 14: de Atacamawoestijn: fast fashion desert"},
 "desc": {"b14": "Foto: Gedumpte kleding in de Atacamawoestijn, grote bergen kleding in een kaal woestijnlandschap."},
 "links": {23: ["b14"]},
 "q": {
  21: ([G], ["neoliberaal beleid", "sociaaleconomische ongelijkheid", "Gini-coëfficiënt", "deregulering", "indicator"],
       "Uitleggen hoe neoliberaal beleid de fast fashion desert en ongelijkheid bevordert en een ongelijkheidsindicator noemen."),
  22: ([G, S], ["ruimtelijke afwenteling", "schaalniveau", "centrum-periferie", "afvaldumping"],
       "Met bron 14 aantonen dat bij de fast fashion desert op twee schaalniveaus ruimtelijke afwenteling optreedt."),
  23: ([G], ["afwenteling in de tijd", "afval", "duurzaamheid", "milieuproblemen"],
       "Aangeven van welke andere vorm van afwenteling bij de fast fashion desert sprake is."),
  24: ([G, S], ["wereldsysteem", "semi-periferie", "economische ontwikkeling", "centrum-periferiemodel"],
       "Aangeven waarom het opkopen van afgedankte kleding niet past bij de huidige positie van Chili in het wereldsysteem."),
 },
 "kaarten": [("zs", [22])]},
"Nationale regie op de ruimtelijke ordening": {
 "labels": {"b15": "bron 15: verandering van de ruimtelijke inrichting tussen 1996 en 2015 in de Randstad",
            "b16": "bron 16: twee toekomstscenario's voor de Randstad in 2050"},
 "desc": {"b15": "Kaart van de zuidelijke Randstad met de Zandmotor, Ypenburg, Oosterheem en Leidsche Rijn. Legenda: "
                 "bebouwing in 1996; ingericht tussen 1996 en 2015: bebouwd gebied, bedrijfsterrein, semi-bebouwd "
                 "gebied, natuurgebied, agrarisch gebied, recreatiegebied, glastuinbouw.",
          "b16": "Twee kaarten van de Randstad in 2050: scenario 'groen land' en scenario 'mondiaal ondernemend'. "
                 "Legenda: stad en regio (bestaand stedelijk gebied, verdichting en nieuwe verstedelijking hoogstedelijk "
                 "en laagstedelijk, snelweg, internationale hogesnelheidscorridor, spoornetwerk, hoogwaardig openbaar "
                 "vervoer, weggoederencorridor, spoorgoederencorridor); economie (recyclehub, bouwhub, biogebaseerd "
                 "industriecluster, reparatiehub, datacenter, distributiecentrum, luchthaven, industrieel cluster, nieuw "
                 "werkgebied); klimaatadaptatie (reservering piekafvoer rivieren, waterwinning, zoet-zoutovergang, water "
                 "vasthouden, vernatting veenweidegebieden); landelijk gebied (bestaand natuurgebied, akker, grasland, "
                 "grasland natuurinclusief, natuurinclusief grondgebruik, agricluster)."},
 "links": {26: ["b15"]},
 "text": {"q29": "Gebruik bron 16.\nDe ruimtelijke ordening van Nederland is de afgelopen twintig jaar verschoven van "
                 "een taak van de rijksoverheid naar een taak op een lager schaalniveau. Actuele vraagstukken hebben "
                 "ertoe geleid dat de rijksoverheid de regie op de ruimtelijke ordening deels wil terugnemen. Het "
                 "omgaan met wateroverlast en watertekorten is een voorbeeld van zo'n ruimtelijk vraagstuk.\n"
                 "2p 29 Geef\n− op basis van bron 16 nog een ander voorbeeld van een ruimtelijk vraagstuk waarop de "
                 "rijksoverheid de regie wil terugnemen;\n− de reden waarom de rijksoverheid de regie op dergelijke "
                 "vraagstukken wil terugnemen."},
 "q": {
  25: ([L], ["ruimtelijk beleid", "concentratie", "Randstad", "VINEX-wijken", "schaalniveau", "kaart lezen"],
       "Twee voorbeelden op verschillende schaalniveaus geven van het concentratiebeleid in de Randstad."),
  26: ([L], ["Randstad", "internationale concurrentiepositie", "ruimtelijk beleid", "stedelijke netwerken"],
       "Het belangrijkste internationale doel van het ruimtelijk beleid voor de Randstad noemen."),
  27: ([L], ["VINEX-wijken", "ruimtelijke segregatie", "suburbanisatie", "selectieve migratie", "redeneren"],
       "Beredeneren hoe VINEX-wijken hebben bijgedragen aan ruimtelijke segregatie."),
  28: ([L], ["Zandmotor", "kustonderhoud", "zeestroming", "getijden", "duinvorming"],
       "Beschrijven hoe de Zandmotor bijdraagt aan het versterken van de duinen langs de westkust."),
  29: ([L], ["ruimtelijke ordening", "rijksoverheid", "schaalniveau", "regie", "ruimtelijke vraagstukken"],
       "Een ruimtelijk vraagstuk noemen waarop de rijksoverheid de regie terugneemt en de reden daarvoor."),
  30: ([L], ["veenweidegebied", "bodemdaling", "grondwaterstand", "CO₂-uitstoot", "Groene Hart"],
       "Twee redenen geven om de grondwaterstand in het veenweidegebied te verhogen."),
  31: ([L], ["drinkwater", "duinen", "zoetwaterbel", "kustgebied", "watervoorziening"],
       "Twee redenen geven waarom het kustgebied geschikt is voor opslag en winning van drinkwater."),
  32: ([L], ["piekafvoer", "rivierengebied", "Ruimte voor de Rivier", "waterberging", "voor- en nadelen"],
       "Een voor- en een nadeel geven van de oplossing voor piekafvoeren in het scenario 'groen land'."),
 },
 "kaarten": [("mn", [28])]},
}
