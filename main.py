from utils import (close_db, connect_db, get_score_db)
from game import lancer_jeu, get_top_scores
from constant import MENU, error_message_choice
from interface import get_valid_choice, afficher_scores


def lancer_processus(choice, db):
    if choice == 1:
        lancer_jeu(db)
    elif choice == 2:
        afficher_leaderboard(db)
    # Si choix est 3, Restaurer la partie depuis la base de données
        # Restaurer l'état du jeu depuis la base de données
    elif choice == 4:
        close_db()
        print("Fermeture du programme")
        exit()
    else:
        print("Choix invalide")
        
# Restaurer l'état du jeu depuis la base de données
    # Prendre les sauvegardes dans la bdd
    # Liste des personnages de l'équipe du joueur
    # Si sauvegardes vide
        # Message d'erreur pas de sauvegarde trouvée
    # else
        # Créer le joueur avec les informations de la base de données
        # Lancer processus de jeu
        # Supprimmer la sauvegarde de la base de données
    
    
# Liste des personnages de l'équipe du joueur
    # Prendre les personnages de la bdd
    # Faire le choix de la sauvegarde à restaurer
    # Créer l'équipe
    # retourner l'équipe du joueur
        
# Créer l'équipe
    # liste equipe
    # Pour chaque personnage de l'équipe du joueur
        # Ajouter le personnage à l'équipe du joueur
    # retourner l'équipe du joueur
    
# Faire le choix de la sauvegarde à restaurer
    # Afficher chaque sauvegarde
    # retourne le nombre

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
