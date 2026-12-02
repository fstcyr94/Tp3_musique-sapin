"""
Auteurs : Francis St-Cyr et Emile Bousquet
Sujet : Tp3 musique nowel
Date : 30/11/2026
"""

##########################################################
#imports
from colorama import Fore, Style, init
from donnees_tp3 import SILENCE,INTENSITE_MIN,INTENSITE_MAX,DUREE_MIN,DUREE_MAX,DUREE_PAS,SILENCE_MAX,DUREE_CHANSON_MAX,NOTES_MIN_SAPIN,CHANSON_DEPART
from utilitaires_main import lire_texte,lire_entier,sauvegarder_liste_csv,charger_liste_csv,sauvegarder_liste_json,charger_liste_json,afficher_menu,afficher_bienvenue,afficher_separateur

init(autoreset=True)


##########################################################
#CONSTANTES
LISTE_OPTIONS = ["1. Afficher la chanson", "2. Ajouter une note à la fin", "3. Insérer une note", "4. Modifier une note", "5. Supprimer une note", "7. Recommencer la chanson", "0. Quitter"]
ENTETE = ["note", "intensite", "duree"]
##########################################################
#fonctions

def conversion_vers_list_de_dictionnaires(liste):
    list_dictionnaire = []
    for ligne in liste:
         dictionnaire = {"note":ligne[0],"intensite":ligne[1],"duree":ligne[2]}
         list_dictionnaire.append(dictionnaire)
    return list_dictionnaire


def afficher_musique(dictionnaire_musique):  #à continuer après le dictionnaire
    """Affiche le solde du compte bancaire associé au nom d'utilisateur.

    Args:
        liste_musique (list): liste de comptes bancaires
    """

    valide_choix = False
    afficher_separateur("-",50)
    print(f"{"#":>3} |{"Note":^6}|{"Fréquence":^11}|{"Intensité":^11}|{"Durée":>8}")
    afficher_separateur("-",50)
    afficheligne = 1
    for ligne in dictionnaire_musique:
            print(f"{afficheligne:>3} | {ligne["note"]:<5}|{ligne["intensite"]:>8} % |{ligne["duree"]:>5} ms")
            afficheligne += 1
    afficher_separateur("-",50)
    temps_ms = 0
    for ligne in dictionnaire_musique:
         temps_ms += ligne["duree"]
    print(f"{len(dictionnaire_musique)} notes, {temps_ms/1000:.1f} s")

    print("")

    print("Répartition des notes")
    afficher_separateur("-",25)
    print(f"{"Note":<5}|{"Nombre":>7}")
    afficher_separateur("-",25)
    compteur = {}
    for ligne in dictionnaire_musique:
         if ligne["note"] in compteur:
              compteur[ligne["note"]] +=1
         else:
              compteur[ligne["note"]] = 1
    print(compteur) # à travailler pour les mettres en ordre croissant
    for note,nombre in compteur:
        compteur.items()
        print(f"{note} {note[1]}")
    

def ajouter_note():
    #afficher_titre("Ajouter une note")# ptetre jsp
    nom = demander_nom("Votre nom: ")
    solde = demander_montant("Votre solde actuel: ")
    fichier_comptes.append([nom,solde])
    sauvegarder_liste_csv(fichier_comptes, ENTETE_FICHIER, "comptes.csv")

    print(f"Votre compte à été enregistré! Merci de votre confiance {nom}.")


#def modifier_note(notes):


# def supprimer_notes(notes):

##########################################################
#definition du main
def main():
    afficher_bienvenue("Le sapin musical",50)
    sauvegarder_liste_csv(CHANSON_DEPART,ENTETE,"chanson.csv")
    print(Fore.GREEN + f"Chanson.csv créé à partir de la chanson de départ.")
    dictionnaire_chanson = conversion_vers_list_de_dictionnaires(CHANSON_DEPART)
    choix = afficher_menu("",LISTE_OPTIONS)
    valide = False
    while not valide:
        match choix:
            case 1 :
                afficher_musique(dictionnaire_chanson)

            # case 2 :
            # case 3 :
            # case 4 :
            # case 5 :
            # case 6 :
            # case 7 :
            # case 0 :

##########################################################
#appel du main
main()
