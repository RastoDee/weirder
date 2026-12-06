# Opravy po 21. kole (oba čitatelia). Zatiaľ len slovenčina.
import importlib.util, os
_sp = importlib.util.spec_from_file_location('_k', os.path.join(os.path.dirname(__file__), '_k.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
K = _m.loader('fxf3.py')
S = lambda k, sk: (k, sk, None, None)
F = [
# --- deň 14: bez struny (struna patrí až 31. dňu)
S(K("Celý vesmír vypĺňa niečo neviditeľné"), "Celý vesmír vypĺňa niečo neviditeľné, čomu fyzici hovoria pole. Nemyslia tým pole s obilím. Predstav si ho ako hladinu, ktorá je všade. Každý elektrón je vlnenie na tejto hladine. Všetky elektróny vesmíru sú vlnenie jedného a toho istého poľa, nie zvlášť vyrobené kúsky. Preto majú presne rovnakú hmotnosť aj náboj."),
# --- deň 15
S(K("Opak elektrónu sa volá pozitrón. Váži rovnako"), "Opak elektrónu sa volá pozitrón. Váži rovnako ako elektrón, ale má opačný náboj. Hmote z takýchto častíc sa hovorí antihmota. V banáne je veľa draslíka. Slabá sila z 13. dňa vie meniť neutrón na protón aj naopak. Keď v atóme draslíka premení protón na neutrón, vyletí pozitrón."),
# --- deň 20: dvojice
S(K("V obyčajnom drôte elektróny narážajú"), "V obyčajnom drôte elektróny narážajú do atómov ako ľudia v preplnenej chodbe a drôt sa zohreje. V supravodiči sa v chlade elektróny spoja do dvojíc, hoci sa odtláčajú. Je to ako na matraci: prvý elektrón pritiahne kladné jadrá a spraví tak jamku. Kým do nej dorazí druhý, prvý je už ďaleko a neodtlačí ho."),
S(K("Aj v kove majú elektróny poschodia"), "Aj v kove sa elektróny radia na poschodia ako v atóme na 7. deň. To pravidlo platí pre každý elektrón. Dvojica však nie je elektrón a pre ňu neplatí, aj to je pravidlo prírody. V chlade všetko klesne čo najnižšie, ako guľka do jamy. Všetky dvojice sa preto natlačia na to isté poschodie, teda robia presne ten istý pohyb. Náraz by musel jednu z celku vytrhnúť, a na to atómy v chlade nemajú energiu."),
# --- deň 22
S(K("Tri qubity sú naraz v ôsmich kombináciách"), "Každá z ôsmich kombinácií je jedna odpoveď a má svoju vlnu. Skúška kľúča, naraz pre všetky, otočí správnej vlne kopček na jamku. Potom počítač preklopí každú vlnu cez priemernú výšku všetkých. Jamka bola hlboko pod priemerom, a tak vyskočí vysoko nad neho. Ostatné boli tesne nad ním, a tak klesnú len trochu. Po pár kolách meranie ukáže skoro isto správnu. Pri milióne odpovedí stačí asi tisíc kôl."),
# --- deň 23
S(K("Odkopírovať časticu by znamenalo zistiť"), "Fyzici dokázali, že dokonalú kópiu neznámej strelky nevie spraviť žiadny prístroj. Laser z 18. dňa fotóny kopíruje, ale popri kópiách z neho vždy vyletia aj náhodné fotóny a tie neznámu strelku pokazia. Zistiť ju meraním tiež nejde: prístroj povie len po smere, alebo proti, a pri šikmej strelke je to náhoda."),
S(K("Odosielateľ a príjemca majú každý polovicu"), "Odosielateľ a príjemca majú každý polovicu previazaného páru. Odosielateľ sa spýta svojej polovice a prenášanej častice spolu dvoch vecí: mierite zhora-dole rovnako, alebo opačne? A spredu-dozadu? Kam mieri ktorá, sa tým nedozvie. Podľa výpočtu potom príjemcova častica mieri ako pôvodná, len možno otočená o pol otáčky. Ako, prezradia tie dve odpovede. Bez správy s nimi príjemca nevie nič."),
# --- deň 26
S(K("Na 16. deň si zistil, že pole sa chveje aj v úplnom prázdne"), "Na 16. deň si zistil, že pole sa chveje aj v úplnom prázdne. Chveje sa aj pri horizonte čiernej diery. Hawking vypočítal, že čierna diera z toho chvenia vytrhne dvojice skutočných častíc. Jedna vznikne tesne za horizontom a spadne dnu. Druhá tesne pred ním a môže odletieť preč. Odlietajúce častice sú slabé žiarenie."),
# --- deň 31
S(K("Jeden nápad, ako spojiť včerajšie dve teórie"), "Jeden nápad, ako spojiť včerajšie dve teórie: najmenšie kúsky všetkého nie sú body ani vlnky, ale nepredstaviteľne malé kmitajúce strunky. Z nich by sa skladali aj polia zo 14. dňa."),
S(K("Struna gitary vie zahrať rôzne tóny podľa toho, ako kmitá"), "Struna gitary vie zahrať rôzne tóny podľa toho, ako kmitá. Podľa tejto teórie sú všetky strunky rovnaké a líšia sa len tým, ako kmitajú. Strunka, ktorá kmitá jedným spôsobom, je elektrón. Keď kmitá inak, je to kvark. Je to pekná myšlienka. Dôkaz pre ňu neexistuje."),
S(K("Vlnky polí na seba pôsobia vždy v jednom bode"), "Vlnky polí na seba pôsobia v jednom bode. Z 8. dňa vieš, že pri presnom mieste môže byť rýchlosť obrovská. Vo výpočte sa tak objavia obrovské energie. Elektrickej sile to nevadí, tá závisí len od náboja. Gravitácia závisí od energie, takže s ňou rastie a výpočet utečie do nekonečna. Strunky sa nedotknú v bode, ale na kúsku, a také obrovské energie nevzniknú."),
]
