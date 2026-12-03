# Étape 6 – Mini-projet : le jeu de réflexes
# Modules : LED RGB KY-016 + bouton KY-004 + buzzer passif KY-006 (tout reste branché)
#
# Déroulement d'une manche :
#   1. la LED est éteinte pendant une durée au hasard (entre 2 et 5 secondes)
#   2. si le joueur appuie trop tôt : faux départ! (LED rouge, son grave)
#   3. sinon, la LED devient verte avec un bip : le joueur doit appuyer le plus vite possible
#   4. on mesure son temps de réaction
# Chaque joueur joue NB_MANCHES manches, puis on affiche le classement.

from gpiozero import Button, RGBLED, TonalBuzzer
from time import sleep, monotonic
from random import uniform

NB_MANCHES = 3

bouton = Button(23)
led = RGBLED(red=17, green=27, blue=22)
buzzer = TonalBuzzer(18, octaves=2)


# ---------------------------------------------------------------------------
# Partie 1 : fonctions de calcul (aucun matériel requis, testées par des assert)
# ---------------------------------------------------------------------------
# Retourne la moyenne d'une liste de nombres (on suppose que la liste n'est pas vide)
def moyenne(valeurs):
    # À FAIRE 6.1
    return 0.0


# Retourne la plus petite valeur d'une liste, SANS utiliser la fonction min()
def meilleur(valeurs):
    # À FAIRE 6.1
    return 0.0


# Reçoit un dictionnaire {nom: [temps, temps, ...]} et retourne une liste de
# tuples (moyenne, nom) triée du plus rapide au plus lent.
# Les joueurs sans aucun temps valide (que des faux départs!) ne sont pas classés.
# Astuce : sorted() trie des tuples selon leur premier élément.
def classement(scores):
    # À FAIRE 6.1
    return []


def tester_calculs():
    assert moyenne([0.25, 0.75]) == 0.5
    assert meilleur([0.4, 0.25, 0.3]) == 0.25
    scores = {"Ada": [0.5, 0.5], "Alan": [0.25, 0.25], "Grace": []}
    assert classement(scores) == [(0.25, "Alan"), (0.5, "Ada")]
    print("Les calculs fonctionnent!")


# ---------------------------------------------------------------------------
# Partie 2 : une manche
# ---------------------------------------------------------------------------
# Fonction fournie : attend `duree` secondes.
# Retourne False dès que le bouton est enfoncé (faux départ), True sinon.
def attendre_sans_tricher(duree):
    debut = monotonic()
    while monotonic() - debut < duree:
        if bouton.is_pressed:
            return False
        sleep(0.005)
    return True


# Joue une manche et retourne le temps de réaction en secondes,
# ou None s'il y a eu un faux départ
def jouer_manche():
    bouton.wait_for_release()   # au cas où le joueur garde le doigt sur le bouton
    led.off()
    # À FAIRE 6.2 :
    #   - attendre une durée au hasard entre 2 et 5 s : uniform(2, 5)
    #   - faux départ : LED rouge, note grave "C3" pendant 0.5 s, retourner None
    #   - sinon : LED verte, buzzer.play("A5"), noter l'heure de départ avec monotonic()
    #   - attendre l'appui, arrêter le buzzer, calculer le temps de réaction
    #   - éteindre la LED et retourner le temps
    return None


# ---------------------------------------------------------------------------
# Partie 3 : la partie complète
# ---------------------------------------------------------------------------
def jouer_partie():
    scores = {}

    # À FAIRE 6.3 a) : demander le nom des joueurs avec input() jusqu'à ce qu'on
    #                  entre un nom vide ; chaque joueur commence avec une liste vide

    # À FAIRE 6.3 b) : pour chaque joueur, pour chaque manche :
    #   - input(f"{nom}, manche {no}/{NB_MANCHES} : appuyez sur Entrée quand vous êtes prêt")
    #   - jouer la manche ; afficher "Faux départ!" ou le temps en millisecondes
    #   - ajouter le temps valide dans la liste du joueur

    # À FAIRE 6.3 c) : afficher le classement :
    #   1. Alan     moyenne  250 ms   meilleur  240 ms
    #   2. Ada      moyenne  310 ms   meilleur  280 ms


# Décommentez ce que vous voulez exécuter
tester_calculs()
# print(jouer_manche())
# jouer_partie()
