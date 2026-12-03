# Vérification d'un kit avant l'atelier (à exécuter par l'enseignant sur chaque Pi)
# Brancher : LED RGB (GPIO 17/27/22), bouton (GPIO 23), buzzer passif (GPIO 18),
#            sonde DS18B20 (GPIO 4), un capteur numérique (GPIO 24)

from gpiozero import RGBLED, Button, TonalBuzzer, DigitalInputDevice
from time import sleep
import os

led = RGBLED(red=17, green=27, blue=22)
bouton = Button(23)
buzzer = TonalBuzzer(18, octaves=2)
capteur = DigitalInputDevice(24)

resultats = {}

# Température du processeur (aucun branchement)
with open("/sys/class/thermal/thermal_zone0/temp") as fichier:
    print(f"Processeur : {int(fichier.read().strip()) / 1000:.1f} °C")

# LED : l'enseignant confirme visuellement l'ordre des couleurs
for nom, couleur in [("ROUGE", (1, 0, 0)), ("VERT", (0, 1, 0)), ("BLEU", (0, 0, 1))]:
    print("La LED devrait être", nom)
    led.color = couleur
    sleep(1)
led.off()
reponse = input("Les couleurs étaient-elles dans l'ordre rouge, vert, bleu? (o/n) ")
resultats["LED RGB"] = reponse.strip().lower() == "o"

# Buzzer : gamme montante
for note in ["C4", "E4", "G4", "C5"]:
    buzzer.play(note)
    sleep(0.25)
buzzer.stop()
reponse = input("Avez-vous entendu 4 notes montantes? (o/n) ")
resultats["Buzzer passif"] = reponse.strip().lower() == "o"

# Bouton : il ne doit pas être « appuyé » au repos, puis doit réagir dans les 10 s
if bouton.is_pressed:
    print("Le bouton semble appuyé au repos : module inversé ou mal branché")
    resultats["Bouton"] = False
else:
    print("Appuyez sur le bouton (10 secondes)…")
    resultats["Bouton"] = bouton.wait_for_press(timeout=10)

# Capteur numérique : on affiche simplement sa valeur au repos
print("Capteur sur GPIO 24, valeur au repos :", capteur.value)

# Sonde DS18B20 : le 1-Wire doit être activé et la sonde détectée
dossier = "/sys/bus/w1/devices"
sondes = []
if os.path.isdir(dossier):
    for nom in os.listdir(dossier):
        if nom.startswith("28-"):
            sondes.append(nom)
if len(sondes) > 0:
    with open(dossier + "/" + sondes[0] + "/w1_slave") as fichier:
        print("Sonde DS18B20 :", fichier.read().strip().split("\n")[-1])
    resultats["Sonde DS18B20"] = True
else:
    print("Aucune sonde : 1-Wire désactivé ou sonde mal branchée")
    resultats["Sonde DS18B20"] = False

print()
print("=== BILAN ===")
for element, ok in resultats.items():
    if ok:
        print(f"  OK       {element}")
    else:
        print(f"  ÉCHEC    {element}")
