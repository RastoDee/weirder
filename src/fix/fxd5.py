# Prepis po čítaní očami čitateľa: dni 17–20. Zatiaľ len slovenčina.
import importlib.util, os
_sp = importlib.util.spec_from_file_location('_k', os.path.join(os.path.dirname(__file__), '_k.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
K = _m.loader('fxd5.py')
S = lambda k, sk: (k, sk, None, None)
F = [
# ===== deň 17
S(K("Fotky, hudba aj táto appka sú zapísané"), "Fotky, hudba aj táto appka sú zapísané ako dlhé rady núl a jednotiek. Niečo ich musí zapínať a vypínať."),
S(K("Koľko prepínačov má čip v tvojom mobile?"), "Koľko vypínačov je v tvojom mobile?"),
S(K("Volajú sa tranzistory. Sú vyrobené z kremíka"), "Volajú sa tranzistory a sú z kremíka, látky, ktorá sa vyrába z piesku. Každý tranzistor vie prúd pustiť alebo zastaviť, ako vypínač svetla. Nemá však žiadnu páčku. Prepína ho elektrina."),
S(K("V kove sa elektróny hýbu voľne"), "Elektrický prúd sú elektróny, ktoré tečú látkou. V kove tečú voľne, preto kov vedie prúd vždy. V skle sú elektróny pevne pri svojich atómoch, preto sklo prúd nevedie nikdy. V kremíku sú tiež pri atómoch, ale stačí im dodať trošku energie a uvoľnia sa."),
S(K("Keď sa na tranzistor privedie napätie"), "Tranzistor má tri drôtiky. Dvoma tečie prúd, tretí je kohútik. Keď na kohútik pustíš elektrinu, elektróny v kremíku sa uvoľnia a prúd tečie. Keď ju vypneš, prúd sa zastaví. Tečie znamená jednotku, netečie znamená nulu."),
S(K("Prvý tranzistor vyrobili v roku 1947"), "Prvý tranzistor vyrobili v roku 1947 fyzici, ktorí kremík a podobné látky skúmali pomocou kvantovej fyziky. Bol veľký ako dlaň. Dnes je tranzistor tisíckrát tenší než vlas a na čip veľký ako necht sa ich zmestia miliardy."),
S(K("Keď ťukneš na displej, tranzistory sa prepnú"), "Keď ťukneš na displej, tranzistory sa prepnú miliardykrát, kým sa obrazovka pohne. Aj táto veta k tebe prišla ako rad núl a jednotiek."),
S(K("Prečo sa čipy robia z kremíka a nie z medi?"), "Prečo sa čipy robia z kremíka a nie z kovu?"),
S(K("Kremík sa dá zapínať a vypínať"), "Kremík vie prúd pustiť aj zastaviť"),
S(K("Kremík vedie prúd lepšie než meď"), "Kremík vedie prúd lepšie než kov"),
S(K("Nie. Rozhoduje, že kremík sa dá vypnúť"), "Nie. Rozhoduje, že kremík vie prúd aj zastaviť. Kov ho vedie stále."),
S(K("Presne. Vypínač potrebuje látku, ktorá vie prúd viesť aj neviesť"), "Presne. Vypínač potrebuje látku, ktorá vie prúd pustiť aj zastaviť."),
S(K("Nie. Meď vedie prúd oveľa lepšie"), "Nie. Kov vedie prúd oveľa lepšie. Práve preto sa nedá vypnúť."),
S(K("Sedemnásta hviezda. Bez kvantovej fyziky"), "Sedemnásta hviezda. Koľko energie treba elektrónu v kremíku dodať, aby sa uvoľnil, vypočítala kvantová fyzika zo schodov z 5. dňa."),
# ===== deň 18
S(K("Fotón preletí okolo atómu, ktorý má energiu navyše"), "Na 5. deň elektrón v atóme vyskočil na vyšší schod a pri zoskoku vyletel fotón. V laseri čaká veľa atómov s elektrónom na vyššom schode. Keď okolo takého atómu preletí fotón, elektrón zoskočí a vyletí druhý fotón, úplne rovnaký: má rovnakú farbu aj smer. Z jedného sú dva, z dvoch štyri."),
S(K("Každý atóm v žiarovke vyšle fotón inokedy"), "V žiarovke vyšle každý atóm fotón sám od seba, inokedy a iným smerom než ostatné. Fotóny baterky preto letia každý trochu inam a lúč sa po pár metroch rozíde."),
S(K("Laser má na oboch koncoch zrkadlo"), "Laser je trubica plná atómov a na oboch koncoch má zrkadlo. Elektrina v nej stále dvíha elektróny na vyšší schod. Fotóny, ktoré letia pozdĺž trubice, sa odrážajú medzi zrkadlami tam a späť a cestou vyrábajú ďalšie kópie. Jedno zrkadlo časť svetla prepúšťa von. To je laserový lúč."),
# ===== deň 19
S(K("Vodík je vo vode a tvoje telo je prevažne voda"), "Na 10. deň bola častica ako maličká strelka kompasu. Jadro vodíka je presne taká strelka: maličký magnet. Vodík je vo vode a tvoje telo je prevažne voda. Prístroj tie strelky rozkýve a počúva, ako sa vracajú späť."),
S(K("Jadro vodíka má vlastnosť, ktorej fyzici hovoria spin"), "Je to vlastnosť, s ktorou sa častica rodí, tak ako sa rodí s nábojom. Fyzici jej hovoria spin. Hlbší dôvod nepozná nikto. Bežne mieria strelky v tvojom tele každá inam, preto ty sám magnet nie si."),
S(K("Silný magnet v prístroji maličké magnety v tele natočí"), "Silný magnet v prístroji strelky trochu zrovná, ako Zem zrovnáva strelku kompasu. Krátky rádiový signál ich vykloní nabok. Keď sa vracajú späť, samy vysielajú slabý rádiový signál. Vo vode sa vracajú pomalšie než v tuku. Z toho rozdielu počítač poskladá obraz."),
S(K("Fyzici zistili, že jadrá atómov v magnete odpovedajú"), "Fyzici najprv zistili, že látka vložená do silného magnetu odpovie na rádiový signál vlastným signálom. Chemici tak desaťročia zisťovali, z čoho látky sú. Až potom niekomu napadlo položiť do magnetu človeka."),
S(K("Jadrá vodíka v tele sú maličké magnety a prístroj podľa nich nakreslí obraz"), "Jadrá vodíka v tele sú maličké magnety a prístroj podľa nich nakreslí obraz"),
# ===== deň 20
S(K("Žiadne lanká, žiadny ventilátor"), "Žiadne lanká, žiadny ventilátor. Stačí kúsok zvláštnej keramiky a poriadna zima."),
S(K("Dá sa poslať prúd drôtom úplne bez strát?"), "Magnet položíš nad schladenú keramiku a pustíš ho. Čo spraví?"),
S(K("Nie, vždy sa niečo stratí teplom"), "Spadne na ňu"),
S(K("Áno, v niektorých látkach po schladení"), "Ostane visieť vo vzduchu"),
S(K("Áno, ak je drôt dosť hrubý"), "Prilepí sa k nej"),
S(K("Odpor je to, čo brzdí elektrický prúd"), "Odpor je to, čo brzdí elektrický prúd a mení ho na teplo. V týchto látkach prúd tečie roky a nič sa nestratí. Volajú sa supravodiče. A magnet sa nad nimi vznáša."),
S(K("Pri veľkom chlade sa elektróny spoja do dvojíc"), "Elektróny sa odtláčajú, to vieš z 13. dňa. V silnom chlade sa však atómy kovu skoro nehýbu. Elektrón, ktorý medzi nimi preletí, ich trochu pritiahne k sebe, a to miesto potom pritiahne druhý elektrón. Tak vzniknú dvojice. Dvojice tečú všetky spolu a nárazy do atómov ich nezastavia."),
S(K("Fyzik Onnes chladil ortuť na teplotu blízku"), "Fyzik Onnes v roku 1911 chladil ortuť na mínus 269 stupňov. Chladnejšie sa už skoro nedá: najnižšia možná teplota je mínus 273. Odpor ortuti naraz spadol na nulu. Prúd pustený do krúžku z takej látky potom tiekol roky bez batérie."),
S(K("Supravodiče sú v nemocniciach"), "Preto sa magnet vznáša a vlak tiež"),
S(K("Silný magnet vo včerajšom prístroji je cievka"), "Keď k supravodiču priblížiš magnet, rozbehne sa v ňom prúd. Prúd robí magnetickú silu, to vieš z 13. dňa. Tá sila magnet odtláča. A keďže sa prúd v supravodiči nikdy nezastaví, odtláča ho stále. V Japonsku takto nadnášajú vlak, ktorý prekonal 600 kilometrov za hodinu."),
S(K("Spoja sa do dvojíc a hýbu sa ako jeden celok"), "Spoja sa do dvojíc a tečú spolu bez strát"),
S(K("Presne. Taký celok jeden náraz nezastaví"), "Presne. Dvojice tečú všetky spolu a nárazy do atómov ich nezastavia."),
S(K("Niektoré látky po veľkom schladení vedú prúd úplne bez strát"), "Niektoré látky po veľkom schladení vedú prúd úplne bez strát a magnet sa nad nimi vznáša"),
S("Dá sa niečo vznášať bez triku?", "Dá sa niečo vznášať bez triku?"),
]
