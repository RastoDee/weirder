# Opravy po 15. kole čitateľov (dni 23 a 28). Zatiaľ len slovenčina.
import importlib.util, os
_sp = importlib.util.spec_from_file_location('_k', os.path.join(os.path.dirname(__file__), '_k.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
K = _m.loader('fxe5.py')
S = lambda k, sk: (k, sk, None, None)
F = [
S(K("Odosielateľ a príjemca si vopred rozdelia dve previazané častice"), "Odosielateľ a príjemca si vopred rozdelia dve previazané častice z 10. dňa. Odosielateľ potom zmeria svoju polovicu páru spolu s časticou, ktorú chce preniesť. Nepýta sa, kam mieri jej strelka. Pýta sa len, ako sú tie dve častice natočené voči sebe. Odpoveď pošle obyčajnou správou. Príjemca podľa nej pootočí svoju polovicu páru a tá potom mieri ako pôvodná častica. Prečo to funguje, tu neukážeme."),
S(K("Qubit je čiastočka a pri posielaní káblom sa ľahko stratí"), "Qubit z 22. dňa je čiastočka so strelkou. Keď ho pošleš káblom a stratí sa, je preč, lebo sa nedá odkopírovať. Previazané páry sú však všetky rovnaké: keď sa jeden cestou stratí, pošle sa ďalší. Až keď má každá strana svoju polovicu páru, qubit sa teleportuje. Sám pritom nikam necestuje. Prvé siete medzi mestami sa už skúšajú."),
S(K("Dnes sa galaxie vzďaľujú. Keď ten film pustíš pospiatky"), "Dnes sa galaxie vzďaľujú. Keď ten film pustíš pospiatky, približujú sa a vesmír je všade hustejší a horúcejší. Tomu hustému a žeravému začiatku sa hovorí veľký tresk. Stal sa všade naraz. Vesmír bol vtedy ako žiariaca hmla: svetlo v nej stále do niečoho narážalo. Ako vesmír rástol, chladol. Keď ochladol dosť, hmla sa rozplynula a svetlo sa rozletelo."),
S(K("V roku 1964 dvaja vedci nevedeli odstrániť šum"), "Fyzici vypočítali, že ak bol vesmír kedysi žeravá hmla, jej svetlo by malo dodnes prilietať zo všetkých strán. Rastúci vesmír by ho pritom posunul k červenej ako svetlo galaxií, len oveľa viac: až na rádiové vlny. V roku 1964 dvaja vedci nevedeli odstrániť šum z rádiovej antény. Prichádzal zo všetkých strán rovnako. Bolo to presne to svetlo."),
]
