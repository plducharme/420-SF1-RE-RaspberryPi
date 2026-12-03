# 420-SF1-RE – Atelier : Introduction au Raspberry Pi 5

**Durée :** 3 heures  **Équipes :** 2 ou 3 personnes, un kit par équipe
**Évaluation :** atelier formatif. Faites valider chaque **✅ point de contrôle** par l'enseignant.

Jusqu'ici, vos programmes Python affichaient du texte à l'écran. Aujourd'hui, ils vont **allumer des lumières, jouer de la musique et réagir au monde réel**. Vous utiliserez exactement le même Python que dans le cours : des variables, des conditions, des boucles, des fonctions, des listes et des dictionnaires.

## Objectifs

- Démarrer un Raspberry Pi et y exécuter un programme Python.
- Comprendre la différence entre une **sortie** (LED, buzzer) et une **entrée** (bouton, capteur).
- Brancher des composants sur une platine d'essai sans rien briser.
- Réutiliser vos notions de Python (str, listes, dictionnaires, fonctions) pour contrôler du matériel.

## Matériel de votre équipe

| Matériel | Utilisé à l'étape |
|---|---|
| Raspberry Pi 5 dans son boîtier, alimentation USB-C, câble micro-HDMI | toutes |
| Écran, clavier et souris | toutes |
| Platine d'essai (*breadboard*) et fils de raccordement | 2 à 6 |
| Module **LED RGB KY-016** (grosse LED ronde transparente) | 2 à 6 |
| Module **bouton-poussoir KY-004** | 3 et 6 |
| Module **buzzer passif KY-006** (pas d'autocollant sur le dessus) | 4 et 6 |
| 2 **capteurs mystères** (voir l'étape 5A) | 5A |
| Module **sonde de température DS18B20 KY-001** | 5B |

---

## ⚠️ Règles de sécurité (à lire AVANT de brancher quoi que ce soit)

1. **Ne branchez jamais rien sur les broches 2 et 4 (5 V).** Les broches du Pi fonctionnent en **3,3 V** : du 5 V sur une broche GPIO peut détruire le Raspberry Pi.
2. **Ne reliez jamais directement une broche d'alimentation (3,3 V ou 5 V) à une broche GND.** C'est un court-circuit.
3. **Arrêtez votre programme** (bouton rouge *Stop* de Thonny) avant de déplacer un fil.
4. **Faites vérifier votre premier branchement** par l'enseignant avant de l'essayer.
5. N'utilisez **que** les modules de votre sac. Certains modules du kit (laser, relais, LED sans résistance) sont dangereux pour vos yeux ou pour le Pi.
6. À la fin, **éteignez le Pi par le menu** avant de débrancher l'alimentation. Sinon, la carte microSD peut être corrompue.

---

## Comprendre les broches GPIO

Le connecteur de 40 broches du Pi s'appelle le **GPIO** (*General Purpose Input/Output*). Chaque broche a **deux numéros**, ce qui cause beaucoup de confusion :

- le **numéro physique** (1 à 40), soit sa position sur le connecteur;
- le **numéro GPIO**, celui qu'on écrit **dans le code Python**.

> Dans le code, `LED(17)` veut dire « GPIO 17 », c'est-à-dire la **broche physique 11**!

Voici les 18 premières broches, les seules dont nous aurons besoin. La broche 1 est sur la rangée **intérieure**, au bout le plus **éloigné des ports USB**.

```
                       intérieur  extérieur
                           ↓          ↓
          Rail +  ◄── 3V3  (1)  (2)   5V   ⛔ INTERDIT
                     GPIO2  (3)  (4)   5V   ⛔ INTERDIT
                     GPIO3  (5)  (6)   GND  ──► Rail −
     Sonde DS18B20 ◄ GPIO4  (7)  (8)   GPIO14
                       GND  (9)  (10)  GPIO15
         LED rouge ◄ GPIO17 (11) (12)  GPIO18 ► Buzzer
          LED vert ◄ GPIO27 (13) (14)  GND
          LED bleu ◄ GPIO22 (15) (16)  GPIO23 ► Bouton
                       3V3 (17) (18)  GPIO24 ► Capteur mystère
```

💡 Dans un terminal du Pi, la commande `pinout` affiche un dessin du connecteur avec tous les numéros.

⚠️ Les tutoriels sur Internet utilisent souvent la bibliothèque `RPi.GPIO`, qui **ne fonctionne pas sur le Raspberry Pi 5**. Nous utilisons `gpiozero`, déjà installée.

## Comprendre la platine d'essai (*breadboard*)

```
  − +                                       + −
  │ │   a b c d e       f g h i j           │ │
  │ │ 1 ●─●─●─●─●       ●─●─●─●─● 1         │ │
  │ │ 2 ●─●─●─●─●       ●─●─●─●─● 2         │ │
  │ │ 3 ●─●─●─●─●       ●─●─●─●─● 3         │ │
  ┆ ┆        ↑   canal central   ↑          ┆ ┆
```

- Dans chaque **rangée numérotée**, les 5 trous **a à e** sont reliés entre eux. Il en va de même pour les trous **f à j**. Le canal central sépare les deux moitiés.
- Les **rails** sur les côtés (lignes rouge **+** et bleue **−**) sont reliés **sur toute la longueur**. On s'en sert pour distribuer l'alimentation :
  - broche physique **1 (3V3)** → rail **+** (fil rouge, si possible);
  - broche physique **6 (GND)** → rail **−** (fil noir, si possible).
- Chaque module se plante **verticalement** (une broche par rangée). On relie ensuite chaque rangée au bon endroit avec un fil.

## Les modules du kit

Les modules sont conçus pour Arduino, mais ceux de votre sac fonctionnent avec le Pi. Leurs broches sont identifiées sur le circuit imprimé :

| Inscription | Signification | Va vers… |
|---|---|---|
| `-` ou `G` ou `GND` | masse | rail **−** |
| broche du milieu, `+` ou `VCC` | alimentation | rail **+** (3,3 V) |
| `S`, `DO` ou `OUT` | signal | une broche GPIO |
| `AO` | signal analogique | ⛔ **ne pas brancher** (le Pi n'a pas d'entrée analogique) |

## Tableau de branchement complet

À la fin de l'atelier, tout ceci sera branché en même temps. Ajoutez les modules **un à la fois**, à l'étape indiquée.

| Module | Broche du module | Broche physique du Pi | GPIO dans le code |
|---|---|---|---|
| Alimentation | – | 1 (3V3) → rail + | – |
| Alimentation | – | 6 (GND) → rail − | – |
| LED RGB KY-016 | R | 11 | 17 |
| | G | 13 | 27 |
| | B | 15 | 22 |
| | − | rail − | – |
| Bouton KY-004 | S | 16 | 23 |
| | milieu (+) | rail + | – |
| | − | rail − | – |
| Buzzer passif KY-006 | S | 12 | 18 |
| | − | rail − | – |
| Capteur mystère | S / DO / OUT | 18 | 24 |
| | + / VCC | rail + | – |
| | − / G / GND | rail − | – |
| Sonde DS18B20 KY-001 | S | 7 | 4 |
| | milieu (+) | rail + | – |
| | − | rail − | – |

---

## Étape 1 – Démarrer le Pi et lire la température du processeur (15 min)

1. Branchez l'écran sur le port micro-HDMI **le plus près de la prise USB-C**, puis le clavier et la souris. Branchez l'alimentation **en dernier** : le Pi démarre tout seul.
2. Ouvrez un terminal (icône d'écran noir dans la barre du haut) et tapez `pinout`. Repérez les broches 1, 6, 11 et 12 sur votre Pi.
3. Ouvrez **Thonny** (Menu ▸ Programmation ▸ Thonny, ou *Programming* si le menu est en anglais). C'est un éditeur Python simple, déjà installé sur le Pi. Ouvrez le fichier `etape1_temperature_cpu.py` dans le dossier `atelier`.
4. Exécutez-le avec le bouton vert ▶ (ou F5). Le bouton rouge *Stop* arrête un programme.

Les exercices sont des **fonctions** appelées en bas du fichier. Pour passer à l'exercice suivant, mettez l'appel courant en commentaire et retirez le `#` devant le suivant.

- **1.1** Exécutez l'exercice et observez le contenu brut du fichier. Linux représente **tout** sous forme de fichiers texte, même la température du processeur!
- **1.2** Complétez `convertir_millidegres()` pour que les `assert` passent.
- **1.3** Surveillez la température pendant 20 secondes, puis affichez le minimum, le maximum et la moyenne.

> ✅ **Point de contrôle 1** : montrez les statistiques de température à l'enseignant.

## Étape 2 – Allumer une LED de couleur (25 min)

**Branchement :** les deux fils d'alimentation vers les rails (broches 1 et 6), puis la LED RGB. Faites vérifier par l'enseignant!

Une LED RGB contient en fait **trois** petites LED : rouge, verte et bleue. En les mélangeant, on obtient toutes les couleurs. Dans `gpiozero`, une couleur est un tuple `(rouge, vert, bleu)` où chaque valeur va de 0 à 1.

- **2.1** Exécutez l'exercice. La LED affiche-t-elle bien rouge, vert, puis bleu? Sur certains modules, **les inscriptions R et B sont inversées**. Si c'est le cas, corrigez les constantes `BROCHE_...` dans le code plutôt que de rebrancher.
- **2.2** Ajoutez les couleurs `jaune`, `cyan`, `magenta`, `blanc` et `orange` au dictionnaire `COULEURS`. Complétez `afficher_couleur(nom)`, puis la boucle de `exercice_2_2()` pour que l'utilisateur puisse taper des noms de couleurs (`" Rouge "` doit fonctionner aussi).
- **2.3** Complétez `jouer_sequence()` pour faire un feu de circulation. Créez ensuite votre propre séquence.
- **Défi 2.4** Faites un fondu du rouge vers le bleu en 2 secondes.

> ✅ **Point de contrôle 2** : montrez votre séquence personnalisée.

## Étape 3 – Lire un bouton (25 min)

**Branchement :** ajoutez le bouton KY-004 (la LED reste branchée).

Le bouton est une **entrée** : c'est le programme qui *lit* son état. `bouton.is_pressed` vaut `True` ou `False`, et `bouton.wait_for_press()` bloque le programme jusqu'à l'appui.

- **3.1** Exécutez l'exercice. Si « Appuyé! » s'affiche alors que vous ne touchez à rien, appelez l'enseignant.
- **3.2** La LED doit s'allumer en blanc **seulement pendant** que le bouton est enfoncé.
- **3.3** Chaque appui fait passer la LED à la couleur suivante de `ORDRE_COULEURS`, et revient au début après la dernière.
- **Défi 3.4** Construisez un décodeur de code Morse : un appui court donne `.`, un appui long donne `-`.

> ✅ **Point de contrôle 3** : montrez le changement de couleur à chaque appui.

☕ **Pause de 10 minutes.** Arrêtez votre programme avant de quitter.

## Étape 4 – Jouer de la musique (25 min)

**Branchement :** ajoutez le **buzzer passif** KY-006. Attention de ne pas le confondre avec le buzzer actif KY-012, qui porte souvent un autocollant sur le dessus et ne peut jouer qu'une seule note.

Un buzzer passif vibre à la fréquence qu'on lui envoie. 440 vibrations par seconde (440 Hz) donnent le « la » des musiciens, noté `"A4"`.

| Notation anglaise | C | D | E | F | G | A | B |
|---|---|---|---|---|---|---|---|
| Notation française | do | ré | mi | fa | sol | la | si |

- **4.1** Écoutez le « la », puis jouez la gamme de `C4` à `C5` avec une boucle.
- **4.2** Complétez `jouer(melodie)`. Une mélodie est une **liste de tuples** `(note, durée)`. La note `None` représente un silence.
- **4.3** Associez une couleur à chaque note (dictionnaire `COULEUR_DE_NOTE`) et modifiez `jouer()` pour que la LED change de couleur avec la musique.
- **4.4** Transcrivez *Frère Jacques* (chanson traditionnelle). Chaque ligne se joue **deux fois**. Durées : noire = 0.4 s, blanche = 0.8 s, croche = 0.2 s.

| Ligne | Notes (durée) |
|---|---|
| 1 | C4 (0.4) · D4 (0.4) · E4 (0.4) · C4 (0.4) |
| 2 | E4 (0.4) · F4 (0.4) · G4 (0.8) |
| 3 | G4 (0.2) · A4 (0.2) · G4 (0.2) · F4 (0.2) · E4 (0.4) · C4 (0.4) |
| 4 | C4 (0.4) · G3 (0.4) · C4 (0.8) |

- **Défi 4.5** Programmez une sirène de pompiers.

> ✅ **Point de contrôle 4** : faites écouter *Frère Jacques* en couleurs.

## Étape 5 – Les capteurs (25 min)

Faites **5A ou 5B** selon ce que l'enseignant vous indique, puis l'autre si vous avez le temps.

### 5A – Le capteur mystère

**Branchement :** prenez un capteur mystère dans votre sac et branchez sa sortie numérique (`S`, `DO` ou `OUT`) sur la broche physique **18**, puis son alimentation sur les rails. Ne branchez **jamais** la broche `AO`.

Capteurs mystères possibles :

| Module | Comment le déclencher |
|---|---|
| KY-020 interrupteur à bille | pencher le module |
| KY-002 capteur de choc | taper sur le module |
| KY-031 capteur de frappe | taper sur le module |
| KY-036 capteur tactile | toucher la tige métallique |
| KY-032 détecteur d'obstacle | approcher la main des deux LED |
| KY-033 suiveur de ligne | approcher une feuille blanche ou noire |
| KY-010 barrière optique | glisser un papier dans la fente |
| KY-037 / KY-038 microphone | taper des mains (ajuster la petite vis bleue) |
| KY-026 détecteur de flamme | pointer une télécommande de télé et appuyer (infrarouge!) |

- **5.1** Observez les valeurs. Laquelle signifie « rien » et laquelle signifie « détection »? Mettez la bonne valeur dans `VALEUR_DETECTION`.
- **5.2** Comptez les détections. La LED doit être rouge pendant une détection et verte sinon.
- **5.3** Essayez un 2e capteur et notez vos observations dans le dictionnaire `OBSERVATIONS`.

### 5B – Un vrai thermomètre

**Branchement :** sonde DS18B20 (KY-001), signal sur la broche physique **7**.

- **5.4** Affichez le contenu brut du fichier de la sonde.
- **5.5** Complétez `convertir_lecture()` pour extraire la température de la str. Les 3 `assert` doivent passer.
- **5.6** Créez un thermomètre lumineux, puis pincez la sonde entre vos doigts pour faire changer la couleur.

> ✅ **Point de contrôle 5** : montrez votre compteur de détections ou votre thermomètre lumineux.

## Étape 6 – Mini-projet : le jeu de réflexes (30 min)

**Branchement :** la LED RGB, le bouton et le buzzer doivent être branchés (le capteur peut rester).

La LED s'allume au hasard et le premier à appuyer gagne… mais attention aux faux départs! Lisez le commentaire en haut de `etape6_jeu_reflexes.py`.

- **6.1** Complétez `moyenne()`, `meilleur()` et `classement()`. Ces fonctions n'utilisent **aucun matériel**, et les `assert` de `tester_calculs()` permettent de les vérifier. Au départ, une `AssertionError` est normale : c'est à vous de faire passer les tests!
- **6.2** Complétez `jouer_manche()` et testez-la seule (`print(jouer_manche())`).
- **6.3** Complétez `jouer_partie()` et affrontez votre équipe, puis l'équipe voisine!

**Défis**, si vous avez le temps :
- un son de victoire différent si le temps est sous 250 ms;
- un faux départ compte comme une pénalité de 1 seconde plutôt que d'être ignoré;
- le record de la partie clignote en magenta à la fin.

> ✅ **Point de contrôle 6** : faites une partie contre l'enseignant.

## Rangement (10 min)

1. Arrêtez votre programme, puis **éteignez le Pi** par le menu principal (*Shutdown* / *Éteindre*). Attendez que le voyant du Pi passe au rouge.
2. Débranchez l'alimentation, puis les fils du Pi (tirez sur le connecteur, pas sur le fil).
3. Remettez **tous** les modules et les fils dans le sac. Vérifiez avec la liste du matériel.

---

## Aide-mémoire `gpiozero`

```python
from gpiozero import RGBLED, Button, TonalBuzzer, DigitalInputDevice

led = RGBLED(red=17, green=27, blue=22)
led.color = (1, 0.5, 0)       # orange
led.off()

bouton = Button(23)
bouton.is_pressed             # True ou False
bouton.wait_for_press()       # bloque jusqu'à l'appui
bouton.wait_for_press(timeout=2)   # retourne False si rien après 2 s
bouton.wait_for_release()

buzzer = TonalBuzzer(18, octaves=2)
buzzer.play("C4")             # joue jusqu'au prochain play() ou stop()
buzzer.stop()

capteur = DigitalInputDevice(24)
capteur.value                 # 0 ou 1
```

## Problèmes fréquents

| Symptôme | Cause probable |
|---|---|
| Rien ne s'allume, aucune erreur | Mauvaise broche : avez-vous confondu numéro physique et numéro GPIO? Le `−` est-il sur le rail −? |
| Les couleurs sont inversées | Inscriptions du module erronées : corrigez les constantes dans le code |
| Erreur `GPIO busy` | Un autre programme utilise déjà la broche : arrêtez-le (Stop dans Thonny) |
| Le bouton est toujours « appuyé » | Le fil `S` n'est pas sur la broche 16, ou la broche du milieu n'est pas reliée au rail + |
| `ValueError` avec le buzzer | Note hors de la plage A2 à A6 |
| `Aucune sonde trouvée` | Sonde mal branchée (broche 7), ou le 1-Wire n'est pas activé : appelez l'enseignant |
