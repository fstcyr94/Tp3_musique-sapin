"""Fonctions utilitaires : saisies validées.

Module fourni pour le TP3 : lire_entier() et lire_texte().
Vous pouvez y ajouter vos propres fonctions utilitaires, si vous le voulez.

Auteur(s) : Maxime Faucher
Date      : 26 novembre 2026
"""

from colorama import Fore, init

init(autoreset=True)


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
                print(Fore.RED + f"Erreur : entrez un nombre entre {minimum} et {maximum}.")
        except ValueError:
            print(Fore.RED + "Erreur : ce n'est pas un nombre entier.")
    return valeur


def lire_texte(message):
    """Demande un texte jusqu'à ce que la saisie ne soit pas vide.

    Args:
        message (str): Le message affiché à l'utilisateur.

    Returns:
        str: Le texte saisi, sans espaces au début ni à la fin.
    """
    texte = input(message).strip()
    while texte == "":
        print(Fore.RED + "Erreur : la saisie ne peut pas être vide.")
        texte = input(message).strip()
    return texte
