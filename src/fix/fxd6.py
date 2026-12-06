# Päť rozhodnutí autora (všetko variant A): 1 rovnaké elektróny ako fakt, 2 poschodia namiesto schodov,
# 3 dotyk = odtláčanie aj plné poschodia, 4 Bellov výpočet priznane neukazujeme, 5 elektrón sa po dotyku vráti do oblaku.
import importlib.util, os
_sp = importlib.util.spec_from_file_location('_k', os.path.join(os.path.dirname(__file__), '_k.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
K = _m.loader('fxd6.py')
S = lambda k, sk: (k, sk, None, None)
F = [
# ===== deň 5: poschodia
S(K("Schodíky"), "Poschodia"),
S(K("V atóme sú schody"), "Atóm má poschodia"),
S(K("Všetko okolo teba je z atómov"), "Všetko okolo teba je z atómov. Atóm je maličká guľôčka: v strede má jadro a okolo neho elektróny. Elektróny bývajú na poschodiach. Nižšie poschodie je bližšie k jadru a elektrón má na ňom menej energie. Medzi poschodiami byť nemôže. Keď zoskočí na nižšie poschodie, vyletí z atómu fotón."),
S(K("Energia je to, koľko toho niečo dokáže spraviť"), "Energia je to, koľko toho niečo dokáže spraviť. Kameň pustený z výšky jej má viac než kameň pri zemi. Keď plynom pustíš elektrinu, elektróny v jeho atómoch vyskočia na vyššie poschodie. O chvíľku zoskočia späť. Energiu, ktorú pri zoskoku stratia, odnesie fotón."),
S(K("Nie. Schody v atóme sú stále tie isté"), "Nie. Poschodia v atóme sú stále tie isté, takže farby ostanú."),
S(K("Presne. Viac zoskokov je viac svetla"), "Presne. Viac zoskokov je viac svetla. Poschodia sa nezmenili."),
S(K("Nie. Medzi schodmi stále nič nie je"), "Nie. Medzi poschodiami stále nič nie je, takže čiary ostanú ostré."),
S(K("Atóm má schody a každý zoskok má svoju farbu"), "Atóm má poschodia a každý zoskok má svoju farbu"),
S(K("Piata hviezda. Každá látka má schody inde"), "Piata hviezda. Každá látka má poschodia inde. Preto má každá svoje farby."),
# ===== deň 6: oblak na poschodí, po dotyku sa vráti
S(K("Na 3. deň bol elektrón na dvoch miestach naraz. V atóme"), "Na 3. deň bol elektrón na dvoch miestach naraz. V atóme je na svojom poschodí na veľmi veľa miestach naraz, všade okolo jadra. Preto ho kreslíme ako oblak. Oproti jadru je ten oblak obrovský: keby bolo jadro hrášok uprostred štadióna, oblak by siahal až po tribúny."),
S(K("Keď sa elektrónu niečo dotkne, nájdeš ho celý"), "Keď sa elektrónu niečo dotkne, nájdeš ho celý na jednom mieste, ako bodku na stene na 3. deň. Kde je oblak hustý, nájdeš ho často. Kde je riedky, skoro nikdy. Jadro ho však drží pri sebe, a tak sa elektrón hneď zase rozprestrie do oblaku."),
S(K("Šiesta hviezda. Schod hovorí"), "Šiesta hviezda. Vyššie poschodie je väčší oblak ďalej od jadra."),
# ===== deň 7: plné poschodia a odtláčanie
S(K("Tvoja ruka aj stolička sú z atómov"), "Tvoja ruka aj stolička sú z atómov a každý atóm má navonku oblak elektrónov. Elektróny sa navzájom odtláčajú. A navyše sa oblaky dvoch atómov nedajú natlačiť do seba. Ten odpor cítiš ako dotyk."),
S(K("Na jeden schod sa zmestí len pár elektrónov"), "Na jedno poschodie sa zmestí len pár elektrónov"),
S(K("Je to pravidlo prírody a platí pre všetky elektróny"), "Je to pravidlo prírody a platí pre všetky elektróny: na jedno poschodie sa ich zmestí len pár. Na prvé dva, na druhé osem. Keď je poschodie plné, ďalší elektrón musí o poschodie vyššie."),
S(K("Keď tlačíš ruku do stoličky"), "Keď tlačíš ruku do stoličky, elektróny ruky by sa museli zmestiť na poschodia atómov stoličky. Tie sú už plné. Museli by vyskočiť o poschodie vyššie a na to treba veľa energie. Toľko sily v ruke nemáš. Preto stolička neustúpi."),
S(K("Druhy atómov sa líšia tým, koľko majú elektrónov"), "Druhy atómov sa líšia tým, koľko majú elektrónov. Atóm vodíka má jeden. Atóm hélia dva a prvé poschodie je plné. Atóm lítia má tri, a ten tretí už musí na druhé poschodie. Chemici podľa toho zoradili všetky druhy atómov do tabuľky. Nový riadok sa v nej začína tam, kde sa začalo nové poschodie."),
S(K("Keď hviezda ako Slnko dohorí"), "Keď hviezda ako Slnko dohorí, jej vlastná gravitácia ju stlačí do gule veľkej ako Zem. Ďalej sa stlačiť nedá: všetky poschodia má plné elektrónov a tie sa na seba natlačiť nedajú. Takej hviezde sa hovorí biely trpaslík."),
# ===== deň 11: výpočet priznane neukazujeme
S(K("Strelku častice sa dá merať v troch rôznych smeroch"), "Strelka častice sa dá merať v troch rôznych smeroch. Predstav si ich ako tri otázky a na každú častica odpovie áno alebo nie. Keď dostanú obe častice rovnakú otázku, odpovedia vždy opačne. To vieme zo včera. Bell sa spýtal: čo keď dostanú rôzne otázky?"),
S(K("Keby boli častice ako rukavice, každá by si niesla hotový plán"), "Keby boli častice ako rukavice, každá by si niesla hotový plán: odpovede na všetky tri otázky. Bell spočítal, čo by z toho vyplývalo, keď dostanú náhodné, často rôzne otázky. Jeho výpočet tu neukážeme, len výsledok: z 900 pokusov by častice s plánom odpovedali opačne aspoň 500-krát. Skutočné častice odpovedia opačne len 450-krát. Hotový plán teda nemajú."),
# ===== deň 13: náboj a dotyk
S(K("Elektrón a protón majú elektrický náboj"), "Druhá zo štyroch síl je elektrická. Pôsobí medzi časticami, ktoré majú náboj: elektrón má záporný, protón kladný. Rovnaké náboje sa odtláčajú, opačné priťahujú. V bežných veciach je kladných aj záporných rovnako, a tak sa ich sily navonok vyrušia. Gravitácia sa nevyruší nikdy: každý kúsok Zeme ťahá a všetko sa sčíta."),
S(K("Zblízka sa náboje nevyrušia úplne"), "Elektróny sa odtláčajú, lebo majú rovnaký náboj. Aj to si na 7. deň cítil ako dotyk. Tá istá sila drží elektróny pri jadre a atómy pri sebe. Magnetická sila je jej súčasť: vzniká, keď sa náboje hýbu. V magnete sa elektróny hýbu usporiadane, preto sa jeho sila nevyruší. Fyzici to celé volajú elektromagnetizmus."),
# ===== deň 14: rovnaké elektróny ako fakt
S(K("Celý vesmír vypĺňa niečo neviditeľné, čomu fyzici hovoria pole"), "Celý vesmír vypĺňa niečo neviditeľné, čomu fyzici hovoria pole. Nemyslia tým pole s obilím. Predstav si ho ako hladinu vody, ktorá je všade. Každý elektrón je jedna vlnka na tejto hladine. Vlnky na vode bývajú veľké aj malé. Vlnky tohto poľa nie: každá je presne rovnaká. Z obrázka s vodou to nevidno, vychádza to až z výpočtov. Preto sú všetky elektróny úplne rovnaké."),
S(K("Presne. Pole elektrónov sa vie zavlniť len jedným spôsobom"), "Presne. Všetky elektróny sú vlnky jedného poľa a nelíšia sa ničím."),
# ===== deň 16: chvenie nie je menšia vlnka
S(K("Vlnka je častica: dá sa spočítať a niekam letí"), "Vlnka je častica: dá sa spočítať a niekam letí. Chvenie vlnka nie je. Hladina sa pri ňom len nepatrne trasie na mieste a spočítať sa na nej nedá nič. Pole sa takto trasie stále, aj keď v ňom nie je žiadna častica. Zastaviť sa to nedá ničím."),
# ===== dni 17 a 18: poschodia
S(K("Sedemnásta hviezda. Koľko energie treba elektrónu"), "Sedemnásta hviezda. Koľko energie treba elektrónu v kremíku dodať, aby sa uvoľnil, vypočítala kvantová fyzika z poschodí z 5. dňa."),
S(K("Na 5. deň elektrón v atóme vyskočil na vyšší schod"), "Na 5. deň elektrón v atóme vyskočil na vyššie poschodie a pri zoskoku vyletel fotón. V laseri čaká veľa atómov s elektrónom na vyššom poschodí. Keď okolo takého atómu preletí fotón, elektrón zoskočí a vyletí druhý fotón, úplne rovnaký: má rovnakú farbu aj smer. Z jedného sú dva, z dvoch štyri."),
S(K("Laser je trubica plná atómov"), "Laser je trubica plná atómov a na oboch koncoch má zrkadlo. Elektrina v nej stále dvíha elektróny na vyššie poschodie. Fotóny, ktoré letia pozdĺž trubice, sa odrážajú medzi zrkadlami tam a späť a cestou vyrábajú ďalšie kópie. Jedno zrkadlo časť svetla prepúšťa von. To je laserový lúč."),
# kolo 9
S(K("Gravitácia sa nedá zrušiť"), "Elektrická sila sa navonok vyruší. Gravitácia nie."),
S(K("Čo ak si častice cestou nejako odkážu"), "Čo ak si častice cestou nejako odkážu, na čo sa ich pýtajú? Žiadny odkaz nemôže letieť rýchlejšie než svetlo. Fyzici preto vybrali otázky náhodne až v poslednej chvíli, keď boli častice tak ďaleko od seba, že by odkaz nestihol doletieť. Výsledok ostal rovnaký. V roku 2022 za to bola Nobelova cena."),
S(K("Elektróny sa odtláčajú, to vieš z 13. dňa"), "Elektróny sa odtláčajú, to vieš z 13. dňa. V silnom chlade sa však atómy látky skoro nehýbu. Elektrón ich cestou trochu pritiahne k sebe a to miesto potom pritiahne druhý elektrón. Tak vzniknú dvojice. Všetky dvojice tečú zladene ako jedna rieka. Náraz by musel zabrzdiť všetky naraz, a na to nemá silu."),
S(K("Atómy rôznych látok sa líšia len počtom súčiastok"), "Atómy rôznych látok sa líšia len počtom súčiastok. Atóm uhlíka má 6 protónov a 6 elektrónov, atóm zlata po 79. Protóny, neutróny aj elektróny sú pritom v oboch úplne rovnaké."),
S(K("Nie. Atómy nie sú tvrdé guľky"), "Nie. Atómy do seba ako guľky nenarazia. Zastavia ťa ich elektróny."),
]
