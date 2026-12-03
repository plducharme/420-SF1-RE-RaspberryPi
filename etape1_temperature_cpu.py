# Étape 1 – Premier programme sur le Raspberry Pi
# Aucun branchement n'est nécessaire : on lit la température du processeur.

from time import sleep

# Linux écrit la température du processeur dans ce fichier texte,
# en millièmes de degré Celsius (par exemple "48312\n" veut dire 48,312 °C)
FICHIER_TEMPERATURE_CPU = "/sys/class/thermal/thermal_zone0/temp"


# Fonction fournie : retourne tout le contenu d'un fichier texte dans une str
def lire_fichier(chemin):
    with open(chemin) as fichier:
        return fichier.read()


# ---------------------------------------------------------------------------
# Exercice 1.1 : afficher le contenu brut du fichier
# ---------------------------------------------------------------------------
def exercice_1_1():
    contenu = lire_fichier(FICHIER_TEMPERATURE_CPU)
    # repr() montre les caractères invisibles comme le saut de ligne "\n"
    print("Contenu brut du fichier :", repr(contenu))
    print("Type :", type(contenu))


# ---------------------------------------------------------------------------
# Exercice 1.2 : convertir le texte en degrés Celsius
# ---------------------------------------------------------------------------
# Reçoit une str comme "45000\n" et retourne un float comme 45.0
def convertir_millidegres(texte):
    # À FAIRE 1.2 : enlever le "\n" (strip), convertir en int, diviser par 1000
    return 0.0


# Retourne la température actuelle du processeur en °C
def temperature_cpu():
    return convertir_millidegres(lire_fichier(FICHIER_TEMPERATURE_CPU))


def exercice_1_2():
    # Ces tests doivent passer avant d'aller plus loin
    assert convertir_millidegres("45000\n") == 45.0
    assert convertir_millidegres("52500\n") == 52.5
    print(f"Température du processeur : {temperature_cpu():.1f} °C")


# ---------------------------------------------------------------------------
# Exercice 1.3 : surveiller la température pendant 20 secondes
# ---------------------------------------------------------------------------
def exercice_1_3():
    mesures = []

    # À FAIRE 1.3 a) : 20 fois de suite,
    #   - lire la température avec temperature_cpu()
    #   - l'ajouter à la liste mesures
    #   - l'afficher avec 1 décimale
    #   - attendre 1 seconde avec sleep(1)

    # À FAIRE 1.3 b) : afficher le minimum, le maximum et la moyenne des mesures


# Décommentez l'exercice que vous voulez exécuter
exercice_1_1()
# exercice_1_2()
# exercice_1_3()
