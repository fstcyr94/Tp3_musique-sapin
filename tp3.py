"""
Auteurs : Francis St-Cyr et Emile Bousquet
Sujet : Tp3 musique nowel
Date : 30/11/2026
"""


######### FREQUENCES_REFERENCE_PROF + DEMI-TONS (~temporaire) ##########
FREQUENCES_EXTENDED = {
    "-": 0,
    "DO4": 262,
    "DOD4": 277,
    "RE4": 294,
    "RED4": 311,
    "MI4": 330,
    "FA4": 349,
    "FAD4": 370,
    "SOL4": 392,
    "SOLD4": 415,
    "LA4": 440,
    "LAD4": 466,
    "SI4": 494,
    "DO5": 523,
    "DOD5": 554,
    "RE5": 587,
    "RED5":622,
    "MI5": 659,
    "FA5": 698,
    "FAD5":740,
    "SOL5": 784,
    "SOLD5": 831,
    "LA5": 880,
    "LAD5": 932,
    "SI5": 988,
    "DO6": 1047,
}


##########################################################
#imports
from colorama import Fore, Style, init
from donnees_tp3 import SILENCE,INTENSITE_MIN,INTENSITE_MAX,DUREE_MIN,DUREE_MAX,DUREE_PAS,SILENCE_MAX,DUREE_CHANSON_MAX,NOTES_MIN_SAPIN,CHANSON_DEPART, FREQUENCES
from utilitaires import lire_texte,lire_entier,sauvegarder_liste_csv,charger_liste_csv,sauvegarder_liste_json,charger_liste_json,afficher_menu,afficher_menu_export,afficher_bienvenue,afficher_separateur,sauvegarder_liste_dictionnaires_csv

init(autoreset=True)


##########################################################
#CONSTANTES
LISTE_OPTIONS = ["1. Afficher la chanson", "2. Ajouter une note à la fin", "3. Insérer une note", "4. Modifier une note", "5. Supprimer une note", "6. exporter pour le sapin","7. Recommencer la chanson", "0. Quitter"]
ENTETE = {"note":"note", "intensite":"intensite","duree": "duree"}
##########################################################
#fonctions


def conversion_vers_list_de_dictionnaires(liste):
    """Convertit la liste de liste en liste de dictionnaires avec le formatage pour l'affichage des notes

    Args:
        liste (list): La liste a à convertir

    Returns:
        list: Liste de dictionnaires formaté pour l'affichage des notes
    """
    list_dictionnaire = []
    for ligne in liste:
        if ligne["note"] in FREQUENCES_EXTENDED.keys():
            frequence = FREQUENCES_EXTENDED[ligne["note"]]
        dictionnaire = {"note":ligne["note"],"frequence":frequence,"intensite":ligne["intensite"],"duree":ligne["duree"]}
        list_dictionnaire.append(dictionnaire)
    return list_dictionnaire

def conversion_vers_list_de_dictionnaires_depart(liste):
    """Convertit la liste de liste en liste de dictionnaires avec le formatage pour la sauvegarde dans les .csv et les .json
    pour la lecture avec le site et le sapin de noël

    Args:
        liste (list): La liste a à convertir

    Returns:
        list: Liste de dictionnaires formaté pour la sauvegarde
    """
    list_dictionnaire = []
    for ligne in liste:
        dictionnaire = {"note":ligne[0],"intensite":ligne[1],"duree":ligne[2]}
        list_dictionnaire.append(dictionnaire)
    return list_dictionnaire

def conversion_vers_list_de_dictionnaires_exportation(liste):
    """Convertit la liste de liste en liste de dictionnaires avec le formatage pour la sauvegarde dans les .csv et les .json
    pour la lecture avec le site et le sapin de noël

    Args:
        liste (list): La liste a à convertir

    Returns:
        list: Liste de dictionnaires formaté pour la sauvegarde
    """
    list_dictionnaire = []
    for ligne in liste:
        dictionnaire = {"note":ligne["note"],"intensite":ligne["intensite"],"duree":ligne["duree"]}
        list_dictionnaire.append(dictionnaire)
    return list_dictionnaire


def calculer_duree_chanson(dictionnaire_musique):
    """Calcule la durée totale de la chanson en ms

    Args:
        dictionnaire_musique (list): liste de dictionnaires des notes de la chanson

    Returns:
        int: la durée totale de la chanson en ms
    """
    duree_chanson = 0
    for ligne in dictionnaire_musique:
        duree_chanson += int(ligne["duree"])
    return duree_chanson

def afficher_musique(dictionnaire_musique):
    """Affiche le solde du compte bancaire associé au nom d'utilisateur.

    Args:
        liste_musique (list): liste de notes
    """
    afficher_separateur("-",50)
    print(f"{"#":>3} |{"Note":^6}|{"Fréquence":^11}|{"Intensité":^11}|{"Durée":>8}")
    afficher_separateur("-",50)
    afficheligne = 1
    for ligne in dictionnaire_musique:
            print(f"{afficheligne:>3} | {ligne["note"]:<5}|{ligne["frequence"]:>10} |{ligne["intensite"]:>8} % |{ligne["duree"]:>5} ms")
            afficheligne += 1
    afficher_separateur("-",50)
    temps_ms = 0
    for ligne in dictionnaire_musique:
        temps_ms += int(ligne["duree"])
    print(f"{len(dictionnaire_musique)} notes, {temps_ms/1000:.1f} s")

    print("")

    print("Répartition des notes")
    afficher_separateur("-",20)
    print(f"{"Note":<5}|{"Nombre":>7}")
    afficher_separateur("-",20)
    compteur = {}
    for ligne in dictionnaire_musique:
         if ligne["note"] in compteur:
              compteur[ligne["note"]] +=1
         else:
              compteur[ligne["note"]] = 1
    for note,nombre in sorted(compteur.items(), key=lambda note: note[1], reverse=True):
        print(f"{note:<5}|{nombre:>7}")
    afficher_separateur("-",20)

    
def demander_note(message, FREQUENCES):
    """demande une note de musique et valide si elle existe dans la liste FREQUENCES

    Args:
        message (str): str affichant la demande d'input
        FREQUENCES (list): liste des fréquences disponibles

    Returns:
        str: la note choisie et validé
    """
    valide = False
    while not valide:
        try:
          choix = input(message).upper()
          if choix in FREQUENCES:
               print(f"Ton choix est: {choix} ")
               valide = True
          else:
              print(Fore.RED+"cette note est invalide")
        except KeyError:
               print("Erreur : clé invalide")
    return choix
    

def demander_valeur(message, minimum=0, maximum=5000):
    """Principalement utiliser pour demander la valeur de l'intensitée de la note

    Args:
        message (str): str affichant la demande d'input
        minimum (int, optional): minimum de la valeur. Defaults to 0.
        maximum (int, optional): maximum de la valeur. Defaults to 5000.

    Returns:
        int: retourne la valeur
    """

    valide = False
    while not valide:
        try:
            valeur = int(input(message))
            if minimum <= valeur <= maximum:
                valide = True
            else:
                print(f"Erreur : entrez un nombre entre {minimum} et {maximum}.")
        except ValueError:
            print("Erreur : ce n'est pas un nombre valide.")
    return valeur

def demander_duree(message, minimum=0, maximum=5000):
    """Demande la durée d'une note (ms) 

    Args:
        message (str): str affichant la demande d'input
        minimum (int, optional): minimum de la valeur. Defaults to 0.
        maximum (int, optional): maximum de la valeur. Defaults to 5000.

    Returns:
        int: retourne la valeur
    """

    valide = False
    while not valide:
        try:
            valeur = int(input(message))
            if minimum <= valeur <= maximum and valeur %DUREE_PAS == 0:
                valide = True
            else:
                print(f"Erreur : entrez un nombre entre {minimum} et {maximum} (interval de {DUREE_PAS} seulement).")
        except ValueError:
            print("Erreur : ce n'est pas un nombre valide.")
    return valeur      
     

def ajouter_note(dictionnaire_musique, nom_fichier):
    """ajouter une note à travers le fichier csv

    Args:
        dictionnaire_musique (list): liste de dictionnaires contenant les notes de la chanson 

    Returns:
        int: retourne la durée totale de la chanson (ms) après modification
    """

    note = demander_note("Note : ", FREQUENCES_EXTENDED)
    intensite = demander_valeur(f"  Intensité (entre {INTENSITE_MIN} et {INTENSITE_MAX} %) : ", INTENSITE_MIN, INTENSITE_MAX)
    duree_chanson = calculer_duree_chanson(dictionnaire_musique)
    valide = False   
    while not valide:
        duree = demander_duree(f"  Durée ({DUREE_MIN} à {DUREE_MAX} ms, par pas de {DUREE_MIN}) : ", DUREE_MIN, DUREE_MAX)
        if duree_chanson + duree >= DUREE_CHANSON_MAX:
            print(f"La durée actuelle de la chanson est de {duree_chanson} alors la durée de la note à ajouter peut être au max {DUREE_CHANSON_MAX-duree_chanson}ms")
        else:
            dictionnaire_musique.append({"note":note,"intensite":intensite,"duree":duree})
            valide = True
    sauvegarder_liste_dictionnaires_csv(dictionnaire_musique,ENTETE,nom_fichier)
    duree_chanson = calculer_duree_chanson(dictionnaire_musique)
    return duree_chanson


def inserer_note(dictionnaire_musique, nom_fichier):
    """insérer une note à travers le fichier csv

    Args:
        dictionnaire_musique (list): liste contenant la chanson

    Returns:
        int: retourne la durée totale de la chanson (ms) après modification
    """

    if len(dictionnaire_musique) == 0:
        print("Commencez cette chanson vierge!")
        position_note = 1
    else:
        position_note = lire_entier(f"Numéro de la note (1 à {len(dictionnaire_musique)+1}) : ",1,len(dictionnaire_musique)+1)
    note = demander_note("Note : ", FREQUENCES_EXTENDED)
    intensite = demander_valeur(f"  Intensité (entre {INTENSITE_MIN} et {INTENSITE_MAX} %) : ", INTENSITE_MIN, INTENSITE_MAX)
    duree_chanson = calculer_duree_chanson(dictionnaire_musique)
    valide = False   
    while not valide:
        duree = demander_duree(f"  Durée ({DUREE_MIN} à {DUREE_MAX} ms, par pas de {DUREE_MIN}) : ", DUREE_MIN, DUREE_MAX)
        if duree_chanson + duree >= DUREE_CHANSON_MAX:
            print(f"La durée actuelle de la chanson est de {duree_chanson} alors la durée de la note à insérer peut être au max {DUREE_CHANSON_MAX-duree_chanson}ms")
        else:
            dictionnaire_musique.append({"note":note,"intensite":intensite,"duree":duree})
            valide = True

    for ligne in range(len(dictionnaire_musique)):
        if ligne == position_note -1:
            print(dictionnaire_musique[ligne])
            dictionnaire_musique.insert(ligne,{"note":note,"intensite":intensite,"duree":duree})
            sauvegarder_liste_dictionnaires_csv(dictionnaire_musique,ENTETE,nom_fichier)
            print(f"La note à la position {position_note} à été changé pour {note}.")
    duree_chanson = calculer_duree_chanson(dictionnaire_musique)
    return duree_chanson
    

def modifier_note(dictionnaire_musique, nom_fichier):
    """Modifie la note, l'intensité et la durée selon ce que l'utilisateur décide à la position choisie par l'utilisateur dans la chanson.

    Args:
        dictionnaire_musique (list): Liste de dictionnaire représentant les notes de la chanson
    """
    if dictionnaire_musique == []:
        print(Fore.RED + f"Erreur : la chanson est vide.")
    else:
        position_note = lire_entier(f"Numéro de la note (1 à {len(dictionnaire_musique)}) : ",1,len(dictionnaire_musique))
        note = demander_note("Note : ", FREQUENCES_EXTENDED)
        intensite = demander_valeur(f"  Intensité (entre {INTENSITE_MIN} et {INTENSITE_MAX} %) : ", INTENSITE_MIN, INTENSITE_MAX)
        duree_chanson = calculer_duree_chanson(dictionnaire_musique)
        valide = False   
        while not valide:
            duree = demander_duree(f"  Durée ({DUREE_MIN} à {DUREE_MAX} ms, par pas de {DUREE_MIN}) : ", DUREE_MIN, DUREE_MAX)
            if duree_chanson + duree >= DUREE_CHANSON_MAX:
                print(f"La durée actuelle de la chanson est de {duree_chanson} alors la durée de la note à insérer peut être au max {DUREE_CHANSON_MAX-duree_chanson}ms")
            else:
                dictionnaire_musique.append({"note":note,"intensite":intensite,"duree":duree})
                valide = True

        for ligne in range(len(dictionnaire_musique)):
            if ligne == position_note -1:
                print(dictionnaire_musique[ligne])
                dictionnaire_musique[ligne]["note"]=note
                dictionnaire_musique[ligne]["intensite"]=intensite
                dictionnaire_musique[ligne]["duree"]=duree
                sauvegarder_liste_dictionnaires_csv(dictionnaire_musique,ENTETE,nom_fichier)
                print(f"La note à la position {position_note} à été changé pour {note}.")
        duree_chanson = calculer_duree_chanson(dictionnaire_musique)
        return duree_chanson

def supprimer_note_csv(dictionnaire_musique, nom_fichier):
    """Supprime la note à la position choisie par l'utilisateur
    Enregistre dans un fichier .csv

    Args:
        dictionnaire_musique (list): liste des notes de la chanson
    """
    if dictionnaire_musique == []:
        print(Fore.RED + f"Erreur : la chanson est vide.")
    else:
        note_enlevee = lire_entier(f"Numéro de la note (1 à {len(dictionnaire_musique)}) : ",1,len(dictionnaire_musique))
        
        for ligne in range(len(dictionnaire_musique)):
            if ligne == note_enlevee-1:
                dictionnaire_musique.pop(ligne)
                sauvegarder_liste_dictionnaires_csv(dictionnaire_musique,ENTETE,nom_fichier)
                print(Fore.GREEN + f"{nom_fichier} sauvegardé ({len(dictionnaire_musique)} notes).")
        duree_chanson = calculer_duree_chanson(dictionnaire_musique)
        return duree_chanson
            
def recommencer_chanson(dictionnaire_musique, nom_fichier):
    """Vide la chanson (la liste de dictionnaire)

    Args:
        dictionnaire_musique (list): liste de dictionnaires des dnotes de la chanson

    Returns:
        list: liste de dictionnaire vide 
        int: duréee de la chanson
    """
    dictionnaire_musique = []
    sauvegarder_liste_dictionnaires_csv(dictionnaire_musique,ENTETE,nom_fichier)
    print(Fore.GREEN + f"{nom_fichier} vidé.")
    duree_chanson = calculer_duree_chanson(dictionnaire_musique)
    return dictionnaire_musique, duree_chanson

def exporter_pour_sapin(dictionnaire_musique, nom_fichier):
    """exporte la liste de la chanson en format csv ou json selon le choix de l'utilisateur

    Args:
        dictionnaire_musique (list): liste de dictionnaires des notes de la chanson
    """

    if len(dictionnaire_musique) < 20 :
            print(Fore.RED + f"Erreur : exportation refusée, au moins 20 notes sont requises ({len(dictionnaire_musique)} notes).")
    else:
        liste_options_export = ["1. Vintage (csv)","2. Moderne (json)"]
        choix = afficher_menu_export("",liste_options_export)
        valide = False
        while not valide:
            if choix == 1:
                sauvegarder_liste_dictionnaires_csv(dictionnaire_musique,ENTETE,nom_fichier)
                print(Fore.GREEN + f"Votre chanson à été exportée au format csv")
                valide = True
            elif choix == 2:
                sauvegarder_liste_json(dictionnaire_musique,"chanson.json")
                print(Fore.GREEN +f"Votre chanson à été exportée au format json")
                valide = True

##########################################################
#definition du main
def main():
    afficher_bienvenue("Le sapin musical",50)
    nom_fichier = lire_texte("Quelle chanson veux-tu charger? (csv seulement) : ")
    dictionnaire_musique = charger_liste_csv(nom_fichier)
    sauvegarder_liste_csv(dictionnaire_musique,ENTETE,nom_fichier)
    print(Fore.GREEN + f"{nom_fichier} créé à partir de la chanson de départ.")
    dictionnaire_musique = conversion_vers_list_de_dictionnaires_depart(dictionnaire_musique)
    duree_chanson = calculer_duree_chanson(dictionnaire_musique)
    choix = afficher_menu("",LISTE_OPTIONS)
    valide = False
    while not valide:
        match choix:
            case 1 :
                dictionnaire_musique = conversion_vers_list_de_dictionnaires(dictionnaire_musique)
                afficher_musique(dictionnaire_musique)
                dictionnaire_musique = conversion_vers_list_de_dictionnaires_exportation(dictionnaire_musique)
                choix = afficher_menu("",LISTE_OPTIONS)

            case 2 :
                duree_chanson = ajouter_note(dictionnaire_musique, nom_fichier)
                choix = afficher_menu("",LISTE_OPTIONS)
                
            case 3 :
                duree_chanson = inserer_note(dictionnaire_musique, nom_fichier)
                choix = afficher_menu("",LISTE_OPTIONS)

            case 4 :
                duree_chanson = modifier_note(dictionnaire_musique, nom_fichier)
                choix = afficher_menu("",LISTE_OPTIONS)

            case 5 :
                duree_chanson = supprimer_note_csv(dictionnaire_musique, nom_fichier)
                choix = afficher_menu("",LISTE_OPTIONS)

            case 6 :
                exporter_pour_sapin(dictionnaire_musique, nom_fichier)
                choix = afficher_menu("",LISTE_OPTIONS)

            case 7 :
                dictionnaire_musique,duree_chanson = recommencer_chanson(dictionnaire_musique, nom_fichier)
                choix = afficher_menu("",LISTE_OPTIONS)

            case 0 :
                print("Joyeux Noël! \U0001f332")
                valide = True
            

##########################################################
#appel du main
main()
