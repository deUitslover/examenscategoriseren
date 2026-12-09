# Annotaties (STAP 1B, 3-4) voor HAVO-AK-21-III-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/HAVO-AK-21-III-O.pdf havo-aardrijkskunde-2021-iii
#   python3 tools/ak_emit.py output/havo-aardrijkskunde-2021-iii tools/annotations/havo-aardrijkskunde-2021-iii.py
SOURCE = "HAVO Aardrijkskunde 2021-III"
KPDF = "pdfs/HAVO-AK-21-III-K.pdf"

W = "Samenhangen en verschillen in de wereld"
A = "Samenhangen en verschillen op aarde"
G = "Gebiedskenmerken"
L = "Nationale en regionale vraagstukken"

# page = 0-based index in the -K.pdf; rotate=90: map printed sideways on the sheet
KAARTEN = {
    "nl": dict(page=8, rotate=90, slug="nederland", title="Nederland",
               desc="Nederland (Alcarta 1e editie, kaartblad 32), schaal 1: 1.200.000. Staatkundige overzichtskaart met "
                    "provincies, plaatsen naar inwonertal, wegen, spoorwegen, vaarwegen en grenzen. De kaart toont o.a. de "
                    "ligging van Amsterdam, Amstelveen, Den Haag en Eindhoven, de gemeenten waar de meeste Indiase "
                    "migranten zich vestigen."),
    "afn": dict(page=4, slug="afrika-natuurkundig", title="Afrika natuurkundig",
                desc="Afrika natuurkundig (Grote Bosatlas 55e editie, kaartblad 180/181), schaal 1: 36.000.000. "
                     "Natuurkundige overzichtskaart met hoogte- en dieptekleuren, rivieren, meren, zoutvlakten, "
                     "plaatsen en grenzen. De kaart toont o.a. het Hoogland van Bihé in Angola, de rivieren Cunene en "
                     "Okavango, de Okavangodelta en de Etosha Pan in Namibië."),
    "pt": dict(page=9, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 1e editie, kaartblad 218A), schaal 1: 90.000.000. Wereldkaart met de "
                    "tektonische platen en hun bewegingsrichting, plaatgrenzen (divergent, convergent, transform), "
                    "vulkanen en aardbevingen. De kaart toont o.a. dat zuidelijk Afrika midden op de Afrikaanse "
                    "plaat ligt, ver van plaatgrenzen."),
    "kg": dict(page=10, slug="aarde-klimaatgebieden-zeestromen", title="Aarde Klimaatgebieden / Zeestromen",
               desc="Aarde Klimaatgebieden / Zeestromen (Alcarta 1e editie, kaartblad 222B), schaal 1: 90.000.000. "
                    "Wereldkaart met de klimaatgebieden volgens Köppen (A-, B-, C-, D- en E-klimaten met subtypen) en warme en "
                    "koude zeestromen. De kaart toont o.a. het klimaat in het binnenland van "
                    "Angola en de overgang van het D-klimaat naar het steppeklimaat (BS) in het westen van de Verenigde "
                    "Staten."),
    "kl": dict(page=11, slug="aarde-klimaat", title="Aarde Klimaat",
               desc="Aarde Klimaat (Grote Bosatlas 55e editie, kaartblad 240A-D), schaal 1: 200.000.000. Vier kaarten: "
                    "temperatuur en neerslag in januari en in juli, en luchtdruk en winden in januari en in juli (gebieden "
                    "met hoge en lage luchtdruk, isobaren, bestendige en veranderlijke winden). De kaarten tonen o.a. de "
                    "verschuiving van het equatoriaal lagedrukgebied (ITCZ) boven zuidelijk Afrika tussen januari en juli."),
    "br": dict(page=7, slug="brazilie", title="Brazilië",
               desc="Brazilië (Grote Bosatlas 55e editie, kaartblad 228), schaal 1: 20.000.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, rivieren, stuwdammen en stuwmeren, deelstaten, plaatsen, "
                    "wegen, nationale parken en grenzen. De kaart toont o.a. de vele stuwmeren in het "
                    "stroomgebied van de Paraná, het Hoogland van Brazilië en de loop van de Xingu naar de Amazone."),
    "am": dict(page=12, slug="amazonie-bodemgebruik-en-economie", title="Amazonië Bodemgebruik en economie",
               desc="Amazonië Bodemgebruik en economie (Grote Bosatlas 55e editie, kaartblad 231A), schaal 1: 18.000.000. "
                    "Legenda: landschap en bodemgebruik (o.a. tropisch regenwoud, licht tropisch woud en struiksavanne, akkerland, "
                    "maïs, sojabonen, grootschalige veehouderij, grootschalige houtkap, kolonisatie van landbouwgrond, "
                    "beschermd bos), energie (aardolie, aardgas, waterkrachtcentrale, reservoir met dam), mijnbouw (o.a. "
                    "ijzererts, goud, tin, bauxiet) en industrie (o.a. ijzer- en staalproductie, aluminiumproductie, hout- en "
                    "papierindustrie). De kaart toont o.a. houtkap en kolonisatie van landbouwgrond in het stroomgebied van de "
                    "Xingu en de bauxietwinning en aluminiumproductie in Pará."),
    "dw": dict(page=13, slug="nederland-dreigend-water", title="Nederland Dreigend water",
               desc="Nederland Dreigend water (Grote Bosatlas 55e editie, kaartblad 40), schaal 1: 4.000.000. Een reeks "
                    "kaarten van Nederland: A stormvloeden, B Deltaprogramma, C maatregelen, D primaire dijken, E zandsuppleties, "
                    "F zandmotor, G veiligheid per dijkring (kans op overstroming per jaar), H bevolking per dijkring "
                    "(inwoners per ha), I economische waarde per dijkring, en J scenario doorbraak van de rivierdijk bij "
                    "Rotterdam-Alexanderpolder (J1 situatie na 24 uur, J2 na 48 uur, J3 na 1 week, J4 maximum, J5 "
                    "getroffenen en mogelijk aantal dodelijke slachtoffers per gemeente). De kaarten tonen o.a. het verband "
                    "tussen overstromingskans, bevolking en economische waarde per dijkring en hoe ver Zoetermeer van de "
                    "doorbraak ligt."),
}

EX = {
"Overgewicht in Afrika": {
 "labels": {"b1": "bron 1: percentage mannen met een BMI hoger dan 30 in 2016",
            "b2": "bron 2: percentage mannen met een BMI hoger dan 30 en BNP/hoofd (2016)",
            "b3": "bron 3: overgewicht in Afrika"},
 "desc": {"b1": "Wereldkaart met per land het percentage mannen met een BMI hoger dan 30. Legenda: 0%, 10%, 20%, 30%, 40%, "
                "50%. Hoge percentages o.a. in de Verenigde Staten, Australië en delen van het Midden-Oosten; lage "
                "percentages in Afrika ten zuiden van de Sahara en Zuid- en Oost-Azië.",
          "b2": "Spreidingsdiagram met op de x-as het BNP/hoofd (x 1.000 dollar, 0 - 160) en op de y-as het % van alle "
                "mannen met een BMI hoger dan 30 (0 - 60). Gemarkeerde landen: Verenigde Staten, Australië, Nederland, "
                "Brazilië, China, Zuid-Afrika, Kenia en India. Legenda (regio's): Sub-Sahara Afrika; Centraal-Azië, "
                "Midden-Oosten en Noord-Afrika; Zuid-Azië; Oost-Azië en Zuidoost-Azië; Oceanië; Latijns-Amerika en "
                "Caribisch gebied; West-Europa en Noord-Amerika; Centraal-Europa en Oost-Europa."},
 "q": {
  1: ([W], ["centrum-periferie", "overgewicht", "absoluut en relatief", "kaart lezen", "diagram lezen"],
      "Met een wereldkaart en diagram bepalen of uitspraken over het percentage mannen met overgewicht juist zijn."),
  2: ([W], ["indicatoren", "welvaart", "BNP per hoofd", "nationale gemiddelden", "schaalniveau"],
      "Het verband tussen welvaart en overgewicht geven en een nadeel van indicatoren op nationale schaal noemen."),
  3: ([W], ["verstedelijking", "leefstijl", "voedingspatroon", "overgewicht", "Afrika"],
      "Twee redenen geven waarom verstedelijking in Afrika kan leiden tot meer mensen met overgewicht."),
  4: ([W], ["ontwikkelingsvraagstuk", "sociaal-culturele dimensie", "ondervoeding", "overgewicht", "Afrika"],
      "Een traditioneel ontwikkelingsvraagstuk van Afrika noemen en twee sociaal-culturele redenen waarom overgewicht moeilijk terug te dringen is."),
 }},
"Indiase migranten in Nederland": {
 "labels": {"b4": "bron 4: Indiase migranten in Nederland",
            "b5": "bron 5: Nederland specialisaties steden"},
 "text": {"b4": "bron 4\nIndiase migranten in Nederland\nIn de periode tussen 2010 en 2019 is het aantal migranten uit India "
                "in Nederland gestegen van ongeveer 3.300 tot 12.500 personen per jaar.\n"
                "Vestigingsplaats Indiase migranten in Nederlandse gemeenten, 2017\n"
                "Staafdiagram (aantal, schaal 0 - 3.000) met in afnemende volgorde: Amsterdam (ruim 2.500), Den Haag, "
                "Amstelveen en Eindhoven (elk ongeveer 900), Utrecht, Delft, Rotterdam, Haarlemmermeer, Groningen, Almere, "
                "Enschede, Arnhem, Maastricht, Leiden, Hilversum, Leidschendam-Voorburg, Nijmegen, Haarlem, Wageningen, "
                "Breda en totaal overige gemeenten (ongeveer 600)."},
 "desc": {"b5": "Kaart van Nederland met per stad symbolen voor specialisaties. Legenda: luchthaven, belangrijke haven, "
                "zakelijke dienstverlening (banken en verzekeraars, advisering en specialistische dienstverlening, ICT, "
                "beurs), creatieve dienstverlening (kunst & cultuur, media en technisch advies & ontwerp), publieke "
                "dienstverlening (regering, bestuur, justitie, gezondheidszorg), universiteit."},
 "kaarten": [("nl", [7])],
 "q": {
  5: ([W], ["migratie", "kolonialisme", "taal", "migratienetwerken", "pullfactoren"],
      "Beredeneren waarom Indiase migranten zich in Europa vooral in het Verenigd Koninkrijk vestigen."),
  6: ([W], ["arbeidsmigratie", "selectieve migratie", "opleidingsniveau", "kennismigranten", "sociaaleconomische verschillen"],
      "Twee sociaaleconomische verschillen geven tussen arbeidsmigranten uit India en uit Afrika."),
  7: ([W], ["zakelijke dienstverlening", "ICT", "pullfactoren", "migratienetwerken", "kaart lezen"],
      "Met kaarten de dienstverlening van Indiase migranten bepalen en een sociaal-culturele pull-factor van hun vestigingsgemeenten noemen."),
  8: ([W], ["culturele diffusie", "schaalniveau", "regionale concentratie", "migratie", "redenering"],
      "Beredeneren dat de Indiase cultuur in Nederland vooral op regionaal schaalniveau diffundeert."),
 }},
"Drie stroomgebieden in zuidelijk Afrika": {
 "labels": {"b6": "bron 6: drie stroomgebieden in het grensgebied van Angola, Namibië en Botswana",
            "b7": "bron 7: temperatuur en neerslag in januari, Afrika",
            "b8": "bron 8: temperatuur en neerslag in juli, Afrika"},
 "desc": {"b6": "Kaart van de stroomgebieden van de Cunene, de Cuvelai en de Okavango/Cubango in Angola, Namibië en Botswana "
                "met o.a. Luanda, het Hoogland van Bihé, de Etosha Pan, Windhoek, het Okavangomoeras en de "
                "Steenbokskeerkring. Legenda: stroomgebied (Cunene, Cuvelai, Okavango/Cubango), landsgrens, rivier, "
                "hoogte in meters (0 - 200, 200 - 500, 500 - 1.000, 1.000 - 2.000, 2.000 - 5.000), ligging kaartfragment.",
          "b7": "Kaart van Afrika met temperatuur (langjarig maandgemiddelde in °C, isothermen) en neerslag (langjarig "
                "maandgemiddelde in millimeters: 20, 50, 100, 200, 250, 500) in januari.",
          "b8": "Kaart van Afrika met temperatuur (langjarig maandgemiddelde in °C, isothermen) en neerslag (langjarig "
                "maandgemiddelde in millimeters: 20, 50, 100, 200, 250, 500) in juli."},
 "kaarten": [("afn", [9, 10, 11, 12]), ("pt", [9]), ("kg", [10]), ("kl", [11])],
 "q": {
  9: ([A], ["platentektoniek", "plaatgrenzen", "exogene processen", "erosie", "verwering"],
      "Aangeven waarom het gebied tektonisch bijna niet actief is en waardoor het de laatste miljoenen jaren lager is geworden."),
  10: ([A], ["klimaten van Köppen", "Cw-klimaat", "hoogteligging", "temperatuur", "geofactor"],
       "Het klimaat van het brongebied van de drie rivieren noemen en verklaren waarom de jaartemperatuur onder 18 °C ligt."),
  11: ([A], ["ITCZ", "equatoriaal lagedrukgebied", "regenseizoen", "breedteligging", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom in de bovenloop van twee stroomgebieden in het regenseizoen veel neerslag valt en in het derde nauwelijks."),
  12: ([A], ["verdamping", "binnenlandse delta", "zoutvlakte", "verzilting", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom het mondingsgebied van de Cuvelai (de Etosha Pan) een zoutvlakte is."),
 }},
"Mount Rushmore": {
 "labels": {"b9": "bron 9: Mount Rushmore",
            "b10": "bron 10: klimaatdiagram Rapid City",
            "b11": "bron 11: ontstaan van Mount Rushmore",
            "b12": "bron 12: het metamorf gesteente kwartsiet"},
 "desc": {"b9": "Kaartje van de Verenigde Staten met de ligging van Mount Rushmore en Rapid City, en een foto van de "
                "uitgehakte sculpturen in de rotswand; aan de voet ligt een helling van losse rotsblokken, aangegeven met "
                "de letter X.",
          "b10": "Klimaatdiagram van Rapid City met de gemiddelde maandtemperatuur (°C, lijn) en neerslag (mm, staven) per "
                 "maand. De temperatuur ligt in de winter onder 0 °C en in de zomer rond 20 °C; de meeste neerslag valt in "
                 "mei en juni.",
          "b11": "Twee doorsneden: binnendringend magma in het gebergte, en Mount Rushmore in het graniet omgeven door "
                 "kwartsiet.",
          "b12": "Foto van kwartsiet met sterk geplooide gesteentelagen."},
 "kaarten": [("kg", [14])],
 "q": {
  13: ([A], ["massabeweging", "puinhelling", "verwering", "zwaartekracht", "landschapsvormen"],
       "Het begrip kiezen voor de landschapsvorm die door verwering en zwaartekracht aan de voet van Mount Rushmore is ontstaan."),
  14: ([A], ["klimaten van Köppen", "D-klimaat", "steppeklimaat", "klimaatdiagram lezen", "temperatuurverschillen"],
       "Een aanwijzing geven voor het D-klimaat bij Mount Rushmore en het klimaat noemen waarin het naar het westen overgaat."),
  15: ([A], ["mechanische verwering", "vorstverwering", "temperatuurverschillen", "graniet", "klimaatdiagram lezen"],
       "In twee stappen beschrijven hoe door mechanische verwering scheuren in het graniet van Mount Rushmore ontstaan."),
  16: ([A], ["gesteentekringloop", "sedimentgesteente", "metamorf gesteente", "kwartsiet", "gelaagdheid"],
       "De hoofdgroep van het oorspronkelijke gesteente noemen dat door magma in kwartsiet veranderde, met een aanwijzing uit een foto."),
 }},
"Mebêngôkre": {
 "labels": {"b13": "bron 13: het stroomgebied van de Xingu",
            "b14": "bron 14: ligging Altamira en de Belo Monte-stuwdam",
            "b15": "bron 15: de Mebêngôkre: de camera is onze pijl en boog"},
 "desc": {"b13": "Kaart van het stroomgebied van de Xingu van het Plateau van Mato Grosso tot Altamira, met een inzetkaart "
                 "van de ligging in Brazilië. Legenda: stroomgebied van de Xingu, provinciegrens, rivier, hoogte in meters "
                 "(0 - 200, 200 - 500, 500 - 1.000, 1.000 - 2.000).",
          "b14": "Kaart van de omgeving van Altamira en de Belo Monte-stuwdam aan de Xingu met de gebieden A en B. Legenda: "
                 "wegen, hoofddam, kanalen, dijken, ecologisch probleemgebied/oude rivierloop, waterkrachtcentrale, "
                 "indianenreservaat. Gebied A ligt bij de rivier ten oosten van Altamira, gebied B in het indianenreservaat "
                 "bij de oude rivierloop.",
          "b15": "Twee foto's van Mebêngôkre-mannen met traditionele lichaamsbeschildering en hoofdtooi die filmen met "
                 "een videocamera."},
 "kaarten": [("br", [17, 18, 19, 21]), ("am", [19, 20])],
 "q": {
  17: ([G], ["waterkrachtcentrales", "stuwdammen", "Paraná", "energievraag", "kaart lezen"],
       "Met de overzichtskaart van Brazilië het stroomgebied met de meeste waterkrachtcentrales noemen en verklaren waarom die daar liggen."),
  18: ([G], ["Hoogland van Brazilië", "fysisch-geografische deelgebieden", "Plateau van Mato Grosso", "kaart lezen"],
       "Het grotere deelgebied van Brazilië noemen waartoe het Plateau van Mato Grosso behoort."),
  19: ([G, A], ["ontbossing", "regiem", "afvoerpieken", "infiltratie", "oorzaak-gevolgrelatie"],
       "Uitleggen welke invloed ontbossing in het stroomgebied van de Xingu heeft op het regiem van de rivier."),
  20: ([G], ["bauxiet", "aluminium", "toegevoegde waarde", "grondstoffen", "werkgelegenheid"],
       "Het erts noemen waarvan aluminium gemaakt wordt en verklaren waarom Brazilië steeds meer zelf aluminium produceert."),
  21: ([G, A], ["stuwdam", "sedimentatie", "sedimenttransport", "Amazone", "oorzaak-gevolgrelatie"],
       "Uitleggen hoe de Belo Monte-stuwdam de hoeveelheid sediment bij de monding van de Amazone beïnvloedt."),
  22: ([G], ["beeldvorming", "stereotype", "indianen", "Amazonegebied", "argumenten voor en tegen"],
       "Een argument voor en tegen de stelling geven dat een foto van Mebêngôkre een stereotype van Amazone-indianen toont."),
  23: ([G], ["stuwdam", "verdringing", "migratie", "verstedelijking", "kaart lezen"],
       "Met een kaart de reden geven waarom mensen uit twee gebieden bij de Belo Monte-stuwdam naar Altamira zijn vertrokken."),
  24: ([G], ["dimensies", "belangenconflict", "stuwdam", "hydro-elektriciteit", "indianenreservaat"],
       "In drie stappen beredeneren dat bij de Belo Monte-stuwdam belangen uit drie dimensies botsen."),
 }},
"Dreigend water in Nederland": {
 "labels": {"b16": "bron 16: dynamisch kustbeheer en zandsuppleties"},
 "desc": {"b16": "Foto van een zandsuppletie: een baggerschip spuit zand op het strand en een bulldozer verspreidt het."},
 "kaarten": [("dw", [26, 28, 29])],
 "q": {
  25: ([L], ["Ruimte voor de Rivier", "hoogwater", "rivieroverstroming", "waterbeleid"],
       "De aanleiding noemen voor het overheidsprogramma Ruimte voor de Rivier."),
  26: ([L], ["dynamisch kustbeheer", "zandsuppleties", "Ruimte voor de Rivier", "natuurlijke processen", "dimensie natuur"],
       "Vanuit de dimensie natuur een overeenkomst geven tussen dynamisch kustbeheer en Ruimte voor de Rivier."),
  27: ([L], ["integraal waterbeheer", "IJsselmeerpeil", "Zuidwestelijke delta", "waterberging", "zoetwaterbuffer"],
       "De functie van het IJsselmeergebied en de Zuidwestelijke delta in de winter- en in de zomermaanden geven."),
  28: ([L], ["overstromingskans", "dijkringen", "risicobenadering", "economische waarde", "bevolkingsdichtheid", "kaart lezen"],
       "Voor dijkringgebieden het verband geven tussen de overstromingskans en een demografisch en een economisch kenmerk."),
  29: ([L], ["dijkdoorbraak", "overstroming", "evacuatie", "slachtofferrisico", "oorzaak-gevolgrelatie", "kaart lezen"],
       "Met kaarten uitleggen waarom het aantal slachtoffers in Zoetermeer bij een dijkdoorbraak bij Rotterdam relatief laag is."),
 }},
"Leefbaarheid in 's-Hertogenbosch": {
 "labels": {"b17": "bron 17: de ligging van de binnenstad en De Groote Wielen in 's-Hertogenbosch",
            "b18a": "bron 18a: uitleg bij de wijkmonitor van de leefbaarheid van de binnenstad en De Groote Wielen",
            "b18b": "bron 18b: de wijkmonitor leefbaarheid: binnenstad (boven) en De Groote Wielen (onder)",
            "b19": "bron 19: tabel wijkmonitor"},
 "text": {"b19": "bron 19\nTabel wijkmonitor\n(binnenstad | De Groote Wielen | 's-Hertogenbosch)\n"
                 "bewoners\n"
                 "Aantal inwoners: 12.840 | 8.242 | 153.452\n"
                 "Aantal huishoudens: 8.280 | 2.925 | 72.077\n"
                 "% jonger dan 20 jaar: 9,9 | 36,0 | 21,4\n"
                 "% 20 - 64 jaar: 73,0 | 60,0 | 61,1\n"
                 "% 65 jaar en ouder: 17,1 | 4,0 | 17,5\n"
                 "gemiddeld inkomen per huishouden (Euro): 29.600 | 32.400 | 28.400\n"
                 "% huishoudens onder de lage inkomensgrens: 11,6 | 4,6 | 8,5\n"
                 "samenleven\n"
                 "% tevreden over winkels / dagelijkse boodschappen: 84 | 52 | 84\n"
                 "% tevreden over speelmogelijkheden kinderen: 36 | 74 | 70\n"
                 "% tevreden over voorzieningen ouderen: 29 | 16 | 36\n"
                 "verhuismobiliteit: 25 | 12 | 13\n"
                 "% dat zich medeverantwoordelijk voelt voor de leefbaarheid in de buurt: 75 | 82 | 72"},
 "desc": {"b17": "Kaart van 's-Hertogenbosch met de binnenstad en de nieuwbouwwijk De Groote Wielen aan de rand van de stad. "
                 "Legenda: bebouwing, water, groenvoorziening, wegen.",
          "b18b": "Twee cirkeldiagrammen (wijkmonitor) voor de binnenstad en De Groote Wielen, met in het midden (1) de "
                  "totaalscore, in de middelste ring (2) de thema's woonomgeving, bewoners, samenleven, actief, leren en "
                  "zorg, en in de buitenste ring (3) de aspecten (o.a. veiligheid, openbare ruimte, woningen, samenstelling, "
                  "inkomen, voorzieningen, omgaan met elkaar, binding, maatschappelijke inzet, sport, cultuur, "
                  "basisonderwijs, voortgezet onderwijs, gezondheid, sociaal netwerk). Legenda: ruim bovengemiddeld, "
                  "bovengemiddeld, gemiddeld, beneden gemiddeld, ruim beneden gemiddeld."},
 "q": {
  30: ([L], ["leefbaarheid", "wijkmonitor", "wijkprofiel", "voorzieningen", "diagram lezen"],
       "Met een wijkmonitor bepalen of uitspraken over de leefbaarheid in De Groote Wielen en de binnenstad juist zijn."),
  31: ([L], ["sociale cohesie", "binding", "verhuismobiliteit", "wijkprofiel", "tabel lezen"],
       "Het begrip voor de binding van bewoners in een wijk noemen en de twee gegevens waarmee je die kunt meten."),
  32: ([L], ["nieuwbouwwijk", "VINEX", "stadsrand", "bewonerskenmerken", "kaart lezen"],
       "Met een kaart en de wijkmonitor aanwijzingen geven dat De Groote Wielen een nieuwbouwwijk is."),
  33: ([L], ["woonomgeving", "leefbaarheid", "openbare ruimte", "veiligheid", "redenering"],
       "Beredeneren waarom de woonomgeving van De Groote Wielen beter wordt gewaardeerd dan die van de binnenstad."),
 }},
}
