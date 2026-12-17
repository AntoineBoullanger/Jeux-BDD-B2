import os

import pymongo
from time import sleep
from InquirerPy import inquirer

from constant import DB_NAME, TOP_SCORES_COUNT
from interface import clear_console


# Ouvrir DB
client = pymongo.MongoClient(os.getenv("MONGO_URL"))


def connect_db():
    db = client[DB_NAME]
    return db


def close_db():
    client.close()


def recuperer_persos_db(db):
    return list(db["characters"].find())


def recuperer_monstres_db(db):
    return list(db["monsters"].find())


def est_nom_unique(nom, db):
    if db["scores"].find_one({"player_name": nom}):
        return False
    return True


def enregistrer_score(db, score):
    db.scores.insert_one(score)


def get_score_db(db):
    return list(db.scores.find())


def get_valid_choice(message, options, error_message):
    clear_console()
    choice = inquirer.select(
        message=message,
        choices=options,
        max_height=10,
    ).execute()
    return options.index(choice) + 1


def replay():
    choice = get_valid_choice(
        "Voulez-vous rejouer ?\n1. Oui\n2. Non\nEntrez votre choix: ",
        ["1. Oui", "2. Non"], None)
    return choice == 1


def get_sorted_scores(list_scores):
    scores = sorted(list_scores, key=lambda x: x["waves"], reverse=True)
    return scores


def get_top_scores(list_scores):
    scores = get_sorted_scores(list_scores)
    return scores[:TOP_SCORES_COUNT]


def afficher_scores(scores):
    for score in scores:
        print(f"{score['player_name']} : {score['waves']}")
    sleep(0.5)


def afficher_leaderboard_joueur(db, player):
    scores_db = get_score_db(db)
    scores_db.append(player)
    scores = get_top_scores(scores_db)
    afficher_scores(scores)
