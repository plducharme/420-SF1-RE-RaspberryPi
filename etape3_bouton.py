# Étape 3 – Lire un bouton
# Modules : bouton-poussoir KY-004 + LED RGB KY-016 (toujours branchée)

from gpiozero import Button, RGBLED
from time import sleep, monotonic

BROCHE_BOUTON = 23   # broche physique 16

bouton = Button(BROCHE_BOUTON)
led = RGBLED(red=17, green=27, blue=22)

COULEURS = {
    "noir": (0, 0, 0),
    "rouge": (1, 0, 0),
    "vert": (0, 1, 0),
    "bleu": (0, 0, 1),
    "jaune": (1, 1, 0),
    "cyan": (0, 1, 1),
    "magenta": (1, 0, 1),
    "blanc": (1, 1, 1),
}


# ---------------------------------------------------------------------------
# Exercice 3.1 : attendre des appuis
# ---------------------------------------------------------------------------
def exercice_3_1():
    for i in range(5):
        print("Appuyez sur le bouton…")
        bouton.wait_for_press()     # le programme bloque ici jusqu'à l'appui
        print("Appuyé!")
        bouton.wait_for_release()   # puis ici jusqu'au relâchement
    print("Terminé")


# ---------------------------------------------------------------------------
# Exercice 3.2 : allumer la LED seulement pendant que le bouton est enfoncé
# ---------------------------------------------------------------------------
def exercice_3_2():
    print("Maintenez le bouton enfoncé (Stop pour arrêter)")
    while True:
        # À FAIRE 3.2 : si bouton.is_pressed est vrai, LED blanche, sinon LED éteinte
        sleep(0.01)


# ---------------------------------------------------------------------------
# Exercice 3.3 : changer de couleur à chaque appui
# ---------------------------------------------------------------------------
ORDRE_COULEURS = ["rouge", "jaune", "vert", "cyan", "bleu", "magenta"]


def exercice_3_3():
    compteur = 0
    # À FAIRE 3.3 : 12 fois de suite,
    #   - attendre un appui
    #   - augmenter le compteur et l'afficher
    #   - allumer la couleur suivante de ORDRE_COULEURS
    #     (après "magenta", on revient à "rouge" : pensez à l'opérateur %)
    #   - attendre le relâchement
    led.off()


# ---------------------------------------------------------------------------
# Défi 3.4 : appui court ou appui long?
# ---------------------------------------------------------------------------
# Retourne "." si la durée est plus petite que 0.3 seconde, sinon "-"
def symbole_morse(duree):
    # À FAIRE (défi)
    return ""


# Un petit dictionnaire de code Morse (complétez-le si vous voulez)
MORSE = {".-": "A", "-...": "B", "-.-.": "C", ".": "E", "....": "H",
         "..": "I", ".-..": "L", "--": "M", "---": "O", "...": "S", "-": "T"}


def defi_3_4():
    assert symbole_morse(0.1) == "."
    assert symbole_morse(0.8) == "-"
    # À FAIRE (défi) :
    #   - mesurer la durée de chaque appui avec monotonic() (au moment de l'appui
    #     et au moment du relâchement) et afficher "." ou "-"
    #   - accumuler les symboles dans une str
    #   - quand personne n'appuie pendant 1,5 seconde, la lettre est terminée :
    #     bouton.wait_for_press(timeout=1.5) retourne alors False au lieu de True
    #   - chercher la lettre dans MORSE (attention : la clé peut ne pas exister!),
    #     l'afficher, puis recommencer avec une str vide


# Décommentez l'exercice que vous voulez exécuter
exercice_3_1()
# exercice_3_2()
# exercice_3_3()
# defi_3_4()
