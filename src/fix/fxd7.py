# Prepis po čítaní očami čitateľa: dni 21–24 (+ strelka v 10. dni). Zatiaľ len slovenčina.
import importlib.util, os
_sp = importlib.util.spec_from_file_location('_k', os.path.join(os.path.dirname(__file__), '_k.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
K = _m.loader('fxd7.py')
S = lambda k, sk: (k, sk, None, None)
F = [
S(K("Častica je ako maličká strelka kompasu. Keď ju zmeriaš"), "Častica je ako maličká strelka kompasu. Mieriť môže hocikam, ale keď ju zmeriaš, odpovie len jedným z dvoch slov: hore, alebo dole. Dve častice, ktoré vznikli spolu, odpovedia pri rovnakom meraní vždy opačne. Fyzici tomu hovoria previazanie. Einsteinovi sa nepáčilo: vyzeralo to, akoby si častice na diaľku šepkali."),
# ===== deň 21
S(K("Počítač, ktorý neskúša odpovede po jednej"), "Počítač, ktorý počíta s čiastočkami na dvoch miestach naraz."),
# ===== deň 22
S(K("V čom je kvantový počítač lepší než bežný?"), "V čom je kvantový počítač lepší než obyčajný?"),
S(K("Skúša všetky odpovede naraz"), "V ničom, je to zatiaľ len sen"),
S(K("Kvantový počítač neskúša všetky odpovede naraz. To je mýtus."), "Kvantový počítač počíta s čiastočkami, ktoré sú nula aj jednotka naraz"),
S(K("Obyčajný počítač počíta s nulami a jednotkami. Kvantový počíta"), "Obyčajný počítač ukladá každú nulu alebo jednotku do jedného vypínača zo 17. dňa. Kvantový počítač namiesto vypínača používa jednu čiastočku. Tá môže byť v dvoch podobách naraz, ako elektrón na dvoch miestach na 3. deň. Jednu podobu nazveme nula, druhú jednotka. Takej čiastočke sa hovorí qubit."),
S(K("Qubit je nula aj jednotka naraz"), "Keď qubit zmeriaš, ukáže len jedno"),
S(K("Obyčajný počítač ukladá nulu alebo jednotku. Hovorí sa tomu bit"), "Na 3. deň elektrón dopadol na stenu ako jedna bodka. S qubitom je to rovnaké: keď ho zmeriaš, ukáže buď nulu, alebo jednotku. Nikdy obe. Kvantový počítač ti preto nevie ukázať všetky odpovede naraz. Na konci dostaneš vždy len jednu."),
S(K("Zlé odpovede sa navzájom vyrušia"), "Správna odpoveď sa zosilní, zlé sa zrušia"),
S(K("Spomeň si na pásiky z 3. dňa"), "Trik je v tom, aby tá jedna odpoveď bola správna. Na 3. deň sa vlny elektrónu na niektorých miestach steny zosilnili a na iných zrušili. Kvantový výpočet je poskladaný tak, aby sa rovnako zrušili cesty k zlým odpovediam a zosilnila cesta k správnej. Ako to spraviť, vieme zatiaľ len pre pár druhov úloh."),
S(K("Čo kvantový počítač naozaj robí?"), "Čo dostaneš, keď na konci výpočtu zmeriaš qubity?"),
S(K("Vyskúša všetky odpovede naraz a vyberie správnu"), "Všetky možné odpovede naraz"),
S(K("Zariadi, aby sa zlé odpovede vyrušili"), "Jednu odpoveď, a výpočet je poskladaný tak, aby bola správna"),
S(K("Počíta ako obyčajný počítač, len rýchlejšie"), "Nič, meranie výpočet zničí"),
S(K("Nie. To je mýtus. Pri meraní ukáže len jednu odpoveď"), "Nie. Qubit pri meraní ukáže len nulu alebo jednotku. Dostaneš jednu odpoveď."),
S(K("Presne. Zlé odpovede sa vyrušia a správna sa zosilní"), "Presne. Cesty k zlým odpovediam sa zrušia, cesta k správnej sa zosilní."),
S(K("Nie. Počíta úplne inak a pomôže len pri niektorých úlohách"), "Nie. Meranie je posledný krok. Práve ním odpoveď prečítaš."),
S(K("Kvantový počítač počíta inak: zlé odpovede nechá"), "Kvantový počítač počíta s čiastočkami, ktoré sú nula aj jednotka naraz, a na konci ukáže jednu odpoveď"),
S(K("Dvadsiata druhá hviezda. Jeho základom je qubit"), "Dvadsiata druhá hviezda. Takej čiastočke sa hovorí qubit."),
# ===== deň 23
S(K("Vlastnosti častice"), "To, kam mieri jej strelka"),
S(K("Neprenáša sa častica, ale jej vlastnosti"), "Neprenáša sa častica, ale to, kam mieri jej strelka"),
S(K("Na druhom mieste už musí čakať iná častica"), "Častica je ako maličká strelka kompasu, to vieš z 10. dňa. Jej strelka môže mieriť hocikam. Pri teleportácii čaká na druhom mieste iná častica. Tá sa nastaví presne tak, ako mierila strelka pôvodnej častice. Pôvodná častica o svoje nastavenie pritom príde. Žiadna častica nikam neletí."),
S(K("Časticu nemožno skopírovať"), "Strelku častice nemožno odkopírovať"),
S(K("Keď časticu zmeriaš, zmeníš ju"), "Kam presne strelka mieri, nezistíš. Pri meraní ti odpovie len hore alebo dole a navyše sa tým zmení. A čo nevieš zistiť, nevieš ani odkopírovať. Preto sa častica nedá jednoducho prečítať a poslať ďalej."),
S(K("Vlastnosti sa dajú presunúť cez previazaný pár"), "Pomôže previazaný pár"),
S(K("Odosielateľ aj príjemca majú každý jednu časticu"), "Odosielateľ a príjemca si vopred rozdelia dve previazané častice z 10. dňa. Odosielateľ potom zmeria naraz svoju polovicu páru a časticu, ktorú chce preniesť. Kam jej strelka mierila, tým nezistí. Dostane len dve čísla. Pošle ich príjemcovi obyčajnou správou a ten podľa nich pootočí svoju časticu. Tá potom mieri presne ako pôvodná."),
S(K("Qubit sa pri posielaní káblom ľahko stratí"), "Qubit je čiastočka a pri posielaní káblom sa ľahko stratí. Previazané páry sa dajú rozdať vopred a skúšať dovtedy, kým sa to podarí. Potom sa qubit teleportuje naisto a nič cenné sa cestou nestratí. Prvé siete medzi mestami sa už skúšajú."),
S(K("Nie. Žiadna častica neletí. Prenášajú sa len vlastnosti"), "Nie. Žiadna častica neletí. Prenáša sa len nastavenie jej strelky."),
S(K("Presne. Bez obyčajnej správy príjemca nevie, ako svoju časticu upraviť"), "Presne. Bez obyčajnej správy príjemca nevie, ako svoju časticu pootočiť."),
S(K("Teleportujú sa vlastnosti častice, nie častica sama"), "Teleportuje sa nastavenie častice, nie častica sama"),
S(K("Dvadsiata tretia hviezda. Pôvodná častica svoje vlastnosti stratí"), "Dvadsiata tretia hviezda. Pôvodná častica o svoje nastavenie príde, takže kópia nevznikne. Človeka takto teleportovať nevieme."),
# ===== deň 24
S(K("Čím bližšie si k niečomu veľmi ťažkému"), "Čím bližšie si k niečomu veľmi ťažkému, napríklad k Zemi, tým pomalšie ti plynie čas. Jednoduchší dôvod nepozná nikto: je to vlastnosť času, ktorú Einstein vypočítal a merania potvrdili. Nespomalia sa len hodiny, spomalí sa všetko vrátane teba. Preto si nič nevšimneš, kým neporovnáš hodiny z dvoch miest."),
S(K("Tomu, kto sa hýbe, plynie čas pomalšie"), "Kto sa voči tebe hýbe, tomu podľa tvojich hodín plynie čas pomalšie. V aute alebo v lietadle je rozdiel nepatrný. Pri rýchlosti blízkej rýchlosti svetla by bol obrovský."),
S(K("V roku 1971 dvaja vedci naložili veľmi presné hodiny"), "V roku 1971 dvaja vedci naložili veľmi presné hodiny do lietadiel a obleteli Zem. V lietadle pôsobí oboje naraz: výška čas zrýchľuje, pohyb ho spomaľuje. Einsteinove rovnice vopred povedali, o koľko sa budú hodiny po návrate líšiť od hodín na zemi. Líšili sa presne o toľko, o zlomok milióntiny sekundy."),
S(K("Navigácia v mobile zisťuje polohu podľa hodín na satelitoch"), "Navigácia v mobile zisťuje polohu podľa presných hodín na satelitoch. Satelit letí rýchlo, čo jeho čas spomaľuje. Je však vysoko, čo jeho čas zrýchľuje, a to vyhráva. Hodiny na satelite preto idú o trošku rýchlejšie než na Zemi. Keby s tým navigácia nepočítala, mýlila by sa každý deň o kilometre viac."),
]
