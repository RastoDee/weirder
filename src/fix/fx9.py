# piate kolo (posudok v4)
import glob, importlib.util, os
_cur = {}
for _fp in sorted(glob.glob(os.path.join(os.path.dirname(__file__), 'fx[1-8].py'))):
    _sp = importlib.util.spec_from_file_location('fxo', _fp); _md = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_md)
    for _o, _s, _e, _d in _md.F: _cur[_o] = _s
def K(prefix):
    m = [o for o, s in _cur.items() if s.startswith(prefix)]
    assert len(m) == 1, (prefix, len(m))
    return m[0]
F = [
(K("Farba je energia fotónu. Červený jej má málo"),
 "Farba je energia fotónu. Červený jej má málo, modrý viac, ultrafialový najviac. Pri bežnom svetle spustí reakciu v koži len fotón, ktorý má na ňu dosť energie. Koľko takých zásahov dostaneš, rozhodne, či sa spáliš.",
 "Colour is the photon's energy. Red has little, blue has more, ultraviolet the most. In ordinary light, only a photon with enough energy can set off the reaction in your skin. How many such hits you take decides whether you burn.",
 "Farbe ist die Energie des Photons. Rot hat wenig, Blau mehr, Ultraviolett am meisten. Bei normalem Licht löst nur ein Photon mit genug Energie die Reaktion in der Haut aus. Die Zahl solcher Treffer entscheidet über den Sonnenbrand."),
(K("Molekulu v koži rozbije len fotón"),
 "Reakciu v koži spustí len fotón, ktorý má na ňu dosť energie sám. Tisíc slabších ju nespustí. Je to ako hádzať do okna pingpongové loptičky: môže ich byť milión a sklo vydrží. Jeden kameň stačí. Výnimkou sú extrémne silné lasery: tam molekula pohltí dva fotóny naraz.",
 "Only a photon with enough energy on its own can set off the reaction in your skin. A thousand weaker ones will not. It is like throwing ping-pong balls at a window: a million of them and the glass holds. One stone is enough. The exception is extremely intense lasers, where a molecule can swallow two photons at once.",
 "Die Reaktion in der Haut löst nur ein Photon aus, das allein genug Energie hat. Tausend schwächere schaffen das nicht. Wie Tischtennisbälle gegen ein Fenster: eine Million, und das Glas hält. Ein Stein reicht. Ausnahme sind extrem starke Laser: Dort schluckt ein Molekül zwei Photonen auf einmal."),
(K("Väčšina svetla sa odrazí bezo zmeny"),
 "Väčšina rozptýleného svetla farbu nezmení. Zhruba jeden fotón z milióna však molekulu rozkmitá a odletí s trochu menšou energiou, teda s trochu inou farbou. Posun farby presne zodpovedá tónu molekuly.",
 "Most of the scattered light keeps its colour. But roughly one photon in a million sets the molecule vibrating and leaves with slightly less energy, so with a slightly different colour. The colour shift matches the molecule's note exactly.",
 "Das meiste gestreute Licht behält seine Farbe. Aber etwa eines von einer Million Photonen bringt das Molekül zum Schwingen und fliegt mit etwas weniger Energie davon, also mit leicht anderer Farbe. Die Farbverschiebung entspricht genau dem Ton des Moleküls."),
(K("O 95 percentách obsahu vesmíru"),
 "O 95 percentách energie vesmíru nevieme, čo sú zač",
 "For 95 percent of the universe's energy we do not know what it is",
 "Bei 95 Prozent der Energie des Universums wissen wir nicht, was sie ist"),
(K("Schrödinger si ju v roku 1935 vymyslel"),
 "Schrödinger si ju v roku 1935 vymyslel, aby ukázal, aké absurdné je preniesť kvantové pravidlá na veľké veci. Skutočnú mačku by vzduch a teplo prezradili skôr, než žmurkneš. Pri veľkých veciach okolie oboje naraz takmer okamžite skryje.",
 "Schrödinger invented it in 1935 to show how absurd it is to carry quantum rules over to big things. Air and heat would give a real cat away before you could blink. With big things the surroundings hide the both-at-once almost instantly.",
 "Schrödinger erfand sie 1935, um zu zeigen, wie absurd es ist, Quantenregeln auf große Dinge zu übertragen. Eine echte Katze würden Luft und Wärme verraten, bevor du blinzelst. Bei großen Dingen versteckt die Umgebung das Beides-zugleich fast sofort."),
(K("Čierna diera s hmotnosťou Slnka by mala teplotu"),
 "Čierna diera s hmotnosťou Slnka by mala teplotu šesťdesiat miliardtín stupňa nad absolútnou nulou. To je menej, než má žiarenie, ktoré vypĺňa vesmír, takže dnes viac pohltí, než vyžiari. Pri skutočnej čiernej diere to zatiaľ nikto nezmeral. V laboratóriách vidno podobný jav len v napodobeninách z prúdiacich kvapalín.",
 "A black hole with the Sun's mass would have a temperature of sixty billionths of a degree above absolute zero. That is colder than the radiation filling the universe, so today it swallows more than it gives off. Nobody has measured this on a real black hole yet. In labs a similar effect shows up only in imitations made of flowing fluids.",
 "Ein Schwarzes Loch mit Sonnenmasse hätte sechzig Milliardstel Grad über dem absoluten Nullpunkt. Das ist kälter als die Strahlung im All, also schluckt es heute mehr, als es abgibt. An einem echten Schwarzen Loch hat das noch niemand gemessen. Im Labor sieht man Ähnliches nur in Nachbildungen aus strömenden Flüssigkeiten."),
(K("Máme dve teórie, ktoré obstáli v každom teste"),
 "Máme dve teórie, ktoré obstáli v každom teste. Spojiť ich nevieme.",
 "We have two theories that have passed every test. We cannot join them.",
 "Wir haben zwei Theorien, die jeden Test bestanden haben. Vereinen können wir sie nicht."),
]
