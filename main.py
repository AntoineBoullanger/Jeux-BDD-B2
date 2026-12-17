from utils import (close_db, connect_db, get_score_db)
from game import lancer_jeu, get_top_scores
from constant import MENU, error_message_choice
from interface import get_valid_choice, afficher_scores


def lancer_processus(choice, db):
    if choice == 1:
        lancer_jeu(db)
    elif choice == 2:
        afficher_leaderboard(db)
    elif choice == 3:
        close_db()
        print("Fermeture du programme")
        exit()
    else:
        print("Choix invalide")


# BOUCLE INFINI
# 	Faire choisir utilisateur
# 		recuperer un choix valide (message, options, erreur)
# 			tant que INFINI
# 				Afficher les options
# 				demander un choix
# 				si choix est valid
# 					renvoyer le choix
# 				erreur()
# 			Validite:
# 				verifier que le choix est un entier
# 				verifier que le choix est dans un interval





def create_menu_message():
    message = "Entrez votre choix: "
    return message


def is_valid(choice, options):

    if not choice.isdigit():
        return False

    choice = int(choice)

    if choice < 1 or choice > len(options):
        return False

    return True


def get_menu_choice():
    message = create_menu_message()
    choice = get_valid_choice(message, MENU, error_message_choice)
    return choice


def replay():
    choice = get_valid_choice(
        "Voulez-vous rejouer ?\n1. Oui\n2. Non\nEntrez votre choix: ",
        ["1. Oui", "2. Non"], error_message_choice)
    return choice == 1





# 		2 : Afficher LeaderBoard (DB)
# 			Recuperer les scores
# 			Trier les scores
# 			Recuperer les 3 plus grands scores [-3:-1]
# 			Afficher les scores
# 				pour score dans scores
# 					Afficher score


def afficher_leaderboard(db):
    scores_db = get_score_db(db)
    scores = get_top_scores(scores_db)
    afficher_scores(scores)



def main():
    db = connect_db()
    while True:
        choice = get_menu_choice()
        lancer_processus(choice, db)


if __name__ == "__main__":
    main()
