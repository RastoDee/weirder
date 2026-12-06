# Prepis po čítaní očami čitateľa: dni 25–33. Zatiaľ len slovenčina.
import importlib.util, os
_sp = importlib.util.spec_from_file_location('_k', os.path.join(os.path.dirname(__file__), '_k.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
K = _m.loader('fxd9.py')
S = lambda k, sk: (k, sk, None, None)
F = [
# ===== deň 25
S(K("Tá čierna diera je vo vzdialenej galaxii"), "Čierna diera je miesto, kde je natlačené obrovské množstvo hmoty. Okolo nej je hranica, spoza ktorej sa už nič nevráti, ani svetlo. Tá na fotke z roku 2019 váži ako miliardy Sĺnk. Čo je vnútri čiernej diery, nevieme."),
S(K("Hmota ohýba priestor a čas"), "Hmota ohýba priestor"),
S(K("Polož ťažkú guľu na natiahnutú plachtu"), "Podľa Einsteina gravitácia nie je ťahanie. Ťažká vec ohne priestor okolo seba a všetko, čo letí okolo, ide po tom ohnutom priestore. Predstav si plachtu, na ktorej leží ťažká guľa: guľôčka hodená po plachte neletí rovno, zatáča okolo gule. Takto Zem krúži okolo Slnka. Obrázok s plachtou pokrivkáva, ale lepší nemáme."),
S(K("Pri veľmi veľkej hmote sa jama uzavrie"), "Pri veľmi veľkej hmote nevedie žiadna cesta von"),
S(K("Keď sa veľmi veľa hmoty stlačí na veľmi malé miesto"), "Aj svetlo letí po ohnutom priestore, preto ho ťažké veci zatáčajú. Keď sa veľmi veľa hmoty stlačí na veľmi malé miesto, priestor sa ohne tak, že všetky cesty vedú dovnútra a žiadna von. Hranici, spoza ktorej niet návratu, sa hovorí horizont. Čierna diera pritom nič nevysáva: z diaľky priťahuje rovnako ako hviezda, ktorá váži rovnako."),
S(K("Videli sme jej tieň a počuli zrážku"), "Videli sme jej tieň a zmerali jej zrážku"),
S(K("V roku 2015 prístroje zachytili otras priestoru"), "V roku 2019 ďalekohľady po celej Zemi spolu odfotili žiariaci plyn okolo čiernej diery s tmavým tieňom uprostred. V roku 2015 sa dve čierne diery zrazili a priestor okolo sa pri tom zachvel. To chvenie doletelo až k Zemi a prístroje ho zmerali: na chvíľu sa nepatrne natiahli a zase stiahli."),
# ===== deň 26
S(K("Prázdno pri horizonte nie je pokojné"), "Prázdno pri horizonte sa chveje"),
S(K("Na 16. deň si zistil, že ani úplné prázdno"), "Na 16. deň si zistil, že pole sa chveje aj v úplnom prázdne. Chveje sa aj tesne pri horizonte čiernej diery. Hawking vypočítal, že horizont to chvenie naruší a časť z neho sa zmení na skutočné častice, ktoré odletia preč. Tie častice sú slabé žiarenie. Jeho výpočet tu neukážeme."),
S(K("Energia žiarenia sa berie z hmoty čiernej diery"), "Častice, ktoré odletia, si odnesú energiu. Tá energia potom chýba čiernej diere. A keďže energia niečo váži, ako si zistil na 12. deň, čierna diera je o kúsok ľahšia. Podľa výpočtu žiari menšia čierna diera silnejšie, takže sa zmenšuje čoraz rýchlejšie. Na konci by mala zmiznúť v záblesku."),
S(K("Je to výpočet, nie meranie. Čierna diera, ktorá váži ako Slnko"), "Čierna diera, ktorá váži ako Slnko, by žiarila tak slabo, že to žiadny prístroj nezachytí. Hawkingov výpočet preto zatiaľ nikto neoveril meraním. Fyzici mu veria, lebo vychádza z dvoch teórií, ktoré sú každá overená mnohokrát."),
S(K("Do čiernej diery padali hviezdy aj planéty"), "Do čiernej diery padali hviezdy aj planéty. Keď sa vyparí, dá sa zo žiarenia, ktoré po nej ostalo, zistiť, čo do nej spadlo? Hawkingov výpočet hovorí, že nie: tá správa sa stratí navždy. Podľa kvantovej fyziky sa však žiadna správa úplne stratiť nemôže. Kto má pravdu, riešia fyzici päťdesiat rokov."),
# ===== deň 27
S(K("Na začiatku bol vo vesmíre skoro len vodík"), "Na začiatku bol vo vesmíre skoro len vodík, najľahší druh atómu. Vo hviezde sa jadrá vodíka spájajú na ťažšie jadrá: vzniká hélium, potom uhlík, potom kyslík. Pri každom spojení sa uvoľní energia. Preto hviezda svieti."),
S(K("Spájanie jadier dáva energiu len po železo"), "Spájanie jadier dáva energiu len po železo. Kým hviezda vyrába energiu, horúci plyn ju nafukuje a bráni gravitácii, aby ju stlačila. Keď sa vo veľkej hviezde nahromadí železo, výroba energie skončí. Gravitácia vyhrá, hviezda sa zrúti do stredu, odrazí sa od neho a vybuchne. Výbuch rozhodí všetko, čo vyrobila, do vesmíru."),
S(K("Hviezdy majú prvky napísané vo svetle"), "Hviezdy majú svoje zloženie napísané vo svetle"),
S(K("Čiarový kód z 5. dňa prezradí, z čoho hviezda je"), "Čiarový kód z 5. dňa prezradí, z čoho hviezda je. Staré hviezdy majú ťažkých druhov atómov málo, mladšie viac. Mladšie totiž vznikli z prachu po starších."),
S(K("Nie. Po vodíku hviezda spája hélium a ďalšie prvky"), "Nie. Po vodíku hviezda spája hélium a ďalšie jadrá. Zastaví ju až železo."),
# ===== deň 28
S(K("V roku 1964 dvaja vedci nevedeli odstrániť šum"), "V roku 1964 dvaja vedci nevedeli odstrániť šum z veľkej rádiovej antény. Čistili z nej aj holubí trus. Šum prichádzal zo všetkých strán rovnako. Rádiové vlny sú to isté čo svetlo, len s oveľa menšou energiou. Anténa chytala svetlo zo žeravej hmly na začiatku vesmíru. Cestou tak zoslablo, že z neho ostal rádiový šum."),
# ===== deň 29
S(K("Fyzici zmerali, ako rýchlo obiehajú hviezdy v galaxiách"), "Fyzici zmerali, ako rýchlo obiehajú hviezdy v galaxiách. Zmerali, ako galaxie ohýbajú svetlo. A zmerali najstaršie svetlo vesmíru, o ktorom bol 28. deň. Všetky tri merania sa dajú vysvetliť len tak, že bežnej hmoty je asi dvadsatina. Čiastočku temnej hmoty však ešte nikto nezachytil."),
# ===== deň 30
S(K("Dá sa všetko zapísať jednou rovnicou?"), "Dá sa všetko opísať jednou teóriou?"),
S(K("Máme jednu teóriu, ktorá opisuje všetky štyri sily?"), "Máme jednu teóriu, ktorá opisuje atómy aj gravitáciu?"),
S(K("V 19. storočí fyzik Maxwell zistil"), "Že sa spájať dá, ukázala história. V 19. storočí fyzik Maxwell zistil, že elektrina a magnetizmus, dovtedy dve rôzne veci, sú jedna sila. Z jeho spojenej teórie vyšlo, že musia existovať neviditeľné vlny. O dvadsať rokov ich naozaj našli: sú to rádiové vlny. Preto má zmysel skúšať spájať ďalej."),
S(K("Elektráreň, motor v električke, nabíjačka aj rádio"), "Vďaka Maxwellovmu spojeniu máme rádio, televíziu, Wi-Fi aj mobilný signál. Keď svoju teóriu písal, nič z toho neexistovalo a nikto to nečakal. Čo by prinieslo spojenie kvantovej fyziky s gravitáciou, dnes tiež nevie nikto."),
# ===== deň 31
S(K("Jeden nápad, ako spojiť včerajšie dve teórie"), "Jeden nápad, ako spojiť včerajšie dve teórie, hovorí: každá častica je v skutočnosti nepredstaviteľne malá strunka, ktorá kmitá."),
S(K("Struna gitary vie zahrať rôzne tóny. Podľa tejto teórie"), "Struna gitary vie zahrať rôzne tóny podľa toho, ako kmitá. Podľa tejto teórie sú všetky strunky rovnaké a líšia sa len tým, ako kmitajú. Strunka, ktorá kmitá jedným spôsobom, je elektrón. Keď kmitá inak, je to kvark. Je to pekná myšlienka. Dôkaz pre ňu neexistuje."),
S(K("Dnešná fyzika berie častice ako body bez veľkosti"), "Keď fyzici počítajú, čo sa stane pri zrážke dvoch častíc, berú každú časticu ako bod bez veľkosti. Väčšinou to funguje. Keď však do výpočtu pridajú gravitáciu, vyjde nekonečno, teda nezmysel. Strunka má dĺžku a vo výpočtoch so strunkami tie nekonečná väčšinou nevyjdú."),
S(K("Gitarová struna zahrá rôzne tóny podľa toho, ako kmitá"), "Fyzici si myslia, že aj gravitáciu prenáša častica, podobne ako svetlo prenášajú fotóny. Nikto ju ešte nenašiel. V teórii strún však jeden z tónov strunky vychádza presne ako táto častica. Nikto ho tam nepridal naschvál, objavil sa vo výpočte sám. Preto teória strún fyzikov tak zaujala."),
S(K("Struna by bola oproti atómu taká malá"), "Strunka by bola oproti atómu taká malá ako atóm oproti slnečnej sústave. Žiadny dnešný prístroj nič také malé neuvidí. Teória má aj druhý problém: jej rovnice majú obrovské množstvo riešení a každé opisuje iný možný vesmír. Ktoré z nich je ten náš, teória povedať nevie."),
# ===== deň 32
S(K("Na 4. deň bola mačka v krabici živá aj mŕtva naraz"), "Na 4. deň si zistil, že mačka v krabici je buď živá, alebo mŕtva, lebo sa elektrónu vždy niečo dotkne. Ostala však jedna otázka: elektrón bol na dvoch miestach naraz a po dotyku je len na jednom. Kam zmizla tá druhá možnosť?"),
S(K("Otvoríš krabicu a mačka žije. Čo sa stalo s možnosťou"), "Elektrón bol na dvoch miestach naraz. Po dotyku je len na jednom. Čo sa stalo s tou druhou možnosťou?"),
S(K("Pokračuje v inej vetve sveta"), "Pokračuje v inom svete"),
S(K("Jeden výklad kvantovej fyziky hovorí: pri otvorení krabice"), "Jeden výklad kvantovej fyziky hovorí: tá druhá možnosť nezmizla. Svet sa pri dotyku rozdelil na dva. V jednom elektrón trafil a mačka nežije, v druhom netrafil a mačka žije. V každom je jedna verzia teba. Tie svety sa navzájom nevidia, takže sa to nedá overiť."),
S(K("Rovnice kvantovej fyziky opisujú, ako sa všetky možnosti"), "Rovnice kvantovej fyziky počítajú stále so všetkými možnosťami: s elektrónom tu aj tam. Nikde v nich nie je krok, pri ktorom by jedna možnosť zmizla. My však vždy nájdeme elektrón len na jednom mieste. Prečo, to rovnice nehovoria."),
S(K("Výklad s mnohými svetmi predpovedá"), "Existujú aj iné výklady, o nich bude zajtrajšok. Všetky sa zhodnú v tom, čo nameriaš v ktoromkoľvek pokuse. Líšia sa len v tom, čo sa pri tom deje v zákulisí. Žiadny pokus preto nevie rozhodnúť, ktorý z nich platí. Mnoho svetov je spôsob, ako rovniciam rozumieť, nie objav."),
# ===== deň 33
S(K("Vieš, čo kvantová fyzika predpovedá. Čo tie predpovede"), "Vieš, čo kvantová fyzika predpovedá. Čo sa pri tom v skutočnosti deje, nevie nikto."),
S(K("Kvantová fyzika je ako recept"), "Kvantová fyzika funguje ako kalkulačka. Opíšeš jej pokus a ona vypočíta, ako často vyjde ktorý výsledok. Sedí to vždy. Čo sa pri pokuse naozaj deje, napríklad kde je elektrón, kým sa ho nič nedotkne, kalkulačka nepovie."),
S(K("Pred meraním rovnice hovoria o viacerých možnostiach"), "Celých 33 dní sme hovorili, že elektrón je na dvoch miestach naraz, kým sa ho nič nedotkne. Tak to opisuje najbežnejší výklad. Nie je jediný. Druhý hovorí, že po dotyku obe možnosti pokračujú, každá v inom svete. Tretí, že elektrón má celý čas len jedno miesto a vedie ho neviditeľná vlna. Všetky tri predpovedajú tie isté merania."),
S(K("Jeden z výkladov hovorí, že veľké veci nemôžu"), "Je aj štvrtý výklad a ten sa overiť dá. Hovorí, že veci nad určitú veľkosť nemôžu byť na dvoch miestach naraz, ani keď sa ich nič nedotkne. Fyzici to skúšajú s čoraz väčšími molekulami, zhlukmi tisícok atómov. Zatiaľ každá z nich na dvoch miestach naraz bola. Tú veľkosť teda ešte nenašli."),
# ===== nadpisy zladené s novým textom
S(K("Každá častica by bola iný tón tej istej struny"), "Každá častica by bola strunka, ktorá kmitá inak"),
S(K("Bod robí vo výpočtoch problém, struna menej"), "Bod robí vo výpočtoch problém, strunka menej"),
S(K("Jedna struna, veľa tónov"), "Jeden z tónov vyzerá ako gravitácia"),
S(K("Recept funguje. Nevieme, prečo."), "Výpočet sedí. Čo sa pri tom deje, nevieme."),
S(K("Fyzici sa sporia o meranie"), "Ten istý pokus, tri rôzne príbehy"),
S(K("Prvé spojenie ti dalo elektrinu"), "Prvé spojenie ti dalo rádio aj Wi-Fi"),
S(K("Spájanie už dvakrát vyšlo"), "Spájanie už raz prinieslo objav"),
]
