# Étape 2 – Allumer une LED de couleur
# Module : LED RGB KY-016 (celle avec la grosse LED ronde transparente)

from gpiozero import RGBLED
from time import sleep

# Numéros GPIO (et non les numéros physiques des broches!)
BROCHE_ROUGE = 17   # broche physique 11
BROCHE_VERTE = 27   # broche physique 13
BROCHE_BLEUE = 22   # broche physique 15

led = RGBLED(red=BROCHE_ROUGE, green=BROCHE_VERTE, blue=BROCHE_BLEUE)

# Chaque couleur est un tuple (rouge, vert, bleu).
# Chaque valeur va de 0 (éteint) à 1 (pleine intensité) : 0.5 = à moitié.
COULEURS = {
    "noir": (0, 0, 0),
    "rouge": (1, 0, 0),
    "vert": (0, 1, 0),
    "bleu": (0, 0, 1),
    # À FAIRE 2.2 : ajouter "jaune", "cyan", "magenta", "blanc" et "orange"
}


# ---------------------------------------------------------------------------
# Exercice 2.1 : vérifier le branchement
# ---------------------------------------------------------------------------
def exercice_2_1():
    for nom in ["rouge", "vert", "bleu"]:
        print("Couleur attendue :", nom)
        led.color = COULEURS[nom]
        sleep(1)
    led.off()


# ---------------------------------------------------------------------------
# Exercice 2.2 : afficher une couleur à partir de son nom
# ---------------------------------------------------------------------------
# Allume la LED de la couleur demandée.
# Si le nom n'existe pas dans COULEURS : afficher un message et éteindre la LED.
def afficher_couleur(nom):
    # À FAIRE 2.2
    pass


def exercice_2_2():
    print("Couleurs connues :", list(COULEURS.keys()))
    nom = input("Couleur (ou « fin ») : ")
    while nom != "fin":
        # À FAIRE 2.2 : nettoyer la saisie (espaces, majuscules) puis afficher la couleur
        nom = input("Couleur (ou « fin ») : ")
    led.off()


# ---------------------------------------------------------------------------
# Exercice 2.3 : feu de circulation
# ---------------------------------------------------------------------------
# Une séquence est une liste de tuples (nom_de_couleur, durée_en_secondes)
SEQUENCE_FEU = [("vert", 3), ("jaune", 1), ("rouge", 3)]


# Joue la séquence le nombre de fois demandé, puis éteint la LED
def jouer_sequence(sequence, repetitions):
    # À FAIRE 2.3 : utiliser afficher_couleur() et sleep()
    pass


def exercice_2_3():
    jouer_sequence(SEQUENCE_FEU, 3)
    # À FAIRE 2.3 : créer et jouer votre propre séquence (gyrophare, discothèque…)


# ---------------------------------------------------------------------------
# Défi 2.4 : fondu du rouge vers le bleu en 2 secondes (100 petites étapes)
# ---------------------------------------------------------------------------
def defi_2_4():
    # À FAIRE (défi) : à chaque étape i (0 à 100), le rouge diminue et le bleu augmente
    pass


# Décommentez l'exercice que vous voulez exécuter
exercice_2_1()
# exercice_2_2()
# exercice_2_3()
# defi_2_4()
