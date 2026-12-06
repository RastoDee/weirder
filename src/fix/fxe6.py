# Deň 28 prestavaný ako celok po 16. kole. Zatiaľ len slovenčina.
import importlib.util, os
_sp = importlib.util.spec_from_file_location('_k', os.path.join(os.path.dirname(__file__), '_k.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
K = _m.loader('fxe6.py')
S = lambda k, sk: (k, sk, None, None)
F = [
S(K("Najstaršie svetlo vo vesmíre stále prichádza"), "Všetky vzdialené galaxie sa od nás vzďaľujú"),
S(K("Galaxie sú obrovské ostrovy hviezd"), "Galaxie sú obrovské ostrovy hviezd. Vzdialené galaxie sa od nás všetky vzďaľujú. Vidno to na ich svetle: čiarový kód z 5. dňa majú posunutý k červenej. To sa svetlu stáva, keď vzdialenosť medzi jeho zdrojom a tebou rastie. Podobne klesne tón sirény, keď sanitka odchádza."),
S(K("Nakresli bodky na balón a nafúkni ho"), "Nakresli bodky na balón a nafúkni ho. Každá bodka sa vzďaľuje od všetkých ostatných a žiadna nie je v strede. Tak je to aj s galaxiami: samy nikam neletia, rastie priestor medzi nimi. Vzdialenosti rastú všade, preto má svetlo každej vzdialenej galaxie posun k červenej."),
S(K("Dnes sa galaxie vzďaľujú. Keď ten film pustíš pospiatky"), "Pusti ten film pospiatky. Galaxie sa približujú a vesmír je všade hustejší a horúcejší, ako vzduch, ktorý stláčaš v pumpe. Tomu hustému a žeravému začiatku sa hovorí veľký tresk. Stal sa všade naraz. Celý vesmír bol vtedy žiariaca hmla, v ktorej svetlo stále do niečoho narážalo. Ako vesmír rástol, chladol, až sa hmla rozplynula."),
S(K("To svetlo stále prilieta"), "Svetlo z hmly prilieta dodnes"),
S(K("Fyzici vypočítali, že ak bol vesmír kedysi žeravá hmla"), "Hmla bola všade. Keď sa rozplynula, jej svetlo sa rozletelo z každého miesta vesmíru. To z blízkych miest nás dávno minulo. Dnes dolieta svetlo z miest takých vzdialených, že letelo skoro 14 miliárd rokov. Rastúci vesmír ho cestou posunul ďaleko za červenú, až na rádiové vlny. V roku 1964 ho dvaja vedci zachytili ako šum v anténe, ktorý prichádzal zo všetkých strán."),
S(K("A predsa vieme, ako vesmír vyzeral krátko po svojom vzniku"), "A predsa vieme, ako vesmír vyzeral krátko po svojom vzniku. Svetlo z tých čias k nám stále prilieta."),
]
