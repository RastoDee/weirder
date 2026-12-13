# -*- coding: utf-8 -*-
# Texty okna „Ešte raz, pomalšie“ (tlačidlo „Pomalšie“ na vybraných ťažkých kartách).
# Píše ich Obsah / Oponentúra, len po Rastovom Y. Mechanika okna je v pomalsie.py (Appka).
#
# Kľúč: (deň, karta), obe od 1, ako ich Rasto volá (D24 K5 = (24, 5)).
# Hodnota: dict(
#   h=T(sk, en, de),            nadpis okna
#   kroky=[T(...), ...],        3 až 5 krátkych krokov, každý jedna-dve vety
#   zivot=T(...),               jeden príklad zo života (rámik „Zo života“)
# )
# Hlavný text karty sa kvôli oknu nemení ani nepredlžuje: okno je druhý pokus, nie pokračovanie.
T = lambda sk, en, de: (sk, en, de)
P = {
    (3, 5): dict(
        h=T("Ako môže byť elektrón vlna aj bodka",
            "How an electron can be a wave and a dot",
            "Wie ein Elektron Welle und Punkt sein kann"),
        kroky=[
            T("Hoď do rybníka dva kamene naraz. Od každého sa šíria kruhy. Kde sa stretnú dva vrcholy, hladina vyskočí vyššie. Kde sa stretne vrchol s dolinou, hladina ostane pokojná.",
              "Throw two stones into a pond at once. Rings spread from each. Where two crests meet, the water jumps higher. Where a crest meets a trough, the water stays calm.",
              "Wirf zwei Steine gleichzeitig in einen Teich. Von jedem breiten sich Ringe aus. Wo zwei Wellenberge zusammentreffen, springt das Wasser höher. Wo ein Berg auf ein Tal trifft, bleibt das Wasser ruhig."),
            T("S elektrónom je to rovnako. Kým letí, správa sa ako vlna. Tá prejde oboma štrbinami a za nimi sú z nej dve vlny, ako od dvoch kameňov.",
              "It is the same with the electron. While it flies, it behaves like a wave. The wave passes through both slits, and behind them there are two waves, as from two stones.",
              "Beim Elektron ist es genauso. Solange es fliegt, verhält es sich wie eine Welle. Sie geht durch beide Spalte, und dahinter sind es zwei Wellen, wie von zwei Steinen."),
            T("Na zadnej stene sa preto striedajú miesta, kde je vlna silná, s miestami, kde sa zrušila.",
              "On the back wall, places where the wave is strong therefore alternate with places where it cancelled out.",
              "An der Rückwand wechseln sich deshalb Stellen, an denen die Welle stark ist, mit Stellen ab, an denen sie sich ausgelöscht hat."),
            T("Elektrón však na stenu nedopadne rozmazaný. Dopadne celý, na jedno miesto, ako bodka. Vlna len určuje, kam dopadá často: kde je silná, tam často, kde sa zrušila, tam nikdy.",
              "Yet the electron does not land smeared out. It lands whole, in one place, as a dot. The wave only decides where it lands often: often where the wave is strong, never where it cancelled out.",
              "Das Elektron kommt aber nicht verschmiert an. Es trifft ganz auf, an einer Stelle, als Punkt. Die Welle bestimmt nur, wo es oft auftrifft: oft dort, wo sie stark ist, nie dort, wo sie sich ausgelöscht hat."),
            T("Jedna bodka neprezradí nič. Až keď ich dopadnú tisíce, vykreslia pásiky: husté tam, kde bola vlna silná, prázdne tam, kde sa zrušila.",
              "One dot reveals nothing. Only when thousands have landed do they draw stripes: dense where the wave was strong, empty where it cancelled out.",
              "Ein Punkt verrät nichts. Erst wenn Tausende aufgetroffen sind, zeichnen sie Streifen: dicht, wo die Welle stark war, leer, wo sie sich ausgelöscht hat."),
        ],
        zivot=T("Keď začne pršať, prvé kvapky na chodníku nič neprezradia. Po chvíli však vidíš suchý fľak pod stromom. Každá kvapka dopadla na jedno miesto, no až všetky spolu nakreslili tvar stromu. Tak bodky elektrónov nakreslia tvar vlny.",
                "When it starts to rain, the first drops on the pavement reveal nothing. After a while you see a dry patch under the tree. Each drop landed in one place, but only all of them together drew the shape of the tree. In the same way the dots of electrons draw the shape of the wave.",
                "Wenn es zu regnen beginnt, verraten die ersten Tropfen auf dem Gehweg nichts. Nach einer Weile siehst du einen trockenen Fleck unter dem Baum. Jeder Tropfen fiel auf eine Stelle, doch erst alle zusammen zeichneten die Form des Baums. So zeichnen die Punkte der Elektronen die Form der Welle."),
    ),
    (4, 5): dict(
        h=T("Prečo mačku neuvidíš živú aj mŕtvu naraz",
            "Why you never see the cat alive and dead at once",
            "Warum du die Katze nie lebendig und tot zugleich siehst"),
        kroky=[
            T("Na 3. deň elektrón robil pásiky len dovtedy, kým sa nedalo zistiť, ktorou štrbinou prešiel. Stačilo, aby po ňom pri štrbine ostala stopa, a pásiky zmizli.",
              "On day 3 the electron made stripes only as long as nothing could tell which slit it went through. A trace left at the slit was enough, and the stripes vanished.",
              "An Tag 3 machte das Elektron nur so lange Streifen, wie sich nicht feststellen ließ, durch welchen Spalt es ging. Eine Spur am Spalt genügte, und die Streifen verschwanden."),
            T("Stopu nemusí nikto čítať. Stačí, že sa vo svete niečo zmenilo podľa toho, čo sa stalo: pohla sa molekula vzduchu, zohrial sa kúsok prístroja.",
              "Nobody has to read the trace. It is enough that something in the world changed according to what happened: an air molecule moved, a bit of the device warmed up.",
              "Niemand muss die Spur lesen. Es genügt, dass sich in der Welt etwas danach verändert hat, was geschehen ist: Ein Luftmolekül hat sich bewegt, ein Stück des Geräts ist wärmer geworden."),
            T("V krabici s mačkou je takých stôp okamžite nespočetne veľa. Ak elektrón trafí, prístroj cvakne, jed sa vyleje, vzduch sa rozvíri, mačka dýcha inak.",
              "In the box with the cat there are countless such traces at once. If the electron hits, the device clicks, the poison spills, the air swirls, the cat breathes differently.",
              "In der Kiste mit der Katze gibt es sofort unzählige solche Spuren. Trifft das Elektron, klickt das Gerät, das Gift läuft aus, die Luft wirbelt, die Katze atmet anders."),
            T("Aby sa obe možnosti mohli ďalej prejavovať spolu, museli by sa všetky tie stopy dokonale zahladiť. Pri jednom elektróne to ide. Pri mačke z miliárd miliárd atómov nie.",
              "For both possibilities to keep showing up together, all those traces would have to be wiped out perfectly. With one electron that can be done. With a cat made of billions of billions of atoms it cannot.",
              "Damit sich beide Möglichkeiten weiter zusammen zeigen könnten, müssten all diese Spuren vollkommen verwischt werden. Bei einem Elektron geht das. Bei einer Katze aus Milliarden von Milliarden Atomen nicht."),
            T("Pri veľkých veciach preto „oboje naraz“ zmizne skôr, než sa dá čokoľvek postrehnúť. Ostáva otázka, prečo vidíme práve jeden výsledok. Na tú odpovedajú výklady z 33. dňa.",
              "With big things, “both at once” therefore vanishes before anything can be noticed. One question remains: why do we see exactly one result? The interpretations of day 33 try to answer it.",
              "Bei großen Dingen verschwindet „beides zugleich“ deshalb, bevor sich irgendetwas bemerken lässt. Bleibt die Frage, warum wir genau ein Ergebnis sehen. Darauf antworten die Deutungen von Tag 33."),
        ],
        zivot=T("Tajomstvo. Kým ho vie jeden človek, dá sa ešte udržať. Len čo zaznie v plnej triede, rozletí sa ďalej a nikto ho už nevezme späť. Stopa v krabici je tajomstvo povedané miliardám atómov naraz.",
                "A secret. While one person knows it, it can still be kept. Once it is said aloud in a full classroom, it spreads and nobody can take it back. A trace in the box is a secret told to billions of atoms at once.",
                "Ein Geheimnis. Solange es ein Mensch kennt, lässt es sich noch hüten. Sobald es in einer vollen Klasse fällt, verbreitet es sich und niemand holt es zurück. Eine Spur in der Kiste ist ein Geheimnis, das Milliarden Atomen zugleich verraten wurde."),
    ),
    (8, 5): dict(
        h=T("Prečo vlna nemôže mať presné miesto aj rýchlosť",
            "Why a wave cannot have an exact place and speed",
            "Warum eine Welle nicht Ort und Tempo genau haben kann"),
        kroky=[
            T("Z predošlej karty: rýchlosť elektrónu čítaš z toho, ako blízko pri sebe sú vrcholy jeho vlny. Miesto čítaš z toho, kde vlna je.",
              "From the previous card: you read the electron's speed from how close together the crests of its wave are. You read its place from where the wave is.",
              "Von der vorigen Karte: Die Geschwindigkeit des Elektrons liest du daran ab, wie dicht die Berge seiner Welle beieinanderliegen. Den Ort liest du daran ab, wo die Welle ist."),
            T("Vzdialenosť vrcholov sa dá určiť presne, len keď ich je veľa za sebou a všetky sú rovnako ďaleko. Taká vlna je dlhá. Rýchlosť z nej vyčítaš presne, ale elektrón môže byť kdekoľvek pozdĺž nej.",
              "The distance between crests can be told exactly only when there are many in a row, all equally far apart. Such a wave is long. You can read the speed from it exactly, but the electron may be anywhere along it.",
              "Der Abstand der Berge lässt sich nur genau bestimmen, wenn viele hintereinander kommen und alle gleich weit auseinanderliegen. So eine Welle ist lang. Die Geschwindigkeit liest du genau ab, aber das Elektron kann überall entlang der Welle sein."),
            T("Teraz chceš presné miesto. Vlna musí byť krátka, najlepšie jediný vrchol. Miesto je jasné.",
              "Now you want an exact place. The wave must be short, best a single crest. The place is clear.",
              "Jetzt willst du einen genauen Ort. Die Welle muss kurz sein, am besten ein einziger Berg. Der Ort ist klar."),
            T("Lenže z jediného vrcholu vzdialenosť medzi vrcholmi nevyčítaš. Chýba druhý vrchol, ku ktorému by sa merala. Rýchlosť tu nie je schovaná, taká vlna jednoducho jednu rýchlosť nemá.",
              "But from a single crest you cannot read a distance between crests. There is no second crest to measure to. The speed is not hidden here; such a wave simply has no single speed.",
              "Aus einem einzigen Berg lässt sich aber kein Abstand zwischen Bergen ablesen. Es fehlt der zweite Berg, zu dem man messen könnte. Die Geschwindigkeit ist hier nicht versteckt, so eine Welle hat einfach keine einzelne Geschwindigkeit."),
            T("Nejde teda o nešikovné meranie. Presné miesto aj presná rýchlosť by od tej istej vlny žiadali, aby bola dlhá aj krátka naraz.",
              "So this is not about clumsy measuring. An exact place and an exact speed would ask the same wave to be long and short at once.",
              "Es liegt also nicht an ungeschicktem Messen. Genauer Ort und genaue Geschwindigkeit würden von derselben Welle verlangen, lang und kurz zugleich zu sein."),
        ],
        zivot=T("Tleskni. Presne vieš, kedy zvuk zaznel, ale zaspievať ho nevieš, nemá výšku. Dlhý tón flauty má jasnú výšku, no trvá a nemá jeden okamih. Zvuk je tiež vlna a platí preň to isté.",
                "Clap your hands. You know exactly when the sound happened, but you cannot sing it; it has no pitch. A long note on a flute has a clear pitch, but it lasts and has no single moment. Sound is a wave too, and the same holds for it.",
                "Klatsch in die Hände. Du weißt genau, wann der Ton erklang, aber nachsingen kannst du ihn nicht, er hat keine Tonhöhe. Ein langer Flötenton hat eine klare Höhe, aber er dauert und hat keinen einzelnen Augenblick. Auch Schall ist eine Welle, und für ihn gilt dasselbe."),
    ),
}
