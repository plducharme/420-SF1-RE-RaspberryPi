# Étape 4 – Jouer de la musique
# Modules : buzzer PASSIF KY-006 + LED RGB KY-016 (toujours branchée)
# Notation anglaise des notes : C=do, D=ré, E=mi, F=fa, G=sol, A=la, B=si
# Le chiffre est l'octave : "C4" est le do du milieu du piano, "C5" est un do plus aigu.

from gpiozero import TonalBuzzer, RGBLED
from gpiozero.tones import Tone
from time import sleep

BROCHE_BUZZER = 18   # broche physique 12

# octaves=2 : le buzzer peut jouer de A2 à A6 (au-delà, Python lève une erreur)
buzzer = TonalBuzzer(BROCHE_BUZZER, octaves=2)
led = RGBLED(red=17, green=27, blue=22)

COULEURS = {
    "noir": (0, 0, 0),
    "rouge": (1, 0, 0),
    "orange": (1, 0.3, 0),
    "jaune": (1, 1, 0),
    "vert": (0, 1, 0),
    "cyan": (0, 1, 1),
    "bleu": (0, 0, 1),
    "magenta": (1, 0, 1),
}

# Une mélodie est une liste de tuples (note, durée en secondes).
# La note None représente un silence.
# « Au clair de la lune » (chanson traditionnelle française)
AU_CLAIR_DE_LA_LUNE = [
    ("C4", 0.4), ("C4", 0.4), ("C4", 0.4), ("D4", 0.4),
    ("E4", 0.8), ("D4", 0.8),
    ("C4", 0.4), ("E4", 0.4), ("D4", 0.4), ("D4", 0.4),
    ("C4", 1.6),
]


# ---------------------------------------------------------------------------
# Exercice 4.1 : une seule note
# ---------------------------------------------------------------------------
def exercice_4_1():
    buzzer.play("A4")   # le « la » des musiciens (440 Hz)
    sleep(0.5)
    buzzer.stop()
    # À FAIRE 4.1 : jouer la gamme C4 D4 E4 F4 G4 A4 B4 C5 avec une boucle for


# ---------------------------------------------------------------------------
# Exercice 4.2 : jouer une mélodie
# ---------------------------------------------------------------------------
# Joue chaque note de la mélodie pendant sa durée.
# Si la note est None, on fait silence pendant la durée.
# Astuce : après chaque note, un court silence (buzzer.stop() puis sleep(0.03))
# permet d'entendre deux notes identiques séparément.
def jouer(melodie):
    # À FAIRE 4.2
    pass


def exercice_4_2():
    jouer(AU_CLAIR_DE_LA_LUNE)


# ---------------------------------------------------------------------------
# Exercice 4.3 : une couleur par note
# ---------------------------------------------------------------------------
# La clé est la lettre de la note (sans l'octave) : "C4" et "C5" donnent "rouge"
COULEUR_DE_NOTE = {
    "C": "rouge",
    "D": "orange",
    # À FAIRE 4.3 : compléter pour E, F, G, A et B
}


# Retourne le nom de la couleur associée à une note comme "E4", ou "noir" pour None
def couleur_de_note(note):
    # À FAIRE 4.3 : utiliser le premier caractère de la str
    return "noir"


def exercice_4_3():
    assert couleur_de_note("C4") == "rouge"
    assert couleur_de_note("D5") == "orange"
    assert couleur_de_note(None) == "noir"
    # À FAIRE 4.3 : modifier jouer() pour que la LED prenne la couleur de chaque note
    jouer(AU_CLAIR_DE_LA_LUNE)
    led.off()


# ---------------------------------------------------------------------------
# Exercice 4.4 : Frère Jacques
# ---------------------------------------------------------------------------
def exercice_4_4():
    # À FAIRE 4.4 : construire la mélodie à partir de la partition du README.
    # Chaque ligne se répète deux fois : une liste multipliée par 2 (liste * 2)
    # et l'addition de listes (liste1 + liste2) vont vous sauver du temps!
    frere_jacques = []
    jouer(frere_jacques)
    led.off()


# ---------------------------------------------------------------------------
# Défi 4.5 : sirène de pompiers
# ---------------------------------------------------------------------------
def defi_4_5():
    # À FAIRE (défi) : faire monter la fréquence de 300 Hz à 1200 Hz, puis la
    # redescendre, 3 fois. Pour jouer une fréquence : buzzer.play(Tone(frequency=f))
    buzzer.stop()


# Décommentez l'exercice que vous voulez exécuter
exercice_4_1()
# exercice_4_2()
# exercice_4_3()
# exercice_4_4()
# defi_4_5()
