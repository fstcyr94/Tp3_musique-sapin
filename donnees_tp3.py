"""Données du TP3 - Le sapin musical (420-116-RI, A2026).

    FREQUENCES     : nom de note -> fréquence en hertz (Hz), silence (0) et de DO4 à DO6.
    SILENCE        : le silence s'écrit « - »; sa fréquence est 0 (zéro).
    INTENSITE_MIN, INTENSITE_MAX : intensité des lumières, en %.
    DUREE_MIN, DUREE_MAX         : durée d'une note, en millisecondes.
    DUREE_PAS          : la durée d'une note est un multiple de ce pas (ms).
    SILENCE_MAX        : durée maximale d'un silence (ms).
    DUREE_CHANSON_MAX  : durée totale maximale de la chanson (ms).
    NOTES_MIN_SAPIN    : nombre minimal de notes pour exporter vers le sapin.
    CHANSON_DEPART : la chanson de départ, « Vive le vent ». C'est une liste
                     de notes; chaque note est une liste [note, intensite, duree].

⚠️ NE PAS MODIFIER CE FICHIER.
"""

# --- Notes jouables (16) : silence + de DO4 à DO6 -----------------------
FREQUENCES = {
      "-": 0,
    "DO4": 262,
    "RE4": 294,
    "MI4": 330,
    "FA4": 349,
    "SOL4": 392,
    "LA4": 440,
    "SI4": 494,
    "DO5": 523,
    "RE5": 587,
    "MI5": 659,
    "FA5": 698,
    "SOL5": 784,
    "LA5": 880,
    "SI5": 988,
    "DO6": 1047,
}

SILENCE = "-"

# --- Limites d'une note -------------------------------------------------
INTENSITE_MIN = 0
INTENSITE_MAX = 100
DUREE_MIN = 50          # en millisecondes
DUREE_MAX = 2000
DUREE_PAS = 50          # une durée est un multiple de 50 ms

# --- Règles du spectacle ------------------------------------------------
SILENCE_MAX = 1000              # un silence dure au plus 1 s
DUREE_CHANSON_MAX = 60_000      # une chanson dure au plus 60 s
NOTES_MIN_SAPIN = 20            # au moins 20 notes pour passer sur le sapin

# --- La chanson de départ : Vive le vent (26 notes) ---------------------
# Chaque note : [note, intensite, duree]
CHANSON_DEPART = [
    ["MI4", 80, 300],
    ["MI4", 80, 300],
    ["MI4", 100, 600],
    ["MI4", 80, 300],
    ["MI4", 80, 300],
    ["MI4", 100, 600],
    ["MI4", 80, 300],
    ["SOL4", 80, 300],
    ["DO4", 90, 450],
    ["RE4", 60, 150],
    ["MI4", 100, 1200],
    ["FA4", 70, 300],
    ["FA4", 70, 300],
    ["FA4", 70, 450],
    ["FA4", 50, 150],
    ["FA4", 70, 300],
    ["MI4", 70, 300],
    ["MI4", 70, 300],
    ["MI4", 50, 150],
    ["MI4", 50, 150],
    ["MI4", 80, 300],
    ["RE4", 80, 300],
    ["RE4", 80, 300],
    ["MI4", 80, 300],
    ["RE4", 90, 600],
    ["SOL4", 100, 600],
]
