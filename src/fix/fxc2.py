# "pole" nie je pole s obilím: slovo vysvetliť a písať "v poli", nie "na poli" (len slovenčina)
import importlib.util, os
_sp = importlib.util.spec_from_file_location('_k', os.path.join(os.path.dirname(__file__), '_k.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
K = _m.loader('fxc2.py')
S = lambda k, sk: (k, sk, None, None)
F = [
S(K("Častice sú vlnky na poli"), "Častice sú vlnky v neviditeľnom poli"),
S(K("Celý vesmír vypĺňa niečo, čomu fyzici hovoria"), "Celý vesmír vypĺňa niečo neviditeľné, čomu fyzici hovoria pole. Nemyslia tým pole s obilím. Predstav si ho ako hladinu vody. Každý elektrón je jedna vlnka na tejto hladine. Preto sú všetky elektróny rovnaké."),
S(K("Pole je niečo, čo je v každom mieste priestoru"), "Fyzici slovom pole myslia niečo neviditeľné, čo je v každom mieste priestoru. Okolo magnetu je magnetické pole: cítiš ho, aj keď sa magnetu nedotýkaš. Podobné pole má každý druh častice a vypĺňa celý vesmír."),
S(K("Pole sa nevie zavlniť ľubovoľne málo"), "Pole sa nevie zavlniť ľubovoľne málo. Buď v ňom vlnka je, alebo nie je. Jedna vlnka je jeden elektrón, dve vlnky sú dva elektróny."),
S(K("Jedna vlnka na elektrónovom poli"), "Jedna vlnka v poli elektrónov"),
S(K("Častica je vlnka na poli, ktoré vypĺňa celý vesmír"), "Častica je vlnka v neviditeľnom poli, ktoré vypĺňa celý vesmír"),
S(K("Štrnásta hviezda a koniec druhého týždňa"), "Štrnásta hviezda a koniec druhého týždňa. Fotón z prvého dňa je vlnka v poli svetla."),
S("Sú to vlnky na tom istom poli", "Sú to vlnky v tom istom poli"),
S("Sú to vlnky na tom istom poli.", "Sú to vlnky v tom istom poli."),
S("Vlnka na poli", "Vlnka v poli"),
S(K("Častice sú vlnky na poli. Keď z krabice"), "Na 14. deň si zistil, že častice sú vlnky v neviditeľnom poli, ktoré vypĺňa celý priestor. Keď z krabice odstrániš všetky častice, odstrániš vlnky. Pole samotné v krabici ostane, ako hladina bez vĺn."),
# deň 16, karta 05: "presne nulové a úplne pokojné" sa nedalo pochopiť
(K("Na 8. deň elektrón nemohol mať naraz presné miesto"),
 "Predstav si hladinu, na ktorej nie je ani jedna vlna. Čakal by si, že je dokonale rovná a nehýbe sa. Pole také byť nemôže. Aj keď v ňom nie je žiadna častica, stále sa trošku chveje. Je to to isté pravidlo ako na 8. deň: v kvantovej fyzike nič nestojí úplne nehybne.",
 "Picture a water surface without a single wave. You would expect it to be perfectly flat and still. A field cannot be like that. Even with no particle in it, it always trembles a little. It is the same rule as on day 8: in quantum physics nothing ever sits perfectly still.",
 "Stell dir eine Wasserfläche ganz ohne Wellen vor. Du würdest erwarten, dass sie völlig glatt und ruhig ist. Ein Feld kann das nicht. Auch ohne ein einziges Teilchen zittert es immer ein wenig. Dieselbe Regel wie an Tag 8: In der Quantenphysik steht nichts völlig still."),
]
