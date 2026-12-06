# Prepis po čítaní očami čitateľa: dni 13–16. Zatiaľ len slovenčina.
import importlib.util, os
_sp = importlib.util.spec_from_file_location('_k', os.path.join(os.path.dirname(__file__), '_k.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
K = _m.loader('fxd4.py')
S = lambda k, sk: (k, sk, None, None)
F = [
# ===== deň 13
S(K("Elektrická a magnetická sila sú oproti gravitácii obrovské"), "Celá Zem ťahá magnetku dole gravitáciou. Magnetka sa drží chladničky magnetickou silou a vyhrá. Maličký magnet teda pretlačí celú planétu. Gravitáciu cítiš len preto, že Zem je taká obrovská.<span hidden>"),
S(K("Elektrický náboj je kladný alebo záporný"), "Elektrón a protón majú elektrický náboj: elektrón záporný, protón kladný. Opačné náboje sa priťahujú a navonok sa vyrušia. V bežných veciach je oboch rovnako, preto ťa stôl elektricky nepriťahuje. V magnete sú elektróny usporiadané tak, že sa ich sila nevyruší. Gravitácia sa nevyruší nikdy: každý kúsok Zeme ťahá a všetko sa sčíta."),
S(K("Silná sila drží pokope kvarky a celé jadro atómu"), "Tretia sila drží pokope kvarky v protóne a protóny v jadre. Je najsilnejšia zo všetkých, preto sa volá silná. Štvrtá vie premeniť neutrón na protón a volá sa slabá, hoci aj ona je oveľa silnejšia než gravitácia. Obe siahajú len na šírku jadra, preto ich v bežnom živote necítiš."),
S(K("Pretri hrebeň o vlasy a priblíž ho k útržku papiera"), "Pretri hrebeň o vlasy a priblíž ho k útržku papiera. Papierik vyskočí hore. Trením sa na hrebeň dostalo trochu elektrónov navyše. Ten kúsok náboja pretlačí gravitáciu celej planéty."),
S(K("Trenie, dotyk, svetlo, svaly aj mobil fungujú"), "Zblízka sa náboje nevyrušia úplne, a tak sila medzi nimi drží pokope atómy aj veci. Vďaka nej fungujú dotyk, trenie, svaly aj mobil. Magnetická sila je jej súčasť: vzniká, keď sa náboje hýbu. Fyzici ich preto berú ako jednu silu a volajú ju elektromagnetizmus."),
S(K("Presne. Kladný a záporný náboj sa vyrušia"), "Presne. Kladný a záporný náboj sa navonok vyrušia. Gravitácia sa nevyruší nikdy."),
# ===== deň 14
S(K("Celý vesmír vypĺňa niečo neviditeľné, čomu fyzici hovoria pole"), "Celý vesmír vypĺňa niečo neviditeľné, čomu fyzici hovoria pole. Nemyslia tým pole s obilím. Predstav si ho ako hladinu vody, ktorá je všade. Od vody sa líši jednou vecou: vie sa zavlniť len vždy rovnakou vlnkou, nikdy väčšou ani menšou. Každá taká vlnka je jeden elektrón. Preto sú všetky elektróny rovnaké."),
S(K("Fyzici slovom pole myslia niečo neviditeľné"), "Pole poznáš od magnetu: okolo magnetu niečo je, hoci to nevidíš, a kovová spinka to cíti. Tomu sa hovorí magnetické pole. Pole elektrónov je rovnako neviditeľné, ale nie je len okolo jednej veci. Je všade, v celom vesmíre, aj tam, kde žiadny elektrón nie je."),
S(K("Pole sa nevie zavlniť ľubovoľne málo"), "Pol vlnky sa v poli spraviť nedá. Buď v ňom vlnka je, alebo nie je. Jedna vlnka je jeden elektrón, dve vlnky sú dva elektróny. Preto sa elektróny dajú počítať po kusoch. Každý iný druh častíc má svoje vlastné pole."),
S(K("V obrovskom prístroji fyzici zrazia dva protóny"), "V obrovskom prístroji fyzici zrazia dva protóny veľkou rýchlosťou. Zo zrážky vyletia stovky nových častíc, ktoré tam predtým neboli. Energia zrážky rozvlnila polia a vznikli v nich nové vlnky."),
S(K("Anténa rozvlní elektrické a magnetické pole"), "Aj svetlo má svoje pole a fotón z 1. dňa je jeho vlnka. Anténa Wi-Fi robí vlnky v tom istom poli a mobil ich zachytí. Oči ich nevidia, lebo majú oveľa menej energie než fotóny svetla."),
S(K("Nie. Dve guľôčky by sa dali rozoznať"), "Nie. Dve guľôčky sa vždy trošku líšia. Dva elektróny sa nelíšia ničím."),
S(K("Presne. Pole je jedno, a preto sú všetky jeho vlnky rovnaké"), "Presne. Pole elektrónov sa vie zavlniť len jedným spôsobom, preto sú všetky rovnaké."),
S(K("Štrnásta hviezda a koniec druhého týždňa"), "Štrnásta hviezda a koniec druhého týždňa. Každý druh častíc má svoje pole."),
# ===== deň 15
S(K("Elektrón a pozitrón sa pri stretnutí navzájom zničia"), "Elektrón a pozitrón sú dve opačné vlnky v tom istom poli. Keď sa stretnú, vyrovnajú sa ako kopček a jamka na vode a obe zmiznú. Nestratí sa však nič: ich hmota sa zmení na energiu a odletí ako fotóny. Že sa hmota vie zmeniť na energiu, hovorí Einsteinov vzorec E = mc²."),
S(K("Fyzik Paul Dirac napísal rovnicu pre elektrón"), "Fyzik Paul Dirac napísal rovnicu pre elektrón. Vyšlo mu z nej, že musí existovať aj jeho opak. O pár rokov ho Carl Anderson našiel. Fotil stopy, ktoré častice nechávajú v hmle medzi pólmi magnetu. Magnet stáča kladné častice na jednu stranu a záporné na druhú. Jedna stopa vyzerala ako od elektrónu, len sa stáčala naopak."),
S(K("Pacient dostane látku, ktorá vysiela pozitróny"), "Pacient dostane cukor, ktorý vysiela pozitróny. Nádor spotrebuje viac cukru než zdravé tkanivo, takže sa ho v ňom nazbiera najviac. Každý pozitrón narazí na elektrón a obe častice zaniknú. Odletia dva fotóny opačnými smermi. Prístroj ich zachytí a vypočíta, odkiaľ prileteli."),
# ===== deň 16
S(K("V krabici ostanú polia zo 14. dňa"), "V krabici ostanú polia zo 14. dňa. Tie sa odstrániť nedajú. A nie sú úplne pokojné: stále sa trošku chvejú. Dá sa to dokonca zmerať."),
S(K("Predstav si hladinu, na ktorej nie je ani jedna vlna"), "Vlnka je častica: dá sa spočítať a niekam letí. Chvenie je niečo menšie. Hladina sa pri ňom len nepatrne trasie na mieste a žiadna vlnka z toho nevznikne. Pole sa takto trasie stále, aj keď v ňom nie je žiadna častica. Zastaviť sa to nedá ničím."),
S(K("Dve platne sa v prázdnote pritiahnu"), "Dve platne sa v prázdne pritlačia k sebe"),
S(K("Medzi dve platne tesne pri sebe sa zmestia len krátke vlnky poľa"), "Daj do prázdna dve kovové platne tesne k sebe. Medzi nimi má pole málo miesta a chveje sa menej než vonku. Zvonku je chvenia viac, a tak platne tlačí k sebe. Je to nepatrná sila. Fyzik Casimir ju predpovedal a neskôr ju presne zmerali."),
S(K("Najmenšie súčiastky sa kvôli tomu lepia"), "Najmenšie súčiastky v mobile sa kvôli tej sile lepia"),
S(K("V maličkých strojčekoch v mobile sú súčiastky"), "V mobile sú súčiastky tenšie než vlas, napríklad maličké pružinky, ktoré zisťujú, ako mobil držíš. Sú tak tesne pri sebe, že ich tá istá sila vie pritlačiť dokopy a zlepiť. Inžinieri s ňou musia pri návrhu počítať."),
S(K("Polia v najnižšom stave, nikdy úplne pokojné"), "Polia, ktoré sa stále trošku chvejú"),
S(K("Presne. Prázdno je pole bez vlniek, nie nič"), "Presne. Prázdno nie je nič. Sú v ňom polia a tie sa stále trošku chvejú."),
]
