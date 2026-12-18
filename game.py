import copy
import random

from constant import TEAM_SIZE, error_message_choice, TOP_SCORES_COUNT
from interface import afficher_evenements, get_valid_choice, afficher_scores
from models import Joueur, Character, Enemy
from utils import (
    enregistrer_score,
    est_nom_unique,
    recuperer_monstres_db,
    recuperer_persos_db,
    get_score_db,
    get_all_difficulties,
)

def lancer_jeu(db):
    joueur = creer_joueur(db)
    lancer_processus_jeu(db, joueur)
    
def lancer_processus_jeu(db, joueur):
    creer_equipe(db, joueur)
    waves = lancer_combat_a_mort(db, joueur)
    joueur.waves = waves
    joueur.afficher_score()
    afficher_leaderboard_joueur(db, joueur.to_db_score())
    enregistrer_score(db, joueur.to_db_score())

def est_nom_valide(nom, db):
    if len(nom) < 3 or len(nom) > 20:
        return False
    if not est_nom_unique(nom, db):
        return False
    return True

def recuperer_nom_valide(db):
    while True:
        nom = input("Entrez le nom du joueur: ")
        nom = nom.strip()
        if est_nom_valide(nom, db):
            return nom
        print("Nom invalide ou déjà utilisé, veuillez réessayer.")

def creer_joueur(db):
    nom_joueur = recuperer_nom_valide(db)
    return Joueur(nom_joueur,0,0,[],[],[])



def creer_liste_persos_dispo(persos_db, equipe):
    persos_dispo = persos_db.copy()
    noms_equipe = [perso.name for perso in equipe]
    for perso in persos_db:
        if perso["name"] in noms_equipe:
            persos_dispo.remove(perso)
    return persos_dispo


def create_perso_message(perso):
    return f"{perso['name']} - ATK : {perso['ATK']} - HP : {perso['HP']} - DEF : {perso['DEF']}"

def create_persos_message():
    message = "Choisissez un perso parmi les suivants:"
    return message

def afficher_equipe(equipe):
    for i in range(TEAM_SIZE):
        if i < len(equipe):
            print(f"{i + 1}. {create_perso_message(equipe[i])}")
        else:
            print(f"{i + 1}. [Vide]")

def get_perso_choice(persos):
    message = create_persos_message()
    persos_choice = [create_perso_message(perso) for perso in persos]
    choice = get_valid_choice(message, persos_choice, error_message_choice)
    return choice

def creer_equipe(db, joueur):
    persos_db = recuperer_persos_db(db)
    while not joueur.est_equipe_complete():
        persos_dispo = creer_liste_persos_dispo(persos_db, joueur.equipe)
        choix = get_perso_choice(persos_dispo)-1
        add_perso_to_equipe(joueur, persos_dispo, choix)
    return joueur.equipe

# Ajouter le personnage choisi à l'équipe avec épée, casque, plastron, jambière et bottes en emplacement vide
def add_perso_to_equipe(joueur, persos_dispo, choix):
    joueur.equipe.append(Character(
        name=persos_dispo[choix]["name"], 
        ATK=persos_dispo[choix]["ATK"], 
        DEF=persos_dispo[choix]["DEF"], 
        HP=persos_dispo[choix]["HP"],
        head=None,
        chest=None,
        legs=None,
        feet=None,
        weapon=None
        ))



def lancer_combat_a_mort(db, joueur):
    monstres = recuperer_monstres_db(db)
    joueur.actual_wave = joueur.waves + 1
    # Ajouter un inventaire pour les objets drop
    while est_equipe_en_vie(joueur.equipe):
        selectionner_monstre_aleatoire(db,joueur , monstres)
        victoire = lancer_vague(joueur)
        if victoire:
            joueur.actual_wave += 1
            # Afficher l'inventaire du joueur avec les objets drop du monstre et la sauvegarde de la partie
        joueur.enemies.clear()
    return joueur.actual_wave

# Afficher l'inventaire du joueur avec les objets drop du monstre et la sauvegarde de la partie
    # Recupérer les objets drop du monstre 
    # Ajouter à l'inventaire du joueur les objets drop du monstre
    # Choisir une action à faire avec les objets drop (équiper, quitter) 

# Choisir une action à faire avec les objets drop (équiper, desequipper, sauvegarder, continuer)
    # Tant que vrai
        # Faire le choix
        # Si choix est équiper
            # Choisir un un objet à équiper
        # Si choix est desequipper
            # Choisir un un objet à deséquiper
        # Si choix est sauvegarder
            # Sauvegarder la partie
            # Retourner au menu de base
        # Si choix est continuer
            # Passe à la suite du jeu
        # Sinon 
            # Relancer 
            
# Sauvegarder la partie
    # Enregistrer l'état actuel du jeu dans un fichier de sauvegarde dans la bdd
        
# Choisir un un objet à deséquiper
    # Choisir un personnage de l'équipe pour déséquiper l'objet
    # Si personnage a des équipement
        # Choisir l'objet
        # Faire les modifications statiques sur le personnage
        # Rajouter l'objet déséquipé à l'inventaire du joueur
    # Sinon 
        # Message d'erreur et retourner à la sélection d'action
    

# Choisir un un objet à équiper
    # Si l'inventaire du joueur est vide
        # Faire le choix de l'objet à équiper
        # Chosir un personnage de l'équipe pour équiper l'objet
    # Sinon
        # Afficher un message d'erreur et retourner à la sélection d'action   
        
# Faire le choix de l'objet à équiper
    # Afficher les objets avec les stats
    
# Afficher les objets avec les stats
    # Pour chaque objet
        # afficher ses stats
    
 # Chosir un personnage de l'équipe pour équiper l'objet
    #  Chercher l'objet dans la db
    # Choisir un personnage
    # si le personnage n'a pas déjà un objet équipé dans l'emplacement correspondant
            # Equiper l'objet sur le personnage
            # Retirer l'objet de l'inventaire du joueur
            # Faire les modifications statstiques sur le personnage
    # Sinon
        # Afficher un message d'erreur et retourner à la sélection d'action
        
# Choisir un personnage
    # Afficher le personnage avec ses stats et ses équipements

# Afficher le personnage avec ses stats et ses équipements
    # Pour chaque personnage
        # Afficher le personnage
    

# Faire les modifications statstiques sur le personnage
    # Ajouter les stats attaque et défense
    # Ajouter les stats HP
    
# Ajouter les stats HP
    # Si HP + PV actuels > HP max
        # HP = HP max
    # Sinon
        # HP = HP + PV actuels


# Recupérer les objets drop du monstre 
    # Liste des objets drop du monstre
    # Récupérer les objets tous les objets que le monstre peut drop
    # Prendre les objets droppable un par un
    # retourner la liste des objets droppés par le monstre

    
# Pour tous les objets que le monstre peut drop
    # Pour tous les objets que le monstre peut drop
        # Récupérer la rareté de l'objet actuel
        # Si letirage au sort est concluant
            # Ajouter l'objet à la liste des objets droppés par le monstre
        


# Récupérer la rareté de l'objet actuel
    # Récupérer la rareté de l'objet actuel
    # Récupérer la probabilité de drop de rareté


# Pour toutes les chances de drop
    # Chosiir un nombre aléatoire entre 0 et 1
    # Si le tirage est inférieur à la probabilité de drop, ajouter l'objet à la liste des objets droppés. 
        # retourne True
    # retourne False

        
def copy_entity(entite):
    return copy.deepcopy(entite)

def copy_team(equipe):
    return [copy_entity(membre) for membre in equipe]

def est_entite_en_vie(entite):
    return entite.hp > 0

def est_equipe_en_vie(equipe):
    for membre in equipe:
        if est_entite_en_vie(membre):
            return True
    return False

def selectionner_monstre_aleatoire(db, joueur, monstres):
    difficulte = get_difficulte_by_wave(db, joueur.actual_wave)
    list_monstres_difficulty = [monstre for monstre in monstres if monstre["niveau"] == difficulte["niveau"]]
    enemie = random.choice(list_monstres_difficulty)
    joueur.enemies.append(Enemy(name=enemie["name"], ATK=enemie["ATK"], DEF=enemie["DEF"], HP=enemie["HP"], drop=enemie["drop"]))

    
    # Sélectionner la difficulté en fonction de la vague
    # Sélectionner les personnages avec la difficulté 
    # Ajouter les monstres jusqu'à ce que la liste enemis soit pleine
        # Selectionner un perso aléatoire
        
        # Ajouter un monstre aléatoire parmi les monstres de la difficulté sélectionnée
        


def get_difficulte_by_wave(db, wave):
    all_difficulties = get_all_difficulties(db)
    for difficulte in all_difficulties:
        if difficulte["min_wave"] <= wave <= difficulte["max_wave"]:
            return difficulte
# Sélectionner la difficulté en fonction de la vague
    # Aller chercher toutes les difficultés dans la DB
    # Pour chaque difficulté
        # Si la vague actuelle du joueur est comprise entre min_level et max_level
            # Retourner la difficulté correspondante

def recuperer_membres_en_vie(equipe):
    membres_en_vie = []
    for membre in equipe:
        if est_entite_en_vie(membre):
            membres_en_vie.append(membre)
    return membres_en_vie

def choose_target_in_team(equipe):
    return random.choice(equipe)


def infliger_degats_au_peros(atk, defn):
    degats = max(atk.atk - defn.defe, 1)
    defn.infliger_degats(degats)
    return f"{atk.name} inflige {degats} degats a {defn.name}"


def equipe_attaque_monstre(membres_en_vie, monstre):
    evenements = []
    for membre in membres_en_vie:
        # recupérer les enemis en vie
        # Si les enemis sont pas en vie
            # break 
        # Choisir un enemis à attaquer
        if est_entite_en_vie(monstre):
            evenements.append({"message": infliger_degats_au_peros(membre, monstre),
                               "team": copy_team(membres_en_vie), "monster": copy_entity(monstre)})
    return evenements


def monstre_attaque_equipe(monstre, equipe):
    evenements = []
    # Récupérer les  membre en vie
    # Si aucun membre en vie
        # Retourne les événement
    # Pour chaque montre
        # Si le monstre est mort
            # Passer au suivant
        # Récupéere les membres en vie
        # Si l'équipe est vivante
            # quitter la boucle
    membres_en_vie = recuperer_membres_en_vie(equipe)
    if not est_entite_en_vie(monstre):
        return []
    target = choose_target_in_team(membres_en_vie)
    evenements.append({"message": infliger_degats_au_peros(monstre, target),
                       "monster": copy_entity(monstre), "team": copy_team(equipe)})
    return evenements

def lancer_vague(joueur):
    while est_entite_en_vie(joueur.enemies[0]) and est_equipe_en_vie(joueur.equipe):
        evenements = []
        membres_en_vie = recuperer_membres_en_vie(joueur.equipe)
        evenements += equipe_attaque_monstre(membres_en_vie, joueur.enemies[0])
        evenements += monstre_attaque_equipe(joueur.enemies[0], joueur.equipe)
        afficher_evenements(joueur, evenements)
    return est_equipe_en_vie(joueur.equipe)

def get_sorted_scores(list_scores):
    scores = sorted(list_scores, key=lambda x: x["waves"], reverse=True)
    return scores

def get_top_scores(list_scores):
    scores = get_sorted_scores(list_scores)
    return scores[:TOP_SCORES_COUNT]

def afficher_leaderboard_joueur(db, player):
    scores_db = get_score_db(db)
    scores_db.append(player)
    scores = get_top_scores(scores_db)
    afficher_scores(scores)