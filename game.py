import copy
import random

from constant import TEAM_SIZE, error_message_choice, TOP_SCORES_COUNT, ENEMY_TEAM_SIZE
from interface import afficher_evenements, get_valid_choice, afficher_scores
from models import Joueur, Character, Enemy
from utils import (
    enregistrer_score,
    est_nom_unique,
    recuperer_monstres_db,
    recuperer_persos_db,
    get_score_db,
    get_all_difficulties,
    get_rarity_of_object_type,
    get_probability_of_rarity,
    get_object_stat,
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



def choisir_element(message, liste_choix):
    return get_valid_choice(message, liste_choix, error_message_choice)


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
    choice = choisir_element(message, persos_choice)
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
            show_possible_actions(db, joueur)
        joueur.enemies.clear()
    return joueur.actual_wave
# Afficher l'inventaire du joueur avec les objets drop du monstre et la sauvegarde de la partie

def show_possible_actions(db, joueur):
    monster_drop_objects(db, joueur)
    choose_action_mid_round(db, joueur)
# Afficher l'inventaire du joueur avec les objets drop du monstre et la sauvegarde de la partie
    # Ajouter à l'inventaire du joueur les objets droppés par le monstre
    # Choisir une action à faire avec les objets droppés (équiper, quitter) 

def choose_action_mid_round(db, joueur):
    while True:
        choice = choisir_element(
            "Choisissez une action:",
            ["  1. Equiper un objet", "  2. Déséquiper un objet", "  3. Sauvegarder la partie", "  4. Continuer"]
        )
        if redirect_action_choice(db, joueur, choice) == "continuer":
            break


def redirect_action_choice(db, joueur, choice):
    if choice == 1:
        equiper_objet(db, joueur)
        pass
    elif choice == 2:
        desequiper_objet(db, joueur)
        # Déséquiper un objet
        pass
    elif choice == 3:
        # Sauvegarder la partie
        pass
    elif choice == 4:
        # Continuer
        return "continuer"
# Choisir une action à faire avec les objets droppés (équiper, desequipper, sauvegarder, continuer)
        # Si choix est équiper
            # Choisir un objet à équiper
        # Si choix est desequipper
            # Choisir un objet à déséquiper
        # Si choix est sauvegarder
            # Sauvegarder la partie
            # Retourner au menu de base
        # Si choix est continuer
            # Passe à la suite du jeu

# Sauvegarder la partie
    # Enregistrer l'état actuel du jeu dans un fichier de sauvegarde dans la bdd

def desequiper_objet(db, joueur):
    character = choose_character(joueur)
    object_character = get_object_character(character)
    if object_character:
        object = choose_object_to_desequip(object_character)
        setattr(character, get_object_stat(db, object)["type"], None)
        joueur.inventory.append(object)
        modify_character_stats_moins(character, object, db)
    else:
        print("Erreur: Le personnage n'a pas d'objet équipé.")
# Choisir un objet à déséquiper
    # Choisir un personnage de l'équipe pour déséquiper l'objet
    # Récupérer les équipements du personnage
    # Si personnage a des équipements
        # Choisir l'objet
        # Retirer l'objet de l'équipement du personnage
        # Rajouter l'objet déséquipé à l'inventaire du joueur
        # Enlever les modifications statiques sur le personnage
    # Sinon 
        # Message d'erreur et retourner à la sélection d'action

def modify_character_stats_moins(character, object, db):
    object_stat = get_object_stat(db, object)
    character.add_atk(-object_stat["ATK"])
    character.add_def(-object_stat["DEF"])
    character.add_hp(-object_stat["HP"])
# Enlever les modifications statiques sur le personnage
    # Chercher l'objet dans la db
    # Enlever les stats attaque
    # Enlever les stats défense
    # Enlever les stats HP

def get_object_character(character):
    object_character = [character.head, character.chest, character.legs, character.feet, character.weapon]
    obcject_character_filter = [obj for obj in object_character if obj is not None]
    return obcject_character_filter
# Récupérer les équipements du personnage
    # Récupérer les équipements du personnage
    # Enlever les None de la liste des équipements du personnage

def choose_object_to_desequip(object_character):
    choice = choisir_element(
        "Choisissez un objet à déséquiper:",
        [f"{obj}" for obj in object_character]
    )
    return object_character[choice-1]
# Choisir l'objet
    # Choisir un équipement à déséquiper


def equiper_objet(db, joueur):
    if joueur.inventory:
        object = choose_object_to_equip(joueur)
        choose_character_to_equip(db, joueur, object)
# Choisir un objet à équiper
    # Si l'inventaire du joueur n'est pas vide
        # Faire le choix de l'objet à équiper
        # Choisir un personnage de l'équipe pour équiper l'objet
    # Sinon
        # Afficher un message d'erreur et retourner à la sélection d'action   

def choose_object_to_equip(joueur):
    choice = choisir_element(
        "Choisissez un objet à équiper:",
        [object for object in joueur.inventory]
    )
    return joueur.inventory[choice-1]
# Faire le choix de l'objet à équiper
    # Afficher les objets avec les stats

def choose_character_to_equip(db, joueur, object):
    object_stat = get_object_stat(db, object)
    characters = choose_character(joueur)
    if getattr(characters, object_stat["type"]) is None:
        setattr(characters, object_stat["type"], object)
        joueur.inventory.remove(object)
        modify_character_stats_plus(characters, object_stat)
    else:
        print("Erreur: Le personnage a déjà un objet équipé dans cet emplacement.")
# Choisir un personnage pour équiper l'objet
    # Chercher l'objet dans la db
    # Choisir un personnage
    # Si le personnage n'a pas déjà un objet équipé dans l'emplacement correspondant
        # Equiper l'objet sur le personnage
        # Retirer l'objet de l'inventaire du joueur
        # Faire les modifications statistiques sur le personnage
    # Sinon
        # Afficher un message d'erreur et retourner à la sélection d'action

def choose_character(joueur):
    personnages = [
        f"{perso.name} \n {perso.defe} Def - {perso.hp}/{perso.max_HP} Hp - {perso.atk} Atk \n   Head : {perso.head}\n   Chest : {perso.chest}\n   Legs : {perso.legs}\n   Feet : {perso.feet}\n   Weapon : {perso.weapon}"
        for perso in joueur.equipe
    ]

    choice = choisir_element("Choisissez un personnage:", personnages)
    return joueur.equipe[choice-1]
# Choisir un personnage
    # Afficher le personnage avec ses stats et ses équipements


def modify_character_stats_plus(character, object_stat):
    character.add_atk(object_stat["ATK"])
    character.add_def(object_stat["DEF"])
    character.add_hp(object_stat["HP"])
# Faire les modifications statistiques sur le personnage
    # Ajouter les stats attaque et défense
    # Ajouter les stats HP

def monster_drop_objects(db,joueur):
    liste_drop_objects_all_monster = get_monster_drop_objects(joueur)
    liste_drop_objects_monster(db,joueur,liste_drop_objects_all_monster)
# Récupérer les objets droppés du monstre 
    # Récupérer tous les objets que le monstre peut drop
    # Récupérer les objets droppés avec proba

def get_monster_drop_objects(joueur):
    liste_drop = []
    for drop in joueur.enemies:
        liste_drop.extend(drop.drop)
    return liste_drop
# Liste des objets droppés du monstre
    # Liste des objets droppés par le monstre
    # Pour tous les monstres que le joueur a affrontés
        # Ajouter les objets droppés par le monstre à la liste
    # Retourner la liste des objets droppés par le monstre

def liste_drop_objects_monster(db,joueur,liste_drop_objects_monster):
    for drop in liste_drop_objects_monster:
        rarity = get_rarity_of_object(db,drop)
        if random.random() < rarity:
            joueur.inventory.append(drop)
# Récupérer les objets droppés avec proba
    # Pour tous les objets que le monstre peut drop
        # Récupérer la rareté de l'objet actuel
        # Si le tirage au sort est concluant
            # Ajouter l'objet à la liste des objets droppés


def get_rarity_of_object(db,drop):
    rarity_of_object = get_rarity_of_object_type(db,drop)
    probability_of_rarity = get_probability_of_rarity(db,rarity_of_object)
    return probability_of_rarity
# Récupérer la rareté de l'objet actuel
    # Récupérer la rareté de l'objet actuel
    # Récupérer la probabilité de drop de rareté
    # Retourner la probabilité de drop de rareté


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
    for _ in range(ENEMY_TEAM_SIZE):
        enemie = random.choice(list_monstres_difficulty)
        joueur.enemies.append(Enemy(name=enemie["name"], ATK=enemie["ATK"], DEF=enemie["DEF"], HP=enemie["HP"], drop=enemie["drop"]))
# Sélectionner la difficulté en fonction de la vague
    # Sélectionner les personnages avec la difficulté 
    # Ajouter les monstres jusqu'à ce que la liste ennemis soit pleine
        # Sélectionner un monstre aléatoire
        # Ajouter un monstre aléatoire parmi les monstres de la difficulté sélectionnée


def get_difficulte_by_wave(db, wave):
    all_difficulties = get_all_difficulties(db)
    for difficulte in all_difficulties:
        if difficulte["min_wave"] <= wave <= difficulte["max_wave"]:
            return difficulte
# Sélectionner la difficulté en fonction de la vague
    # Aller chercher toutes les difficultés dans la DB
    # Pour chaque difficulté
        # Si la vague actuelle du joueur est comprise entre min_wave et max_wave
            # Retourner la difficulté correspondante

def recuperer_membres_en_vie(equipe):
    membres_en_vie = []
    for membre in equipe:
        if est_entite_en_vie(membre):
            membres_en_vie.append(membre)
    return membres_en_vie

def choose_target_in_team_random(equipe):
    return random.choice(equipe)


def infliger_degats_au_peros(atk, defn):
    degats = max(atk.atk - defn.defe, 1)
    defn.infliger_degats(degats)
    return f"{atk.name} inflige {degats} degats a {defn.name}"


def equipe_attaque_monstre(membres_en_vie, monstre):
    evenements = []
    for membre in membres_en_vie:
        monstres_alive = recuperer_membres_en_vie(monstre)
        if not monstres_alive:
            break
        choice_monstre = choose_target_in_team(membre,monstres_alive)
        # Récupérer les ennemis en vie
        # Si les ennemis ne sont pas en vie
            # break
        # Choisir un ennemi à attaquer
        evenements.append({"message": infliger_degats_au_peros(membre, choice_monstre),
                               "team": copy_team(membres_en_vie), "monster": copy_team(monstre)})
    return evenements

def choose_target_in_team(membre,equipe):
    ennemis = [f"{monstre.name} - {monstre.defe} DEF - HP: {monstre.hp}/{monstre.max_HP}"for monstre in equipe]
    choice = choisir_element(f"{membre.name} - {membre.atk} ATK, attaque :",ennemis)
    return equipe[choice-1]
# Choisir un ennemi à attaquer
    # Sélectionner un ennemi parmi les ennemis en vie
    # Retourner l'ennemi choisi


def monstre_attaque_equipe(monstres, equipe):
    evenements = []
    for monstre in monstres:
        if not est_entite_en_vie(monstre):
            continue
        membres_en_vie = recuperer_membres_en_vie(equipe)
        if not membres_en_vie:
            break
    # Pour chaque monstre
        # Si le monstre est mort
            # Passer au suivant
        # Récupérer les membres en vie
        # Si l'équipe est morte
            # quitter la boucle
        target = choose_target_in_team_random(membres_en_vie)
        evenements.append({"message": infliger_degats_au_peros(monstre, target),
                       "monster": copy_team(monstres), "team": copy_team(equipe)})
    return evenements

def lancer_vague(joueur):
    while est_equipe_en_vie(joueur.enemies) and est_equipe_en_vie(joueur.equipe):
        evenements = []
        membres_en_vie = recuperer_membres_en_vie(joueur.equipe)
        evenements += equipe_attaque_monstre(membres_en_vie, joueur.enemies)
        evenements += monstre_attaque_equipe(joueur.enemies, joueur.equipe)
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