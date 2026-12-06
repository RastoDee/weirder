# Posledné opravy slovenčiny po 22. kole (dohodnuté ukončenie kôl). Zatiaľ len slovenčina.
import importlib.util, os
_sp = importlib.util.spec_from_file_location('_k', os.path.join(os.path.dirname(__file__), '_k.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
K = _m.loader('fxf4.py')
S = lambda k, sk: (k, sk, None, None)
F = [
S(K("Každá z ôsmich kombinácií je jedna odpoveď"), "Tri qubity, každý nula aj jednotka, dávajú 8 kombinácií: od 000 po 111. Každá je jedna možná odpoveď a má svoju vlnu. Skúška kľúča, naraz pre všetky, otočí správnej vlne kopček na jamku. Potom počítač preklopí každú vlnu cez priemernú výšku všetkých: jamka vyskočí vysoko nad priemer, ostatné klesnú len trochu. Po pár kolách meranie ukáže skoro isto správnu. Pri milióne odpovedí stačí asi tisíc kôl."),
S(K("Fyzici dokázali, že dokonalú kópiu neznámej strelky"), "Fyzici dokázali, že dokonalú kópiu neznámej strelky nevie spraviť žiadny prístroj. Zistiť ju meraním tiež nejde: prístroj povie len po smere, alebo proti, a pri šikmej strelke je to náhoda. Meraním sa navyše strelka zmení. Preto sa častica nedá prečítať a poslať ďalej."),
S(K("Odosielateľ a príjemca majú každý polovicu"), "Odosielateľ a príjemca majú každý polovicu previazaného páru. Odosielateľ sa spýta svojej polovice a prenášanej častice spolu dvoch vecí: mierite zhora-dole rovnako, alebo opačne? A spredu-dozadu? Kam mieri ktorá, sa nedozvie. Podľa výpočtu potom príjemcova častica mieri ako pôvodná, alebo je otočená o pol otáčky okolo jednej z troch osí. Ktorý zo štyroch prípadov nastal, prezradia tie dve odpovede."),
S(K("Vlnky polí na seba pôsobia v jednom bode"), "Vlnky polí na seba pôsobia v jednom bode. Z 8. dňa vieš, že pri presnom mieste môže byť rýchlosť obrovská. Vo výpočte sa tak objavia obrovské energie. Elektrická sila od energie nezávisí, a s tým si fyzici poradia. Gravitácia od energie závisí, takže s ňou rastie a výpočet utečie do nekonečna. Strunky sa nedotknú v bode, ale na kúsku, a také energie nevzniknú."),
]
