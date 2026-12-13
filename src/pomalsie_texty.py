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
}
