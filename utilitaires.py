"""
Auteur : Francis St-Cyr
"""

#####################################################################
#import
#####################################################################
import csv
import json
from colorama import Fore, Style, init
init(autoreset=True)
#####################################################################
#Constantes
#####################################################################
LETTRES_AVEC_ACCENT = "àâäéèêëîïôöùûüÿç-01"
LETTRE_SANS_ACCENT =  "aaaeeeeiioouuuyc oi"

#####################################################################
#   validation de données
#####################################################################

def lire_entier(message, minimum=0, maximum=99):
    """Demande un nombre entier jusqu'à ce que la saisie soit valide.

    Args:
        message (str): Le message affiché à l'utilisateur.
        minimum (int, optional): La plus petite valeur acceptée. Par défaut 0.
        maximum (int, optional): La plus grande valeur acceptée. Par défaut 99.

    Returns:
        int: L'entier saisi, compris entre minimum et maximum.
    """
    valide = False
    while not valide:
        try:
            valeur = int(input(message))
            if minimum <= valeur <= maximum:
                valide = True
            else:
                print(Fore.RED+ f"Erreur : entrez un nombre entre {minimum} et {maximum}."+ Style.RESET_ALL)
        except ValueError:
            print(Fore.RED + f"Erreur : ce n'est pas un nombre entier."+ Style.RESET_ALL)
    return valeur

def lire_reel(message, minimum=0.0):
    """Demande un nombre réel jusqu'à ce que la saisie soit valide.

    Args:
        message (str): Le message affiché à l'utilisateur.
        minimum (float, optional): La plus petite valeur acceptée. Par défaut 0.0.

    Returns:
        float: Le nombre saisi, supérieur ou égal à minimum.
    """
    valide = False
    while not valide:
        try:
            valeur = float(input(message))
            if valeur >= minimum:
                valide = True
            else:
                print(Fore.RED + f"Erreur : entrez un nombre supérieur ou égal à {minimum}.")
        except ValueError:
            print("Erreur : ce n'est pas un nombre valide.")
    return valeur

def lire_texte(message):
    """Pose une question fermée jusqu'à obtenir une réponse non-vide.

    Args:
        message (str): La question affichée à l'utilisateur.

    Returns:
        string: Le texte saisi par l'utilisateur
    """

    texte = input(message).strip()
    while texte == "":
        print(Fore.RED + f"Le nom ne peut pas être vide.")
        texte = input(message).strip()
    return texte

def normaliser(texte):
    """Prend un texte pour y enlerver les espaces autours, mettre en minuscule, 
    remplacer les lettres accentués par la lettre sans accent et les traits d'union par des espaces.

    Args:
        texte (str): Le texte à normaliser

    Returns:
        str : Le texte normalisé
    """
    lettre_corrige = []
    texte = texte.lower()
    for i in texte:
        if i in LETTRES_AVEC_ACCENT and i not in lettre_corrige:
            normalise = LETTRES_AVEC_ACCENT.find(i)
            correction = texte.find(i)
            texte = texte.replace(texte[correction], LETTRE_SANS_ACCENT[normalise])
            lettre_corrige.append(i)
            
           
    return texte.lower().strip()

def lire_oui_non(message):
    """Pose une question fermée jusqu'à obtenir « o » ou « n ».

    Args:
        message (str): La question affichée à l'utilisateur.

    Returns:
        bool: True si l'utilisateur répond « o », False s'il répond « n ».
    """
    reponses_valides = ("o", "n")
    reponse = input(message).strip().lower()
    while reponse not in reponses_valides:
        print(Fore.RED + "Erreur : répondez par o ou n.")
        reponse = input(message).strip().lower()
    return reponse == "o"

def est_bonne_reponse(reponse, bonne_reponse):
    """Vérifie sur la réponse est bonne ou mauvaise

    Args:
        reponse (str): réponse inscrite par le joueur
        bonne_reponse (str): La réponse à valider

    Returns:
        bool: Si la réponse est bonne ou mauvaise.
    """
    tableau_bonne_reponses = bonne_reponse.split("/")
    for i in range(len(tableau_bonne_reponses)):
        if(tableau_bonne_reponses[i] == reponse):
            return True
    return False

#####################################################################
#   csv
#####################################################################

def sauvegarder_liste_csv(liste_valeurs, liste_valeurs_entete,nom_de_ficher):
    with open(nom_de_ficher, "w", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.writer(fichier)
        ecrivain.writerow(liste_valeurs_entete)
        ecrivain.writerows(liste_valeurs)

def sauvegarder_liste_dictionnaires_csv(liste_valeurs,liste_valeurs_entete,nom_de_ficher):
    with open(nom_de_ficher, "w", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.DictWriter(fichier, fieldnames=["note","intensite","duree"])
        ecrivain.writerow(liste_valeurs_entete)
        ecrivain.writerows(liste_valeurs)
            


def charger_liste_csv(nom_de_fichier):
    liste_valeurs = []
    with open(nom_de_fichier, "r", encoding="utf-8", newline="") as fichier:
        lecteur = csv.reader(fichier)
        next(lecteur) # saute la première ligne

        #pour toute les autres lignes
        for ligne in lecteur:
            #je l'ajoute à la liste
            liste_valeurs.append(ligne)

        return liste_valeurs
    
#####################################################################
#   json
#####################################################################

def sauvegarder_liste_json(liste_valeurs, nom_de_fichier):
    
    liste = []
    for ligne in liste_valeurs:
        convertisseur_vers_liste = [ligne["note"],int(ligne["intensite"]),int(ligne["duree"])]
        liste.append(convertisseur_vers_liste)

    with open(nom_de_fichier, "w", encoding="utf-8") as fichier:
        json.dump(liste, fichier, indent=4, ensure_ascii=False)

def charger_liste_json(nom_de_fichier):
    with open(nom_de_fichier, "r", encoding="utf-8") as fichier:
        liste_valeurs = json.load(fichier)

    return liste_valeurs

#####################################################################
#   affichage
#####################################################################

def afficher_bienvenue(texte, largeur):
    """Affiche la bannière et les règles du jeu."""
    print("=" * largeur)
    print(f"{texte:^{largeur}}")
    print("=" * largeur)
    # print(f"Réponse exacte : {POINTS_EXACT} points. "
    #       f"À {ECART_TOLERE} ans près : {POINTS_PROCHE} point.")

def afficher_separateur(caractere, largeur):
    """Affiche une ligne de séparation.

    Args:
        caractere (str): Le caractère répété LARGEUR fois.
    """
    print(caractere * largeur)

def afficher_revision(evenements_rates, annees_rates, largeur):
    """Affiche la liste des événements à réviser.

    Args:
        evenements_rates (list): Les événements pour lesquels le joueur
            n'a obtenu aucun point.
        annees_rates (list): Les années de ces événements, associées par
            l'index à evenements_rates.
    """
    print()
    print("À RÉVISER")
    print("-" * largeur)
    if len(evenements_rates) == 0:
        print("Rien à réviser, bravo!")
    else:
        for i in range(len(evenements_rates)):
            print(f"{annees_rates[i]}  {evenements_rates[i]}")
    print("-" * largeur)

def afficher_tableau(joueurs, pointages, seuil):
    """Affiche le tableau des pointages de la soirée.

    Chaque ligne contient le nom du joueur, ses pointages (suivis d'une
    étoile s'ils atteignent le seuil) et son total.

    Args:
        joueurs (tuple): Le nom des joueurs.
        pointages (list): La liste 2D des pointages (une ligne par joueur).
        seuil (int): Le pointage minimal pour obtenir une étoile.
    """
    # Ligne des titres : une colonne par partie
    print(f"{'Joueur':<10}", end="")
    for no_partie in range(len(pointages[0])):
        print(f"{'P' + str(no_partie + 1):>8}", end="")
    print(f"{'Total':>8}")
    afficher_separateur("-")

    total_parties =[]
    nb_echecs =0
    liste_colonne = []
    points_colonne = []
    for i in range(len(joueurs)):
        print(f"{joueurs[i]:<10}", end="")
        total_parties.append(calculer_total(pointages[i]))
        liste_colonne.append(points_colonne)
        for no_col in range(len(pointages[0])):
            points_colonne.append(pointages[i][no_col])
            if pointages[i][no_col]<seuil:
                print(f"{pointages[i][no_col]:>7}", end="")    
            else:
                print(f"{str(pointages[i][no_col])+"*":>7}", end="")
                nb_echecs +=1
                
        print(f"{total_parties[i]:>8}")
    afficher_separateur("-")

def afficher_menu(titre, options):
    """Affiche le menu selon l'option. 

    Args:
        titre (str): Le message affiché à l'utilisateur.
        options (list): la liste de l'option désiré.

    Returns:
        int: Le nombre saisi.
    """
    print(titre)
    for i in range(len(options)):
            print(f"{options[i]}")
    valeur = lire_entier("Votre choix : ",0, len(options)-1)
    return valeur

def afficher_menu_export(titre, options):
    """Affiche le menu selon l'option. 

    Args:
        titre (str): Le message affiché à l'utilisateur.
        options (list): la liste de l'option désiré.

    Returns:
        int: Le nombre saisi.
    """
    print(titre)
    for i in range(len(options)):
            print(f"{options[i]}")
    valeur = lire_entier("Votre choix : ",1, len(options))
    return valeur
#####################################################################
#   Calculs
#####################################################################
def calculer_pourcentage(points, points_max):
    """Calcule un pourcentage de réussite, arrondi à l'entier.

    Args:
        points (int): Les points obtenus.
        points_max (int): Le nombre maximal de points.

    Returns:
        int: Le pourcentage de réussite.
    """
    return round(points / points_max * 100)

def calculer_total(ligne):
    """Calcule le total d'une liste de pointages.

    Args:
        ligne (list): Les pointages d'un joueur.

    Returns:
        int: La somme des pointages.
    """
    total = 0
    for pointage in ligne:
        total += pointage
    return total

# Tests rapides : exécutés seulement si on lance ce fichier directement,
# jamais lorsqu'il est importé par un autre fichier.
if __name__ == "__main__":
    lire_texte("go dude : ")
    print("Entier lu :", lire_entier("Nombre (1 à 10) : ", 1, 10))
    print("Réponse :", lire_oui_non("Continuer? (o/n) : "))
