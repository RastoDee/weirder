# Opravy po 19. kole (oba čitatelia) + skrátenie kariet, ktoré sa nezmestili. Zatiaľ len slovenčina.
import importlib.util, os
_sp = importlib.util.spec_from_file_location('_k', os.path.join(os.path.dirname(__file__), '_k.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
K = _m.loader('fxf1.py')
S = lambda k, sk: (k, sk, None, None)
F = [
# --- deň 3 (skrátené)
S(K("Na dvoch miestach naraz vie byť elektrón len dovtedy, kým sa ho nič nedotkne. Postav"), "Na dvoch miestach naraz vie byť elektrón len dovtedy, kým sa ho nič nedotkne. Postav k štrbinám prístroj, ktorý zistí, ktorou elektrón preletel. Vtedy každý prejde len jednou, ako loptička, a vzniknú dva pásy. Rovnako to dopadne, keď doň narazí zrnko prachu. Prečo dotyk všetko zmení, je jedna z najväčších záhad fyziky."),
# --- deň 11: Bell, krok po kroku
S(K("Merací prístroj sa dá natočiť tromi rôznymi smermi"), "Merací prístroj sa dá natočiť tromi smermi. To sú tri otázky a na každú častica odpovie po smere, alebo proti. Na rovnakú otázku odpovedia obe častice vždy opačne, to vieš zo včera. Bell navrhol dať každej častici jednu z troch otázok náhodne. Dvojíc otázok je potom deväť: 1-1, 1-2, 1-3, 2-1 a tak ďalej. Pri 900 pokusoch príde každá asi 100-krát."),
S(K("Keby boli častice ako rukavice, každá by si niesla hotový plán"), "Keby boli častice ako rukavice, každá by mala hotový plán, napríklad „po smere, po smere, proti“ na otázky 1, 2, 3. Dvojča musí mať plán opačný: „proti, proti, po smere“. Opačne potom odpovedia pri dvojiciach otázok 1-1, 2-2, 3-3, 1-2 a 2-1. To je päť z deviatich, teda asi 500 z 900. Pri inom pláne ešte viac. Skutočné častice odpovedia opačne len 450-krát."),
# --- deň 13 (skrátené)
S(K("Druhá zo štyroch síl je elektrická a patrí k nej aj magnetická"), "Druhá zo štyroch síl je elektrická, patrí k nej aj magnetická. Pôsobí medzi časticami s nábojom. Náboj má častica od narodenia: elektrón záporný, protón kladný. Rovnaké náboje sa odtláčajú, opačné priťahujú. V bežných veciach je oboch rovnako, a tak sa navonok vyrušia. Gravitácia iba priťahuje. Nemá sa čím vyrušiť, a tak sa všetka sčíta."),
# --- deň 14: prečo sú elektróny rovnaké, čo je "jedna vlnka"
S(K("Celý vesmír vypĺňa niečo neviditeľné"), "Celý vesmír vypĺňa niečo neviditeľné, čomu fyzici hovoria pole. Nemyslia tým pole s obilím. Predstav si ho ako hladinu vody, ktorá je všade. Každý elektrón je vlnenie na tejto hladine. Hmotnosť a náboj elektrónu však neurčuje vlnenie, ale samotné pole. Preto má každý elektrón vo vesmíre presne rovnakú hmotnosť aj náboj."),
S(K("Jedna vlnka je jedna častica, nech má"), "Pole sa vlní len po celých kusoch"),
S(K("Pol vlnky sa v poli spraviť nedá"), "Pole sa nedá rozvlniť o pol elektrónu, vždy len o celý. Ten kus vlnenia môže mať rôzny tvar: dlhý rad vĺn ako na 8. deň alebo oblak okolo jadra ako na 6. deň. Vždy je to však presne jeden elektrón. Preto sa elektróny dajú počítať po kusoch. Každý iný druh častíc má svoje vlastné pole."),
# --- deň 15
S(K("Opak elektrónu sa volá pozitrón"), "Opak elektrónu sa volá pozitrón. Váži rovnako ako elektrón, ale má opačný náboj. Hmote z takýchto opačných častíc sa hovorí antihmota. Banán občas jeden pozitrón vyšle: v niektorom atóme draslíka slabá sila z 13. dňa premení protón na neutrón a pozitrón pri tom vyletí."),
S(K("Elektrón má záporný náboj, pozitrón kladný"), "Elektrón má záporný náboj, pozitrón kladný. Vo všetkom ostatnom sú rovnaké. Svoj opak majú aj častice bez náboja, líšia sa v iných vlastnostiach. Fotón je výnimka: je opakom sám sebe. Na antihmote nie je nič temné ani záhadné."),
S(K("Elektrón a pozitrón sú presné opaky"), "Elektrón a protón majú opačný náboj, inak sú však úplne iné. Preto sa len priťahujú a tvoria atóm. Elektrón a pozitrón sú opaky vo všetkom. Keď sa stretnú, všetky ich vlastnosti sa sčítajú na nulu a z častíc neostane nič, len energia. Tá odletí ako fotóny. Že sa hmota vie zmeniť na energiu, hovorí vzorec E = mc²."),
# --- deň 20
S(K("Odpor je to, čo brzdí elektrický prúd"), "Odpor je to, čo brzdí elektrický prúd a mení ho na teplo. Niektoré látky ho po schladení stratia úplne a prúd v nich tečie roky bez strát. Volajú sa supravodiče. Patrí k nim ortuť, ale aj zvláštna keramika, ktorá inak vedie prúd zle. A magnet sa nad nimi vznáša."),
S(K("V bežnom drôte elektróny narážajú"), "V drôte elektróny narážajú. V chlade sa spárujú."),
S(K("V obyčajnom drôte elektróny narážajú"), "V obyčajnom drôte elektróny narážajú do atómov ako ľudia v preplnenej chodbe. Pri každom náraze odovzdajú trochu energie a drôt sa zohreje. V supravodiči sa však v chlade elektróny spoja do dvojíc: elektrón kúsok pritiahne kladné jadrá atómov a táto kladnejšia stopa pritiahne ďalší elektrón."),
S(K("V chlade sa elektróny spoja do dvojíc"), "Dvojice tečú ako jeden celok"),
S(K("Elektróny sa odtláčajú. V chlade im však"), "Elektróny nemôžu robiť všetky presne to isté. Je to pravidlo prírody, to isté, ktoré ich na 7. deň radilo v atóme na poschodia. Pre dvojice neplatí. Všetky dvojice sa preto pohybujú presne rovnako, ako jeden celok. Aby náraz jednu zabrzdil, musel by ju z celku vytrhnúť. Na to treba istú energiu a v chlade ju atómy nemajú."),
# --- deň 22
S(K("Kvantový počítač počíta s čiastočkami, ktoré sú nula aj jednotka naraz"), "Qubit je nula aj jednotka naraz"),
S(K("Správna odpoveď sa zosilní, zlé sa zrušia"), "Správna odpoveď sa zosilní, zlé zoslabnú"),
S(K("Tri qubity vedia byť naraz"), "Tri qubity sú naraz v ôsmich kombináciách núl a jednotiek. Každá je jedna odpoveď a má svoju vlnu. Počítač správnu nepozná, vie ju len rozpoznať, ako keď skúšaš, či kľúč pasuje. Pri skúške z kopčeka jej vlny spraví jamku. Potom všetky vlny prevráti okolo ich priemeru: kopčeky trochu klesnú a jamka vyskočí najvyššie. Po pár kolách vyhrá správna."),
# --- deň 23
S(K("Častica je ako maličká strelka kompasu, to vieš z 10. dňa"), "Častica je ako maličká strelka kompasu, to vieš z 10. dňa. Jej strelka môže mieriť hocikam, aj šikmo. Pri teleportácii čaká na druhom mieste iná častica. Tá sa nastaví presne tak, ako mierila strelka pôvodnej častice. Pôvodná častica o svoje nastavenie pritom príde. Prenášaná častica sama nikam neletí."),
S(K("Odkopírovať časticu by znamenalo"), "Odkopírovať časticu by znamenalo zistiť, kam mieri jej strelka. To nejde. Prístroj povie len po smere, alebo proti, a keď strelka mieri šikmo, je odpoveď náhoda. Meraním sa navyše strelka zmení a druhý pokus nemáš. Preto sa častica nedá prečítať a poslať ďalej."),
S(K("Odosielateľ a príjemca si vopred rozdelia"), "Odosielateľ a príjemca majú každý polovicu previazaného páru. Odosielateľ sa spýta svojej polovice a prenášanej častice spolu dvoch vecí: mierite zhora-dole rovnako, alebo opačne? A spredu-dozadu? Podľa výpočtu potom príjemcova častica mieri ako pôvodná, len možno otočená o pol otáčky. Ako, prezradia tie dve odpovede. Kým nepríde správa s nimi, príjemca nevie nič."),
# --- deň 26
S(K("Čierna diera, ktorá váži ako Slnko, by žiarila"), "Čierna diera, ktorá váži ako Slnko, by žiarila tak slabo, že to žiadny prístroj nezachytí. Meraním to teda nikto neoveril. Väčšina fyzikov si myslí, že čierne diery naozaj žiaria. Či Hawking spočítal všetko, o tom sa však hádajú dodnes."),
S(K("Do čiernej diery padali hviezdy aj planéty"), "Do čiernej diery padali hviezdy aj planéty. Dá sa zo žiarenia, ktoré po nej ostane, zistiť, čo do nej spadlo? Podľa Hawkingovho výpočtu nie: žiarenie je rovnaké, nech spadlo dnu čokoľvek. Rovnice kvantovej fyziky však nič úplne nezmažú, vždy si nesú všetky možnosti. Viac o tom na 32. deň. Jedno z toho je teda zle. Ktoré, hľadajú fyzici päťdesiat rokov."),
# --- deň 28
S(K("Ako vieme, že vesmír mal začiatok?"), "Ako vieme, aký bol vesmír na začiatku?"),
S(K("Ako vieme, že to celé malo začiatok?"), "Odpoveď stále prilieta z neba."),
S(K("A predsa vieme, ako vesmír vyzeral"), "A predsa vieme, ako vesmír vyzeral pred takmer 14 miliardami rokov. Svetlo z tých čias k nám stále prilieta."),
S(K("Vesmír sa začal veľkým treskom. Kde sa ten tresk stal?"), "Kde sa stal veľký tresk?"),
S(K("Pusti si to v hlave pospiatky"), "Pusti si to pospiatky: galaxie sa približujú a vesmír je všade hustejší a horúcejší, ako vzduch stláčaný v pumpe. Pred necelými 14 miliardami rokov bol taký žeravý, že elektróny nevydržali v atómoch. Lietali voľne a svetlo do nich stále narážalo: vesmír bol žiariaca hmla. Tento stav sa volá veľký tresk, hoci výbuch to nebol. Čo bolo pred ním, nevieme. Ako vesmír rástol, chladol a hmla sa rozplynula."),
S(K("Nie. Na úplnom začiatku bol vesmír nepriehľadný"), "Nie. Predtým bol vesmír nepriehľadný a svetlo ním neprešlo."),
S(K("Vesmír bol kedysi hustý a žeravý. Svetlo z tých čias"), "Pred takmer 14 miliardami rokov bol vesmír hustý a žeravý. Svetlo z tých čias k nám stále prilieta."),
S(K("Dvadsiata ôsma hviezda"), "Dvadsiata ôsma hviezda a koniec štvrtého týždňa. Čo bolo pred tým, nevie nikto. Ďalej sú už veci, ktoré fyzici nevedia."),
# --- deň 31
S(K("Jeden nápad, ako spojiť včerajšie dve teórie"), "Jeden nápad, ako spojiť včerajšie dve teórie: každá častica, teda každá vlnka v poli zo 14. dňa, je zblízka nepredstaviteľne malá kmitajúca strunka."),
S(K("Včera výpočty zlyhali v strede"), "Vlnky polí na seba pôsobia vždy v jednom bode. Na 8. deň si videl, že čím presnejšie miesto, tým hustejšie vlny a tým viac energie. V bode jej vo výpočte vyjde nekonečne veľa. Pri elektrickej sile si s tým fyzici poradia. Pri gravitácii nie, lebo aj energia váži a priťahuje. Strunky na seba pôsobia na kúsku, nie v bode, a nekonečno nevyjde."),
S(K("Všade, kam sa kvantová fyzika pozrela"), "Na 25. deň sa priestor zachvel po zrážke čiernych dier. V kvantovej fyzike sa každé vlnenie skladá z najmenších kúskov, ako svetlo z fotónov. Aj chvenie priestoru by malo mať svoj najmenší kúsok. Fyzici ho volajú gravitón a ešte ho nikto nenašiel. V teórii strún jeden z tónov strunky vychádza presne ako gravitón. Nikto ho tam nepridal naschvál, objavil sa vo výpočte sám."),
]
