# Deň 28 po 17. kole. Zatiaľ len slovenčina.
import importlib.util, os
_sp = importlib.util.spec_from_file_location('_k', os.path.join(os.path.dirname(__file__), '_k.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
K = _m.loader('fxe8.py')
S = lambda k, sk: (k, sk, None, None)
F = [
S(K("Pusti ten film pospiatky. Galaxie sa približujú"), "Pusti si to v hlave pospiatky: galaxie sa približujú a vesmír je všade hustejší a horúcejší, ako vzduch, ktorý stláčaš v pumpe. Pred necelými 14 miliardami rokov bol taký žeravý, že atómy nedržali pokope. Elektróny lietali voľne a svetlo do nich stále narážalo: vesmír bol žiariaca hmla. Tomuto stavu sa hovorí veľký tresk. Čo bolo pred ním, nevieme. Ako vesmír rástol, chladol. Elektróny sa usadili v atómoch a hmla sa rozplynula."),
S(K("Hmla bola všade. Keď sa rozplynula"), "Hmla bola všade. Keď sa rozplynula, jej svetlo sa rozletelo z každého miesta vesmíru. Dnes k nám dolieta z miest takých vzdialených, že letelo skoro 14 miliárd rokov. Rastúci vesmír ho cestou posunul ďaleko za červenú. Svetlo s takou malou energiou oko nevidí: sú to rádiové vlny. V roku 1964 ho dvaja vedci zachytili ako šum v anténe, ktorý prichádzal zo všetkých strán."),
S(K("Čo je ďalej, je staršie"), "Čím ďalej sa pozeráš, tým staršie svetlo vidíš"),
]
