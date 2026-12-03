# Étape 5B – Un vrai thermomètre
# Modules : sonde de température DS18B20 (KY-001) + LED RGB KY-016 (toujours branchée)
# La sonde communique avec le protocole « 1-Wire ». Linux s'occupe de tout et écrit
# la mesure dans un fichier texte : il ne reste qu'à lire et découper une str!

from gpiozero import RGBLED
from time import sleep
import os

led = RGBLED(red=17, green=27, blue=22)

COULEURS = {"bleu": (0, 0, 1), "vert": (0, 1, 0), "rouge": (1, 0, 0)}

# Chaque sonde 1-Wire branchée apparaît comme un dossier dans celui-ci.
# Le nom du dossier d'une sonde DS18B20 commence toujours par "28-".
DOSSIER_1WIRE = "/sys/bus/w1/devices"


# Fonction fournie : retourne tout le contenu d'un fichier texte dans une str
def lire_fichier(chemin):
    with open(chemin) as fichier:
        return fichier.read()


# Retourne le chemin complet du fichier de la sonde, ou None si aucune sonde n'est trouvée
def trouver_sonde():
    # os.listdir() retourne la liste des noms contenus dans un dossier
    for nom in os.listdir(DOSSIER_1WIRE):
        if nom.startswith("28-"):
            return DOSSIER_1WIRE + "/" + nom + "/w1_slave"
    return None


# ---------------------------------------------------------------------------
# Exercice 5.4 : afficher le contenu brut
# ---------------------------------------------------------------------------
def exercice_5_4():
    chemin = trouver_sonde()
    assert chemin is not None, "Aucune sonde trouvée : vérifiez le branchement sur la broche 7"
    print(chemin)
    print(lire_fichier(chemin))


# ---------------------------------------------------------------------------
# Exercice 5.5 : extraire la température de la str
# ---------------------------------------------------------------------------
# Le fichier contient deux lignes qui ressemblent à ceci :
#   72 01 4b 46 7f ff 0e 10 57 : crc=57 YES
#   72 01 4b 46 7f ff 0e 10 57 t=23125
# - Si la 1re ligne ne se termine pas par "YES", la lecture est mauvaise : retourner None
# - Sinon, la température en millièmes de degré est après "t=" : 23125 -> 23.125 °C
def convertir_lecture(contenu):
    # À FAIRE 5.5 : split(), endswith(), find() et les tranches [debut:] sont vos amis
    return None


def exercice_5_5():
    bonne = "72 01 4b 46 7f ff 0e 10 57 : crc=57 YES\n72 01 4b 46 7f ff 0e 10 57 t=23125\n"
    mauvaise = "72 01 4b 46 7f ff 0e 10 57 : crc=12 NO\n72 01 4b 46 7f ff 0e 10 57 t=23125\n"
    negative = "f6 ff 4b 46 7f ff 0a 10 a1 : crc=a1 YES\nf6 ff 4b 46 7f ff 0a 10 a1 t=-625\n"
    assert convertir_lecture(bonne) == 23.125
    assert convertir_lecture(mauvaise) is None
    assert convertir_lecture(negative) == -0.625
    print("Tous les tests passent!")


# ---------------------------------------------------------------------------
# Exercice 5.6 : thermomètre lumineux
# ---------------------------------------------------------------------------
# Retourne "bleu" sous 22 °C, "vert" de 22 °C jusqu'à 27 °C (exclus), "rouge" à 27 °C et plus
def couleur_temperature(temperature):
    # À FAIRE 5.6
    return "vert"


def exercice_5_6():
    assert couleur_temperature(18.0) == "bleu"
    assert couleur_temperature(22.0) == "vert"
    assert couleur_temperature(26.9) == "vert"
    assert couleur_temperature(27.0) == "rouge"
    chemin = trouver_sonde()
    assert chemin is not None, "Aucune sonde trouvée : vérifiez le branchement sur la broche 7"
    # À FAIRE 5.6 : pendant 60 secondes, lire la température chaque seconde,
    # l'afficher et colorer la LED. Pincez la sonde entre vos doigts pour la réchauffer!
    led.off()


# Décommentez l'exercice que vous voulez exécuter
exercice_5_4()
# exercice_5_5()
# exercice_5_6()
