# Annotaties (STAP 1B, 3-4) voor VWO-AK-24-II-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/VWO-AK-24-II-O.pdf vwo-aardrijkskunde-2024-ii --ctx 32
# (--ctx 32: de inleiding "Bloemkoolwijken in nieuwe groeikernen zijn in het algemeen meer vergrijsd ..."
#  geldt ook voor vraag 33 en wordt een los contextblok)
#   python3 tools/ak_emit.py output/vwo-aardrijkskunde-2024-ii tools/annotations/vwo-aardrijkskunde-2024-ii.py
SOURCE = "VWO Aardrijkskunde 2024-II"
KPDF = "pdfs/VWO-AK-24-II-K.pdf"

S = "Samenhang en verscheidenheid in de wereld"
A = "De aarde als natuurlijk systeem; samenhangen en diversiteit"
G = "Afbakening en gebiedskenmerken (Zuid-Amerika)"
L = "Nationale en regionale vraagstukken"

KAARTEN = {
    "we": dict(page=2, slug="wereld", title="Wereld",
               desc="Wereld (Grote Bosatlas 55e editie, kaartblad 236/237), schaal 1: 75.000.000. Staatkundige wereldkaart "
                    "met landen, hoofdsteden en grote steden. De kaart toont de ligging van Indonesië tussen China, India "
                    "en Australië aan drukke zeeroutes, en Frans-Guyana als deel van Frankrijk in Zuid-Amerika."),
    "it": dict(page=6, rotate=90, slug="italie", title="Italië",
               desc="Italië (Grote Bosatlas 56e editie, kaartblad 108/109), schaal 1: 4.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, plaatsen en grenzen. De kaart toont Venetië "
                    "met de lagune aan de Golf van Venetië, in het noordelijkste, smalle en ondiepe deel van de "
                    "langgerekte, doodlopende Adriatische Zee."),
    "za": dict(page=5, rotate=90, slug="zuid-amerika-natuurkundig", title="Zuid-Amerika natuurkundig",
               desc="Zuid-Amerika natuurkundig (Alcarta 1e editie, kaartblad 204), schaal 1: 20.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren en plaatsen. De kaart toont Suriname met het "
                    "laaggelegen kustgebied en het brede continentaal plat aan de Atlantische Oceaan en het Hoogland "
                    "van Guyana in het binnenland."),
    "kz": dict(page=9, slug="aarde-klimaatgebieden-zeestromen", title="Aarde Klimaatgebieden / Zeestromen",
               desc="Aarde Klimaatgebieden / Zeestromen (Grote Bosatlas 56e editie, kaartblad 230), schaal 1: 90.000.000. "
                    "Wereldkaart met de klimaatgebieden volgens Köppen en de warme en koude zeestromen. De kaart toont "
                    "het tropisch regenwoudklimaat (warm en vochtig) van Suriname."),
    "wp": dict(page=10, rotate=90, slug="wereld-politiek", title="Wereld Politiek",
               desc="Wereld Politiek (Alcarta 2e editie, kaartblad 259D, E en F), schaal 1: 180.000.000. Drie "
                    "wereldkaarten: politieke stabiliteit (zeer instabiel, instabiel, stabiel, zeer stabiel, 2019), mate "
                    "van corruptie (perceptie van corruptie onder ambtenaren en politici) en de Fragile States Index "
                    "(alarmerend, waarschuwing, stabiel, duurzaam). De kaarten tonen dat Venezuela in Zuid-Amerika het "
                    "minst stabiel is."),
    "su": dict(page=11, slug="suriname-economie", title="Suriname Economie",
               desc="Suriname Economie (Alcarta 2e editie, kaartblad 211D), schaal 1: 3.000.000. Kaart van Suriname met "
                    "bodemgebruik (tropisch regenwoud, moeras, mangrove, grasland, tropische landbouw), "
                    "landbouwproducten, mijnbouw (aardolie, bauxiet, goudwinning in kleinschalige mijnbouw en "
                    "grootschalige goudwinning), stroomvoorziening en bevolkingsgroepen, met een diagram van de "
                    "ontwikkeling van de goudwinning in Suriname (2001, 2008, 2015). De kaart toont de aardolie- en "
                    "bauxietwinning in het kustgebied en de verspreide kleinschalige goudwinning in het binnenland."),
}

EX = {
"Landenvergelijking MINT-landen": {
 "labels": {"b1": "bron 1: de MINT-landen",
            "b2": "bron 2: leeftijdsdiagrammen van de vier MINT-landen (2020)",
            "b3": "bron 3: de economische complexiteit en bnp per hoofd van de MINT-landen en de BRIC-landen (2019)",
            "b4": "bron 4: economische kenmerken van de MINT-landen"},
 "desc": {"b1": "Wereldkaart met de ligging van de MINT-landen Mexico, Indonesië, Nigeria en Turkije.",
          "b2": "Vier bevolkingspiramides (mannen en vrouwen in % per leeftijdsgroep van 0-4 tot 100+) van Mexico "
                "(populatie 128.923.753), Indonesië (273.523.620), Nigeria (206.139.587) en Turkije (84.339.067). "
                "Nigeria heeft een brede basis met veel jongeren; Turkije en Mexico hebben relatief minder jongeren.",
          "b3": "Spreidingsdiagram van het bnp per hoofd (in dollars x 1.000, logaritmische schaal) tegen de "
                "complexiteitsindex (ECI, van -2,5 tot 2,5) van een groot aantal landen. Legenda: MINT-landen (1 "
                "Nigeria, 2 Indonesië, 3 Turkije, 4 Mexico), BRIC-landen (5 Rusland, 6 Brazilië, 7 China, 8 India), "
                "overige landen; Zwitserland rechtsboven. Hoe hoger de ECI, hoe hoger in het algemeen het bnp per hoofd.",
          "b4": "Tabel. Mexico: bnp per hoofd in dollars (x 1.000) 19,8; belangrijkste handelspartners export: "
                "Verenigde Staten 80%; belangrijkste exportproducten: productiegoederen, electronica, auto's en "
                "auto-onderdelen, olie en olieproducten. Indonesië: 11,8; China 14%, Verenigde Staten 11%, Japan 11%; "
                "minerale grondstoffen, dierlijke en plantaardige vetten (palmolie), elektrische machines, rubber. "
                "Nigeria: 5,1; India 31%, Verenigde Staten 12%, Spanje 7%; olie en olieproducten, cacao, rubber. "
                "Turkije: 28,3; Duitsland 10%, Verenigd Koninkrijk 6%, Verenigde Arabische Emiraten 6%; kleding, "
                "voedingsmiddelen, metaal, transportmiddelen."},
 "q": {
  1: ([S], ["relatieve ligging", "economische ontwikkeling", "beroepsbevolking", "sectorstructuur", "kaart lezen"],
      "Aangeven waarom Indonesië gunstig ligt voor economische ontwikkeling en hoe de beroepsbevolking dan verandert."),
  2: ([S], ["bevolkingspiramide", "demografische druk", "leeftijdsopbouw", "demografisch transitiemodel", "oorzaak-gevolgrelatie"],
      "Uitleggen waarom de demografische opbouw van Nigeria ongunstig is voor economische ontwikkeling."),
  3: ([S], ["economische complexiteit", "bnp per hoofd", "verband", "diagram lezen"],
      "Het verband geven tussen de economische complexiteit en het bnp per hoofd van een land."),
  4: ([S], ["economische kwetsbaarheid", "exportpakket", "handelspartners", "economische complexiteit", "argumenteren"],
      "Met argumenten beoordelen of Mexico economisch kwetsbaarder is dan Turkije."),
  5: ([S], ["indicatoren", "dimensies", "landenvergelijking", "waarde en beperkingen", "redeneren"],
      "Beredeneren waarom landenlijstjes als BRIC en MINT beperkt bruikbaar zijn als niet alle dimensies meetellen."),
 },
 "kaarten": [("we", [1])]},
"Digitalisering in Afrika": {
 "labels": {"b5": "bron 5: digitalisering in Afrika",
            "b6": "bron 6: Nairobi: 'Silicon Savannah'"},
 "desc": {"b5": "Twee kaarten van Afrika. Aantal SIM-kaarten (aantal per 100 inwoners, 2017): 10-40, 41-60, 61-80, "
                "81-100, 101-120, meer dan 120, geen gegevens. Internetgebruikers (% van de totale bevolking, 2017): "
                "0-5,0, 5,1-10,0, 10,1-20,0, 20,1-40,0, 40,1-70,0, geen gegevens.",
          "b6": "Artist's impression van de eerste fase van Konza Technopolis: een nieuwe stad met kantoorgebouwen, "
                "brede lanen en groen."},
 "q": {
  6: ([S], ["digitalisering", "tijdruimtecompressie", "absolute en relatieve afstand", "verstedelijking", "kaart vergelijken"],
      "Beoordelen of uitspraken over digitalisering, afstand en verstedelijking in Afrika juist zijn."),
  7: ([S], ["informele sector", "prepaid", "mobiele telefonie", "perifere landen", "redeneren"],
      "Beredeneren waarom prepaid simkaarten goed passen bij de economische situatie in Afrika."),
  8: ([S], ["technologiehub", "kenniseconomie", "buitenlandse investeringen", "hoogopgeleiden", "ontwikkeling"],
      "Redenen geven waarom technologiehubs als Konza Technopolis belangrijk zijn voor de ontwikkeling van Afrika."),
  9: ([S], ["economische ongelijkheid", "schaalniveau", "regionale verschillen", "technologiehub", "redeneren"],
      "Beredeneren hoe Konza Technopolis de economische ongelijkheid op verschillende schaalniveaus kan vergroten."),
 }},
"Geschiedenis van de platentektoniek": {
 "labels": {"b7": "bron 7: een revolutie in de aardwetenschappen",
            "b8": "bron 8: geologische bouw en gebergtevorming",
            "b9": "bron 9: de vervorming van de aardkorst",
            "b10": "bron 10: acht beweringen over de locaties a tot en met d in bron 9"},
 "desc": {"b8": "Wereldkaart van de geologische bouw en gebergtevorming met o.a. het Canadese schild, Guyana-schild, "
                "Braziliaanse schild, Baltische schild, Siberische schild, Afrikaanse schild en Australische schild. "
                "Legenda: Alpine (jong) plooiingsgebied (tertiair), Hercynisch plooiingsgebied (carboon), Caledonisch "
                "plooiingsgebied (siluur), oud schild (precambrisch), schild bedekt door jongere ongeplooide "
                "sedimenten, overig gebied bedekt met niet of weinig geplooide sedimenten, riftzone, diepzeetrog.",
          "b9": "Wereldkaart van de vervorming van de aardkorst met plaatgrenzen en de mate van vervorming (legenda: van "
                "matig (blauw) tot sterk (rood)); sterke vervorming langs de randen van de Grote Oceaan en van de Alpen "
                "tot de Himalaya. De letters a (Hawaii, midden in de Grote Oceaan), b (Midden-Amerika), c (Himalaya) "
                "en d (rug in het zuiden van de Indische Oceaan) geven vier locaties aan."},
 "q": {
  10: ([A], ["platentektoniek", "ridge push", "slab pull", "diepzeetrog", "lithosfeer"],
       "Beschrijvingen koppelen aan de begrippen oceanische rug, diepzeetrog en lithosfeer."),
  11: ([A], ["platentektoniek", "Caledonische gebergtevorming", "seafloor spreading", "Atlantische Oceaan", "bewijs"],
       "Beredeneren hoe ligging en ouderdom van gebergten rond de Noord-Atlantische Oceaan de platentektoniek bewijzen."),
  12: ([A], ["subductie", "convergentie", "slab pull", "Grote Oceaan", "vervorming aardkorst"],
       "Het proces noemen dat sterke vervorming van de aardkorst rond de Grote Oceaan veroorzaakt."),
  13: ([A], ["hotspot", "subductie", "gebergtevorming", "oceanische rug", "kaart lezen"],
       "Beweringen over vulkanisme, aardbevingen en gebergtevorming koppelen aan vier locaties op een kaart."),
 }},
"Overstromingen in Venetië": {
 "labels": {"b11": "bron 11: acqua alta in Venetië",
            "b12": "bron 12: het MOSE-project"},
 "desc": {"b11": "Foto: San Marcoplein in Venetië tijdens een overstroming in 2019; mensen lopen door het water.",
          "b12": "Kaart van het MOSE-project bij Venetië met de Lagune van Venetië, Marghera haven, Venetië, Lido di "
                 "Venezia, Pellestrina, Chioggia, de Adriatische Zee en de onderwaterpoorten bij Porto di Lido, Porto di "
                 "Malamocco en Porto di Chioggia; schaal 0-3-6 km. Inzetkaart: ligging kaartfragment in Italië. "
                 "Twee luchtfoto's van de werken in de openingen van de landtong en een doorsnede van een "
                 "onderwaterpoort met omhoog gezette kleppen."},
 "q": {
  14: ([A], ["stormvloed", "springtij", "opstuwing", "Middellandse Zeegebied", "hazard management"],
       "In drie stappen het ontstaan van acqua alta in de Golf van Venetië beschrijven."),
  15: ([A], ["zeespiegelstijging", "bodemdaling", "schaalniveau", "klimaatverandering", "Middellandse Zeegebied"],
       "Oorzaken van relatieve en absolute zeespiegelstijging bij Venetië op verschillende schaalniveaus geven."),
  16: ([A, S], ["waterkering", "belangen", "dimensies", "hazard management", "redeneren"],
       "Beredeneren dat bij het sluiten van de MOSE-kleppen belangen uit verschillende dimensies botsen."),
 },
 "kaarten": [("it", [14])]},
"Grondstoffen in Suriname": {
 "labels": {"b13": "bron 13: goud in Suriname",
            "b14": "bron 14: exportproducten van Suriname (2019)"},
 "desc": {"b13": "Twee foto's: traditionele mijnbouw (een open plek in het bos met rode aarde, pompen en slangen) en de "
                 "Rosebel-goudmijn (een grote open mijn met terrassen en een weg).",
          "b14": "Twee cirkeldiagrammen. Exportproducten van Suriname (2019): goud 78,4%, hout 5,6%, dierlijke "
                 "producten (voornamelijk vis) 4,6%, voeding 2,8%, groente en fruit 2,2%, metalen 1%, machines 1%, "
                 "overig 4,4%. Exportbestemmingen van Suriname (2019): Zwitserland 38,5%, Verenigde Arabische Emiraten "
                 "30,7%, België 9,7%, Guyana 3,3%, Verenigde Staten 2,9%, China 2,4%, Jamaica 1,7%, Brazilië 1,4%, "
                 "overig 9,4%."},
 "q": {
  17: ([G, A], ["bauxiet", "chemische verwering", "tropisch klimaat", "aardolie", "passieve continentrand"],
       "Aangeven waardoor in Suriname bauxiet en aardolie konden ontstaan."),
  18: ([G], ["landgrabbing", "schaalniveau", "goudwinning", "multinationals", "grondstoffen"],
       "Aangeven dat bij de goudwinning in Suriname op twee schaalniveaus sprake is van landgrabbing."),
  19: ([G], ["handelsbalans", "grondstofafhankelijkheid", "exportpakket", "kwetsbaarheid", "diagram lezen"],
       "Aanwijzingen uit exportgegevens geven dat de handelsbalans van Suriname kwetsbaar is."),
  20: ([G], ["goudwinning", "kwikvervuiling", "informele sector", "dimensies", "multinationals"],
       "Redenen uit drie dimensies geven waarom kleinschalige goudwinning schadelijker is dan grootschalige."),
 },
 "kaarten": [("su", [17, 20]), ("kz", [17]), ("za", [17])]},
"Sociale ongelijkheid en de politieke toekomst van Zuid-Amerika": {
 "labels": {"b15": "bron 15: welvaart en sociale ongelijkheid in een aantal Zuid-Amerikaanse landen",
            "b16": "bron 16: linkse en rechtse regeringen in Zuid-Amerika",
            "b17": "bron 17: politieke toekomstscenario's voor Zuid-Amerika"},
 "desc": {"b15": "Spreidingsdiagram van het bbp per hoofd in 2017 (in dollars, gecorrigeerd naar de koopkracht, 0-30.000) "
                 "tegen de Gini-coëfficiënt (gemiddelde tussen 2015 en 2017, 0,30-0,55) voor Uruguay, Chili, "
                 "Argentinië, Peru, Ecuador, Bolivia, Paraguay, Colombia en Brazilië. Chili, Uruguay en Argentinië "
                 "hebben het hoogste bbp per hoofd; Brazilië en Colombia de hoogste Gini-coëfficiënt; Bolivia het "
                 "laagste bbp per hoofd.",
          "b16": "Diagram van linkse en rechtse regeringen per jaar (2000-2018) in Colombia, Paraguay, Peru, Bolivia, "
                 "Uruguay, Chili, Argentinië, Ecuador, Brazilië en Venezuela. Legenda: linkse regering, rechtse "
                 "regering. Colombia had steeds een rechtse regering, Venezuela steeds een linkse.",
          "b17": "Assenkruis met horizontaal de bevolkingsparticipatie (neemt af - neemt toe) en verticaal de sociale "
                 "polarisatie (neemt toe - neemt af), met vier toekomstscenario's: scenario a (polarisatie neemt toe, "
                 "participatie neemt af), scenario b (polarisatie neemt toe, participatie neemt toe), scenario c "
                 "dictatuur (polarisatie neemt af, participatie neemt af) en scenario d (polarisatie neemt af, "
                 "participatie neemt toe)."},
 "q": {
  21: ([G], ["sociale ongelijkheid", "Gini-coëfficiënt", "welvaart", "politieke dimensie", "diagram lezen"],
       "Beoordelen of uitspraken over welvaart, sociale ongelijkheid en regeringen in Zuid-Amerika juist zijn."),
  22: ([G], ["politieke stabiliteit", "beeldvorming", "Venezuela", "overzees departement", "kaart lezen"],
       "Het minst stabiele Zuid-Amerikaanse land noemen en verklaren waarom Frans-Guyana het meest stabiel is."),
  23: ([G], ["oligarchie", "populisme", "democratie", "sociale polarisatie", "toekomstscenario's"],
       "Regeringsvormen koppelen aan politieke toekomstscenario's voor Zuid-Amerika."),
  24: ([G], ["neoliberaal beleid", "democratisering", "dictatuur", "toekomstscenario's", "redeneren"],
       "Beredeneren waarom het sociaal-economisch beleid sinds eind twintigste eeuw een dictatuur onwaarschijnlijk maakt."),
 },
 "kaarten": [("wp", [22]), ("we", [22])]},
"De Waal bij Ewijk": {
 "labels": {"b18": "bron 18: normalisatie van de Waal bij Ewijk",
            "b19": "bron 19: hoogwaterveiligheid en natuurontwikkeling op de Ewijkse Plaat"},
 "desc": {"b18": "Twee kaarten van de Waal bij Ewijk, ten westen van Nijmegen (met Slijk-Ewijk, Ewijk en Beuningen), in "
                 "1830 (brede rivier met zandplaten en ondiepe delen) en in 1890 (smallere, diepere vaargeul met kribben). "
                 "Legenda: waterdiepte in m bij normale afvoer (0-1, 1-2, meer dan 2), dijk, krib; schaal 0-350-700 m.",
          "b19": "Topografische kaart van de Ewijkse Plaat aan de Waal (met Loenen, de Loenensche Buitenpolder en De "
                 "Steeneven) met de gegraven geulen in de uiterwaard, en een overzichtskaart van de Waal tussen "
                 "Beuningen en Nijmegen met de ligging van het kaartfragment."},
 "links": {27: ["b18"]},
 "q": {
  25: ([L], ["waterbeheer", "kanalisatie", "Deltacommissie", "Ruimte voor de Rivier", "chronologie"],
       "Begrippen uit het Nederlandse waterbeheer in chronologische volgorde zetten."),
  26: ([L], ["normalisatie", "kribben", "ijsdammen", "stroomsnelheid", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom door de aanleg van kribben geen dijkdoorbraken door ijsdammen meer voorkwamen."),
  27: ([L], ["kribverlaging", "Ruimte voor de Rivier", "piekafvoer", "regenrivier", "rivierafvoer"],
       "De aanpassing van de kribben en twee oorzaken van de hoge winterafvoer van de Waal geven."),
  28: ([L], ["uiterwaarden", "natuurontwikkeling", "nevengeulen", "dimensie natuur", "redeneren"],
       "Vanuit de dimensie natuur beredeneren waarom op de Ewijkse Plaat geulen zijn gegraven in plaats van alles af te graven."),
 }},
"Hebben bloemkoolwijken de eeuwige jeugd?": {
 "labels": {"c1": "bloemkoolwijken en vergrijzing",
            "b20": "bron 20: groeikernenbeleid",
            "b21": "bron 21: bloemkoolwijken"},
 "desc": {"b20": "Kaart Groeikernen in Nederland met gemeenten met groeikern(en) (o.a. Alkmaar, Hoorn, Purmerend, "
                 "Lelystad, Almere, Hoofddorp, Nieuw-Vennep, Huizen, Zoetermeer, Nieuwegein, Houten, Capelle a.d. "
                 "IJssel, Hellevoetsluis, Spijkenisse, Etten-Leur, Helmond, Duiven, Westervoort, Leusden) en "
                 "overloopgebieden van de stad (rond Amsterdam, Den Haag, Rotterdam, Utrecht, Arnhem en Eindhoven); "
                 "schaal 0-25-50 km.",
          "b21": "Luchtfoto en plattegrond van Waterland, een bloemkoolwijk in de groeikern Spijkenisse: kronkelende "
                 "woonstraten en hofjes met laagbouw, doodlopende straten, groen en water, met voorzieningen in het "
                 "midden van de wijk."},
 "links": {32: ["b20", "b21"], 33: ["c1", "b20", "b21"]},
 "q": {
  29: ([L], ["suburbanisatie", "babyboom", "welvaartsstijging", "automobiliteit", "groeikernen"],
       "De demografische en sociaaleconomische situatie beschrijven die rond 1970 grootschalige suburbanisatie veroorzaakte."),
  30: ([L], ["hoogbouw", "suburbanisatie", "woonwensen", "stadsvernieuwing", "woningtype"],
       "Het woningtype van de jaren zeventig in de grote steden noemen en uitleggen waarom suburbanisatie doorging."),
  31: ([L], ["bloemkoolwijk", "woonerf", "fysiek-ruimtelijke structuur", "leefbaarheid", "kaart lezen"],
       "Drie kenmerken geven van de fysiek-ruimtelijke structuur van bloemkoolwijken."),
  32: ([L], ["vergrijzing", "bloemkoolwijk", "functionaliteit", "gezinswoningen", "leefbaarheid"],
       "Aangeven waarom door vergrijzing de functionaliteit van bloemkoolwijken afneemt."),
  33: ([L], ["vergrijzing", "groeikernen", "selectieve migratie", "doorstroming", "redeneren"],
       "Beredeneren waarom bloemkoolwijken in groeikernen meer vergrijsd zijn dan in de grote steden."),
 }},
}
