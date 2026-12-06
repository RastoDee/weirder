# Opravy po 20. kole (oba čitatelia). Zatiaľ len slovenčina.
import importlib.util, os
_sp = importlib.util.spec_from_file_location('_k', os.path.join(os.path.dirname(__file__), '_k.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
K = _m.loader('fxf2.py')
S = lambda k, sk: (k, sk, None, None)
F = [
# --- deň 11 (drobnosti)
S(K("Keby boli častice ako rukavice, každá by mala hotový plán"), "Keby boli častice ako rukavice, každá by mala hotový plán, napríklad „po smere, po smere, proti“ na otázky 1, 2, 3. Dvojča musí mať plán opačný: „proti, proti, po smere“. Opačne potom odpovedia pri dvojiciach otázok 1-1, 2-2, 3-3, 1-2 a 2-1. To je päť z deviatich, teda asi 500 z 900. Pri inom pláne rovnako alebo viac. Skutočné častice odpovedia opačne len 450-krát."),
S(K("Odpovede častíc nie sú vopred dané, takže ich nemôže poznať"), "Odpovede častíc nie sú vopred dané, takže ich nemôže poznať nikto na svete. Z ich odpovedí „po smere“ a „proti“ sa dajú poskladať náhodné čísla. Používajú sa na tajné heslá, ktoré sa nedajú uhádnuť."),
# --- deň 14: prečo sú všetky elektróny rovnaké
S(K("Celý vesmír vypĺňa niečo neviditeľné"), "Celý vesmír vypĺňa niečo neviditeľné, čomu fyzici hovoria pole. Nemyslia tým pole s obilím. Predstav si ho ako hladinu, ktorá je všade. Každý elektrón je vlnenie na tejto hladine. Pole sa pritom správa ako naladená struna: zaznieť vie hlasno či ticho, ale vždy rovnakým tónom. Ten tón je hmotnosť elektrónu. Preto majú všetky elektróny presne rovnakú hmotnosť."),
S(K("Nie. Dve guľôčky sa vždy trošku líšia"), "Nie. Dva kamienky sa vždy trošku líšia. Dva elektróny sa nelíšia ničím."),
# --- deň 15
S(K("Opak elektrónu sa volá pozitrón. Váži rovnako"), "Opak elektrónu sa volá pozitrón. Váži rovnako ako elektrón, ale má opačný náboj. Hmote z takýchto opačných častíc sa hovorí antihmota. Banán občas jeden pozitrón vyšle: slabá sila z 13. dňa vie meniť neutrón na protón aj naopak. Keď v atóme draslíka premení protón na neutrón, vyletí pozitrón."),
S(K("Elektrón má záporný náboj, pozitrón kladný. Vo všetkom"), "Elektrón má záporný náboj, pozitrón kladný. Hmotnosť majú presne rovnakú. Opačné majú aj niekoľko ďalších, menej známych vlastností, podobných náboju. Preto majú svoj opak aj častice bez náboja. Na antihmote nie je nič temné ani záhadné."),
S(K("Elektrón a protón majú opačný náboj, inak sú však úplne iné"), "Elektrón a protón majú opačný len náboj. V ostatných vlastnostiach sa nevyrušia, a tak sa len priťahujú a tvoria atóm. Elektrón a pozitrón majú opačný náboj aj všetky tie ďalšie vlastnosti. Keď sa stretnú, tieto vlastnosti sa sčítajú na nulu a z častíc ostane len ich energia. Tá odletí ako fotóny. Že sa hmota vie zmeniť na energiu, hovorí vzorec E = mc²."),
# --- deň 20
S(K("Elektróny nemôžu robiť všetky presne to isté"), "Aj v kove majú elektróny poschodia ako v atóme na 7. deň a na každé sa zmestí len pár. Pre dvojice toto pravidlo neplatí. V chlade všetko klesne čo najnižšie, ako guľka do jamy. Všetky dvojice sa preto natlačia na jedno, najnižšie poschodie a pohybujú sa presne rovnako, ako jeden celok. Aby náraz jednu zabrzdil, musel by ju z celku vytrhnúť. Na to treba energiu, ktorú atómy v chlade nemajú."),
# --- deň 22
S(K("Na 3. deň elektrón dopadol na stenu ako jedna bodka. S qubitom"), "Na 3. deň elektrón dopadol na stenu ako jedna bodka. S qubitom je to rovnaké: keď ho zmeriaš, ukáže buď nulu, alebo jednotku. Na konci dostaneš vždy len jednu odpoveď. Trik je, aby to bola správna. Počítač ju vopred nepozná, vie ju len rozpoznať, ako keď skúšaš, či kľúč pasuje."),
S(K("Správna odpoveď sa zosilní, zlé zoslabnú"), "Správna vlna vyskočí najvyššie"),
S(K("Tri qubity sú naraz v ôsmich kombináciách"), "Tri qubity sú naraz v ôsmich kombináciách núl a jednotiek. Každá je jedna odpoveď so svojou vlnou a všetky vlny majú výšku 1. Skúška kľúča, naraz pre všetky, otočí správnej vlne výšku na mínus 1. Priemerná výška je teraz 0,75. Počítač každú vlnu preklopí na druhú stranu priemeru: jednotky klesnú na 0,5 a správna vyskočí na 2,5. Čím vyššia vlna, tým častejšie ju meranie ukáže."),
# --- deň 23
S(K("Odkopírovať časticu by znamenalo zistiť"), "Odkopírovať časticu by znamenalo zistiť, kam mieri jej strelka. To nejde: prístroj povie len po smere, alebo proti, a pri šikmej strelke je to náhoda. Meraním sa navyše strelka zmení. Laser z 18. dňa síce fotóny kopíruje, ale len tie, ktorých nastavenie určil sám. Neznáme nastavenie neskopíruje žiadny prístroj."),
# --- deň 26
S(K("Do čiernej diery padali hviezdy aj planéty. Dá sa"), "Do čiernej diery padali hviezdy aj planéty. Dá sa zo žiarenia, ktoré po nej ostane, zistiť, čo do nej spadlo? Spálený list neprečítaš, ale v dyme a popole je to, čo v ňom stálo, stále zapísané. Kvantová fyzika hovorí, že úplne sa nezmaže nič. Hawkingovo žiarenie je však rovnaké, nech spadlo dnu čokoľvek. Jedno z toho je zle. Ktoré, hľadajú fyzici päťdesiat rokov."),
# --- deň 31
S(K("Struna gitary vie zahrať rôzne tóny podľa toho, ako kmitá"), "Struna gitary vie zahrať rôzne tóny podľa toho, ako kmitá. Podľa tejto teórie sú všetky strunky rovnaké a líšia sa len tým, ako kmitajú. Strunka, ktorá kmitá jedným spôsobom, je elektrón. Keď kmitá inak, je to kvark. Každý spôsob kmitania by tak patril jednému poľu zo 14. dňa. Dôkaz pre to neexistuje."),
S(K("Vlnky polí na seba pôsobia vždy v jednom bode"), "Vlnky polí na seba pôsobia vždy v jednom bode. Presné miesto znamená, že rýchlosť môže byť hocijaká, aj obrovská, to vieš z 8. dňa. Vo výpočte sa tak objavia aj obrovské energie. Pri elektrickej sile to fyzici zvládnu. Pri gravitácii nie: väčšia energia viac váži, viac priťahuje a pridá ďalšiu energiu. Výpočet utečie do nekonečna. Strunky sa dotknú na kúsku, nie v bode, a k tomu nedôjde."),
]
