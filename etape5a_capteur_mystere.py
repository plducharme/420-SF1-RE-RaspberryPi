# Étape 5A – Le capteur mystère
# Module : un capteur numérique choisi dans votre sac (voir la liste du README)
#          + LED RGB KY-016 (toujours branchée)
# Un capteur numérique ne donne que deux valeurs : 0 ou 1.
# À vous de découvrir laquelle veut dire « rien ne se passe » et laquelle veut dire « détection ».

from gpiozero import DigitalInputDevice, RGBLED
from time import sleep

BROCHE_CAPTEUR = 24   # broche physique 18

capteur = DigitalInputDevice(BROCHE_CAPTEUR)
led = RGBLED(red=17, green=27, blue=22)

NOM_DU_CAPTEUR = "à compléter"   # ex. : "KY-020 interrupteur à bille"

# À FAIRE 5.2 : après l'exercice 5.1, mettre ici la valeur (0 ou 1) qui signifie « détection »
VALEUR_DETECTION = 1


# ---------------------------------------------------------------------------
# Exercice 5.1 : observer
# ---------------------------------------------------------------------------
def exercice_5_1():
    print("Observation de", NOM_DU_CAPTEUR, "pendant 15 secondes")
    for i in range(75):
        print("Valeur :", capteur.value)
        sleep(0.2)


# ---------------------------------------------------------------------------
# Exercice 5.2 : compter les détections
# ---------------------------------------------------------------------------
def exercice_5_2():
    nb_detections = 0
    valeur_precedente = capteur.value
    print("Surveillance pendant 30 secondes…")
    for i in range(3000):
        valeur = capteur.value
        # À FAIRE 5.2 :
        #   - si la valeur vient de changer ET qu'elle vaut VALEUR_DETECTION :
        #     augmenter nb_detections et afficher "Détection no X"
        #   - LED rouge pendant une détection, verte sinon
        #   - mettre à jour valeur_precedente
        sleep(0.01)
    led.off()
    print("Nombre total de détections :", nb_detections)


# ---------------------------------------------------------------------------
# Exercice 5.3 : changer de capteur
# ---------------------------------------------------------------------------
# Branchez un 2e capteur mystère (même broche 18), refaites 5.1 et 5.2,
# puis notez vos découvertes dans ce dictionnaire et affichez-le joliment.
OBSERVATIONS = {
    # "KY-020 interrupteur à bille": "1 au repos, 0 quand on le penche",
}


def exercice_5_3():
    # À FAIRE 5.3 : afficher chaque capteur et son observation, une ligne par capteur
    pass


# Décommentez l'exercice que vous voulez exécuter
exercice_5_1()
# exercice_5_2()
# exercice_5_3()
