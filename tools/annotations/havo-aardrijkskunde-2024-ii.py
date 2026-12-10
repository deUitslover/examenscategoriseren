# Annotaties (STAP 1B, 3-4) voor HAVO-AK-24-II-O.pdf, invoer voor tools/ak_emit.py.
# Afbeeldingen opnieuw maken:
#   python3 tools/ak_build.py pdfs/HAVO-AK-24-II-O.pdf havo-aardrijkskunde-2024-ii
#   python3 tools/ak_emit.py output/havo-aardrijkskunde-2024-ii tools/annotations/havo-aardrijkskunde-2024-ii.py
SOURCE = "HAVO Aardrijkskunde 2024-II"
KPDF = "pdfs/HAVO-AK-24-II-K.pdf"

W = "Samenhangen en verschillen in de wereld"
A = "Samenhangen en verschillen op aarde"
G = "Gebiedskenmerken"
L = "Nationale en regionale vraagstukken"

# page = 0-based index in the -K.pdf
KAARTEN = {
    "mz": dict(page=5, slug="midden-oosten-en-zuid-azie", title="Midden-Oosten en Zuid-Azië",
               desc="Midden-Oosten en Zuid-Azië (Grote Bosatlas 56e editie, kaartblad 130/131), schaal 1: 19.000.000. "
                    "Natuurkundige overzichtskaart met hoogte- en dieptekleuren, gebergten, rivieren, plaatsen en grenzen. "
                    "De kaart toont o.a. de omvang van India en Nepal, het Arabisch Schiereiland met Yabrin en Al Hamra aan "
                    "de kust, de gebergten in India rond Bhopal en de ligging van Dhaka aan de grote rivieren van "
                    "Bangladesh."),
    "eu": dict(page=4, slug="europa", title="Europa",
               desc="Europa (Grote Bosatlas 56e editie, kaartblad 62/63), schaal 1: 17.500.000. Natuurkundige "
                    "overzichtskaart met hoogte- en dieptekleuren, gebergten, rivieren, plaatsen en grenzen. De kaart toont "
                    "o.a. het bergachtige reliëf van Noorwegen en de ligging van IJsland."),
    "kz": dict(page=10, slug="aarde-klimaatgebieden-zeestromen", title="Aarde Klimaatgebieden / Zeestromen",
               desc="Aarde Klimaatgebieden / Zeestromen (Grote Bosatlas 56e editie, kaartblad 230), schaal 1: 90.000.000. "
                    "Wereldkaart met de klimaatgebieden volgens Köppen (A-, B-, C-, D- en E-klimaten met subtypen) en de "
                    "warme en koude zeestromen. De kaart toont o.a. de koude klimaten (sneeuw- en hooggebergteklimaat) in "
                    "een groot deel van Noorwegen."),
    "pt": dict(page=8, slug="aarde-platentektoniek", title="Aarde Platentektoniek",
               desc="Aarde Platentektoniek (Alcarta 2e editie, kaartblad 220A), schaal 1: 90.000.000. Wereldkaart met de "
                    "lithosfeerplaten, plaatgrenzen (oceanische rug, subductie, transformbreuk), bewegingsrichting van de "
                    "platen, hotspots, aardbevingen en vulkanen. De kaart toont o.a. de Midden-Atlantische rug dwars door "
                    "IJsland en de hotspot onder IJsland."),
    "kl": dict(page=9, slug="aarde-klimaat", title="Aarde Klimaat", clip=(0, 0, 470, 805),
               desc="Aarde Klimaat (Grote Bosatlas 55e editie, kaartblad 240B en D), schaal 1: 200.000.000. Twee "
                    "wereldkaarten 'Luchtdruk en winden in januari' en 'Luchtdruk en winden in juli' met hoge- en "
                    "lagedrukgebieden, isobaren, overheersende windrichtingen en de ligging van de ITCZ. De kaarten tonen "
                    "o.a. de hogedrukgebieden rond de Kreeftskeerkring in januari en de zuidwestmoesson boven India en "
                    "Bangladesh in juli."),
    "am": dict(page=11, slug="amazonie-ontbossing", title="Amazonië Ontbossing",
               desc="Amazonië Ontbossing (Alcarta 2e editie, kaartblad 211E), schaal 1: 16.000.000. Kaart van het "
                    "Amazonegebied met natuurlandschappen (bos zonder beschermde status, beschermd bos, moeras, "
                    "struiksavanne, steppe/hooggebergte, indianenreservaat), landbouwgebieden (landbouwgrond sinds "
                    "generaties, kolonisatie van landbouwgrond door houtkap sinds 1980, sojateelt, grootschalige "
                    "veeteelt), mijnbouw (o.a. bauxiet), industrie, waterkrachtcentrales, wegen en grenzen. De kaart toont "
                    "o.a. het beschermde bos, het reliëf en de delfstoffen in het noorden van de deelstaat Pará."),
    "mn": dict(page=7, slug="midden-nederland", title="Midden-Nederland",
               desc="Midden-Nederland (Grote Bosatlas 56e editie, kaartblad 20/21), schaal 1: 700.000. Topografische kaart "
                    "met bodemgebruik, rivieren, dijken, wegen, spoorwegen en plaatsen. De kaart toont o.a. de huidige "
                    "loop van de Rijn, de Lek, de Waal en de IJssel en de monding van de Oude Rijn bij Katwijk."),
}

EX = {
"Arbeidsmigratie in India en Nepal": {
 "labels": {"b1": "bron 1: arbeidsmigratie in India en Nepal",
            "b2": "bron 2: Zuid-Zuidmigratie"},
 "text": {"b1": "bron 1\nArbeidsmigratie in India en Nepal\nIndia en Nepal kennen veel binnenlandse arbeidsmigratie. De "
                "meeste arbeidsmigranten komen van het platteland, waar de werkgelegenheid in de landbouw in de afgelopen "
                "20 jaar sterk gedaald is. Een deel van de arbeidsmigranten vertrekt naar het buitenland. Een baan in het "
                "buitenland betaalt in het algemeen beter dan een baan in eigen land. Arbeidsmigranten sturen geld naar "
                "hun familie. Veel families in plattelandsdorpen zijn daardoor sterk afhankelijk geworden van "
                "arbeidsmigratie.\n"
                "Tabel (India | Nepal):\n"
                "aantal inwoners (2020): 1.380.004.385 | 29.136.808\n"
                "aantal internationale arbeidsmigranten (2020): 17.869.492 | 2.599.701\n"
                "% werkenden in de landbouw: in 2000: 59,7%, in 2019: 42,6% | in 2000: 75,3%, in 2019: 64,4%\n"
                "ontvangen internationale geldzendingen (in miljoenen dollars, 2020): 83.149 | 8.108\n"
                "aandeel internationale geldzendingen in het bnp (schatting 2020): 2,9% | 22,6%"},
 "desc": {"b2": "Foto 'Arbeidsmigranten in de Verenigde Arabische Emiraten wachten op de bus om naar hun werk te gaan': "
                "een lange rij bouwvakkers met helmen voor hoge torenflats in aanbouw."},
 "kaarten": [("mz", [2])],
 "q": {
  1: ([W], ["arbeidsmigratie", "verstedelijking", "bevolkingsspreiding", "platteland"],
      "Het effect van binnenlandse arbeidsmigratie op de bevolkingsspreiding in India en Nepal geven."),
  2: ([W], ["geldzendingen", "bnp", "arbeidsmigratie", "tabel lezen", "landen vergelijken"],
      "Twee oorzaken geven waarom het aandeel geldzendingen in het bnp van Nepal groter is dan in India."),
  3: ([W], ["demografisch transitiemodel", "bevolkingsgroei", "arbeidsoverschot", "pushfactoren", "redenering"],
      "Beredeneren hoe de transitiefase van het demografisch transitiemodel bijdraagt aan arbeidsmigratie."),
  4: ([W], ["Zuid-Zuidmigratie", "economische groei", "vestigingsgebieden", "vertrekgebieden", "migratienetwerken"],
      "Uitleggen waarom economische groei in vestigings- en vertrekgebieden tot meer Zuid-Zuidmigratie leidt."),
  5: ([W], ["geldzendingen", "lokale economie", "afhankelijkheid", "coronapandemie", "redenering"],
      "Beredeneren waarom lokale economieën in India en Nepal tijdens de coronapandemie in de problemen kwamen."),
 }},
"Investeringen in het Keniaanse spoor": {
 "labels": {"b3": "bron 3: investeringen in het Keniaanse spoor",
            "b4": "bron 4: spoorlijnen in Kenia"},
 "desc": {"b3": "Foto van de ingang van een spoortunnel met een bord in Chinese tekens en 'NAIROBI-NAIVASHA SGR "
                "CONSTRUCTED BY CCCC'.",
          "b4": "Kaart van Kenia en de buurlanden (Zuid-Sudan, Ethiopië, Somalië, Uganda, Tanzania, Rwanda, Burundi, "
                "Democratische Republiek Congo) met de bestaande spoorlijnen en de door China gefinancierde spoorlijn "
                "van Mombasa via Nairobi (fase 1) naar Naivasha en verder richting Uganda (fase 2). Legenda: spoorlijn, "
                "door China gefinancierde spoorlijn, stad."},
 "links": {7: ["b3", "b4"]},
 "q": {
  6: ([W], ["kolonialisme", "exploitatiekolonie", "vestigingskolonie", "koloniaal patroon"],
      "Aangeven wat voor type kolonie Kenia was."),
  7: ([W], ["koloniaal patroon", "infrastructuur", "grondstoffenexport", "havenstad", "redenering"],
      "Beredeneren waarom de door China aangelegde spoorlijnen ook een koloniaal patroon hebben."),
  8: ([W], ["opkomst van China", "buitenlandse investeringen", "grondstoffen", "afzetmarkt", "dimensies"],
      "Twee economische redenen en een reden vanuit een andere dimensie geven voor Chinese investeringen in Oost-Afrika."),
  9: ([W], ["centrum-periferie", "infrastructuur", "regionale positie", "stelling beargumenteren"],
      "Een argument voor en tegen de stelling geven dat Kenia door de spoorlijnen een centrumpositie in Afrika kan krijgen."),
 }},
"Vikingen op IJsland": {
 "labels": {"b5": "bron 5: de eerste bewoners van IJsland",
            "b6": "bron 6: verspreiding van vulkanisch as door de uitbarsting van de vulkaan Hekla, 1104",
            "b7": "bron 7: zeewatertemperatuur rondom IJsland"},
 "desc": {"b5": "Kaart 'Bodemgebruik in het middeleeuwse IJsland' met de poolcirkel, Reykjavik en de routes van de eerste "
                "Vikingreizen. Legenda: eerste Vikingreizen, weidegrond, actieve vulkaan, nederzetting in 930, "
                "hoogvlakte, gletsjers.",
          "b6": "Kaart van IJsland met de vulkaan Hekla, Reykjavik, de poolcirkel en lijnen van gelijke dikte van de "
                "aslagen (van 20 cm bij Hekla tot 0,2 cm in het noorden). Legenda: actieve vulkaan, dikte van aslagen "
                "in cm.",
          "b7": "Grafiek van de zeewatertemperatuur rondom IJsland (°C, 6-10) van het jaar -100 tot 1900, met de "
                "perioden romeinse warme periode, middeleeuwse koude periode, middeleeuwse warme periode en kleine "
                "ijstijd. De temperatuur daalt na de middeleeuwse warme periode (ongeveer 900-1300) tot rond 7 °C in "
                "de kleine ijstijd."},
 "kaarten": [("eu", [10]), ("kz", [10]), ("pt", [11])],
 "q": {
  10: ([A], ["reliëf", "klimaat", "bodemvorming", "landbouwgrond", "kaart lezen"],
       "Twee fysisch-geografische oorzaken geven waarom het in Noorwegen lastig was om landbouwgrond te maken."),
  11: ([A], ["divergente plaatgrens", "basalt", "hotspot", "effusieve eruptie", "Midden-Atlantische rug"],
       "De plaatbeweging en het gesteente van IJsland noemen en verklaren waarom er zoveel dunne lava wordt geproduceerd."),
  12: ([A], ["vulkanische as", "vulkaanuitbarsting", "bodemvruchtbaarheid", "natuurrisico"],
       "Aangeven waardoor de Vikingboeren op korte termijn hinder en op lange termijn profijt hadden van een uitbarsting."),
  13: ([A], ["landdegradatie", "overbeweiding", "klimaatverandering", "kleine ijstijd", "bodemerosie"],
       "Een natuurlijke en een menselijke oorzaak geven voor de dalende landbouwopbrengsten op IJsland."),
 }},
"Klimaten op de Kreeftskeerkring": {
 "labels": {"b8": "bron 8: klimaten op de Kreeftskeerkring",
            "b9": "bron 9: klimaatdiagrammen van vier plaatsen rond de Kreeftskeerkring"},
 "desc": {"b8": "Kaart 'Het Arabisch Schiereiland en Zuid-Azië' met hoogte in meters (onder zeeniveau, 0 - 200, 200 - 500, "
                "500 - 1.000, 1.000 - 2.000, 2.000 - 5.000, hoger dan 5.000), de Kreeftskeerkring en de plaatsen Yabrin, "
                "Al Hamra, Bhopal en Dhaka.",
          "b9": "Vier klimaatdiagrammen met de maandelijkse neerslag (mm, staafjes) en temperatuur (°C, lijn). Yabrin: "
                "vrijwel geen neerslag, temperatuur van ongeveer 17 °C in de winter tot ruim 35 °C in de zomer. Al "
                "Hamra: vrijwel geen neerslag, iets kleiner temperatuurverschil. Bhopal: regenseizoen van juni tot en "
                "met september (maximum ongeveer 375 mm in juli), warmste maand mei. Dhaka: regenseizoen van ongeveer "
                "mei tot en met oktober met meer neerslag (maximum ongeveer 450 mm), temperatuur het hele jaar hoog."},
 "kaarten": [("kl", [14, 15, 16]), ("mz", [15, 16, 17])],
 "q": {
  14: ([A], ["luchtdruk", "hogedrukgebied", "dalende lucht", "neerslag", "oorzaak-gevolgrelatie"],
       "Met de luchtdrukverdeling uitleggen waarom rond de Kreeftskeerkring in december-februari weinig neerslag valt."),
  15: ([A], ["maritiem klimaat", "moesson", "temperatuurverschil", "klimaatdiagram lezen"],
       "Voor drie klimaatgegevens van plaatsen rond de Kreeftskeerkring de oorzaak geven."),
  16: ([A], ["moesson", "stuwingsregen", "regenschaduw", "continentaliteit", "oorzaak-gevolgrelatie"],
       "Uitleggen waarom in Bhopal in het regenseizoen minder neerslag valt dan in Dhaka."),
  17: ([A], ["zoetwatertekort", "droge tijd", "rivieren", "kaart lezen"],
       "Aangeven welke plaats in de droge tijd wel genoeg zoet water heeft en waardoor."),
 }},
"De ‘boog van ontbossing’ in Brazilië": {
 "labels": {"b10": "bron 10: de ‘boog van ontbossing’ in Brazilië"},
 "desc": {"b10": "Kaart van het Amazonegebied in Brazilië met de deelstaten (o.a. Roraima, Amapá, Pará, Amazonas, Acre, "
                 "Rondônia, Mato Grosso, Tocantins, Maranhão) en de boog van ontbossing. Legenda ontbossing in het "
                 "Amazonegebied: bestaand regenwoud, ontbossing tot 2004, ontbossing na 2004, overig, oorspronkelijke "
                 "grens Amazonegebied, uitbreiding boog van ontbossing (pijlen naar het noorden), grens deelstaten."},
 "kaarten": [("am", [20])],
 "q": {
  18: ([G], ["ontbossing", "toegankelijkheid", "wegenaanleg", "Amazonegebied", "redenering"],
       "Beredeneren dat het toegankelijk maken van het Amazonegebied bijdraagt aan ontbossing."),
  19: ([G], ["landroof", "landgrabbing", "grootgrondbezit", "ontbossing", "redenering"],
       "Beredeneren hoe landroof door grootschalige landbouwbedrijven bijdraagt aan het opschuiven van de boog van ontbossing."),
  20: ([G], ["toekomstscenario's", "beschermd bos", "mijnbouw", "ontbossing", "kaart lezen"],
       "Een toekomstscenario voor het noorden van Pará kiezen en met twee aanwijzingen uit de kaarten onderbouwen."),
 }},
"Paraisópolis, een favela in São Paulo": {
 "labels": {"b11": "bron 11: twee wijken in stadsdistrict Vila Andrade in São Paulo",
            "b12": "bron 12: favela’s in de agglomeratie São Paulo in 2020",
            "b13": "bron 13: sociale kwetsbaarheid in de agglomeratie São Paulo, 2010"},
 "desc": {"b11": "Luchtfoto van de favela Paraisópolis met dicht opeengebouwde zelfbouwwoningen, direct naast een "
                 "luxe hoge woontoren met zwembaden op de balkons en tennisbanen.",
          "b12": "Kaart van de agglomeratie São Paulo met favela's naar aantal woningen per favela (meer dan 10.000, "
                 "3.000 - 10.000, 1.000 - 3.000, 250 - 1.000, 51 - 250, minder dan 51), Paraisópolis, hoofdwegen, "
                 "gemeentegrens São Paulo, het centrum, stedelijke bebouwing en landelijk gebied.",
          "b13": "Kaart van de gemeente São Paulo met de sociale kwetsbaarheid per gebied (onbekend, zeer laag, laag, "
                 "gemiddeld, hoog, zeer hoog), de stadsdistricten en het centrum. Rond het centrum is de kwetsbaarheid "
                 "zeer laag; aan de randen, vooral in het zuiden, hoog tot zeer hoog."},
 "q": {
  21: ([G], ["beeldvorming", "stereotiep beeld", "schaalniveau", "ruimtelijke ongelijkheid", "welvaartsverschillen"],
       "Het begrip voor het beeld noemen, het schaalniveau van bron 11 geven en een voorbeeld van ongelijkheid op een hoger schaalniveau geven."),
  22: ([G], ["favelas", "sloppenwijk", "zelfbouwwijk", "foto interpreteren"],
       "Met een foto aangeven waarom de vertaling 'sloppenwijk' niet van toepassing is op Paraisópolis."),
  23: ([G], ["favelas", "sociale kwetsbaarheid", "ruimtelijke ongelijkheid", "kaart lezen"],
       "Bij drie uitspraken over favela's en sociale kwetsbaarheid in São Paulo aangeven of ze juist of onjuist zijn."),
  24: ([G], ["favelas", "relatieve ligging", "informele sector", "werkgelegenheid", "redenering"],
       "Beredeneren waarom de ligging van Paraisópolis gunstig is voor economische groei in de wijk."),
 }},
"De energietransitie in Den Haag": {
 "labels": {"b14": "bron 14: de energietransitie in Den Haag",
            "b15": "bron 15: buurtprofielen van Geuzen- en Statenkwartier, Moerwijk en Ypenburg in 2022",
            "b16": "bron 16: DataLab"},
 "desc": {"b14": "Kaart 'De wijken Geuzen- en Statenkwartier, Moerwijk en Ypenburg in Den Haag' met de wijkgrenzen en "
                 "de drie wijken: 1 = Geuzen- en Statenkwartier, 2 = Moerwijk, 3 = Ypenburg.",
          "b15": "Tabel met cirkeldiagrammen per wijk (Geuzen- en Statenkwartier | Moerwijk | Ypenburg). Gemiddelde "
                 "waarde koopwoning: €589.713 | €164.066 | €379.523. Woningtype (appartementen, eengezinswoningen, "
                 "anders): 68% appartementen | 90% appartementen | 73% eengezinswoningen. Eigendom (sociale huur, "
                 "particuliere huur, koop, geen gegevens): Moerwijk vooral sociale huur (87%); Geuzen- en "
                 "Statenkwartier en Ypenburg vooral koop. Bouwperiodes (voor 1915, 1916-1945, 1946-1959, 1960-1980, "
                 "1981-2000, 2001-2010, na 2011): Geuzen- en Statenkwartier vooral voor 1915 (55,1%), Moerwijk vooral "
                 "1946-1959 (69,7%), Ypenburg vooral 2001-2010 (69,7%).",
          "b16": "Afbeelding 'Indruk van het DataLab (voorbeeld Laakkwartier)': een kaart van Den Haag met het aantal "
                 "energielabels per wijk, een kaart van het Laakkwartier met per woning de soort energielabel (A t/m "
                 "A++++, B, C, D, E, F, G, geen gegevens), het aantal energielabels (13.278) en het aantal "
                 "energielabels D t/m G (4.320), en staafdiagrammen van de energielabels, het gebouwsubtype en het "
                 "woningtype."},
 "links": {28: ["b16"]},
 "q": {
  25: ([L], ["buurtprofiel", "gentrificatie", "woningkenmerken", "bewonerskenmerken", "tabel lezen"],
       "Drie wijkbeschrijvingen koppelen aan Geuzen- en Statenkwartier, Moerwijk en Ypenburg."),
  26: ([L], ["energietransitie", "warmtenet", "woningdichtheid", "appartementen", "zonnepanelen"],
       "Aangeven waarom Moerwijk geschikt is voor een warmtenet en zonnepanelen er niet genoeg energie opwekken."),
  27: ([L], ["smart city", "duurzame stad", "data", "energietransitie"],
       "Aangeven waarom DataLab aansluit bij de stadsconcepten smart city en sustainable city."),
  28: ([L], ["draagvlak", "burgerparticipatie", "energietransitie", "smart city"],
       "Twee manieren geven waarop DataLab draagvlak bij burgers kan creëren voor energiebeleid."),
 }},
"Water in Nederland, vroeger en nu": {
 "labels": {"b17": "bron 17: Nederland Geologie",
            "b18": "bron 18: de Sint-Elizabethsvloed"},
 "desc": {"b17": "Vier kaarten van de paleogeografie van Nederland: Holoceen / Midden-Holoceen (3850 v. Chr.), Subboreaal "
                 "(1500 v. Chr.), Romeinse tijd (100 n. Chr.) en Middeleeuwen (1500). Legenda afzettingen: tertiaire en "
                 "oudere afzettingen, pleistoceen zand, gestuwd gebied, löss, duin en strandwallen, wadden en slikken, "
                 "riviervlakten en kwelders, veen, ingedijkt overstromingsgebied. Water: rivier, meer. Grenzen: huidige "
                 "landsgrens.",
          "b18": "Kaart '(uit 1927) van de situatie voor de Sint-Elizabethsvloed in 1421' van Zuid-Holland met het land "
                 "binnen de dijken en de wadden en slikken, waaronder de Grote of Zuid-Hollandsche Waard."},
 "kaarten": [("mn", [29])],
 "q": {
  29: ([L], ["paleogeografie", "stroomstelsel", "Rijn", "IJssel", "kaart vergelijken"],
       "Bij drie uitspraken over de vroegere loop van de Rijn en de IJssel aangeven of ze juist of onjuist zijn."),
  30: ([L], ["ontwatering", "vertragingstijd", "piekafvoer", "regiem", "landgebruik"],
       "Een tekst over het effect van ontwatering op de afvoer van rivieren aanvullen."),
  31: ([L], ["noordwesterstorm", "hoogwater", "opstuwing", "overstromingsrisico", "oorzaak-gevolgrelatie"],
       "Uitleggen dat de combinatie van noordwesterstorm en hoogwater nog steeds het overstromingsrisico in de Zuidwestelijke delta beïnvloedt."),
  32: ([L], ["integraal waterbeheer", "ontpoldering", "Ruimte voor de Rivier", "waterberging", "natuurontwikkeling"],
       "Twee redenen geven waarom de ontpoldering van de Biesbosch past binnen het integraal waterbeleid."),
 }},
}
