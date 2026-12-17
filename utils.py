import os
import pymongo
from constant import DB_NAME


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

# Recupérer la difficulté par rapport à la vague actuelle du joueur
    # Pour tous les éléments dans difficulté
        # Si la vague actuelle du joueur est comprise entre min_level et max_level
            # Retourn la difficulté correspondante

# Récupérer les monstres de la difficulté correspondante
    # Récupérer tous les monstres de la difficulté correspondante


def est_nom_unique(nom, db):
    if db["scores"].find_one({"player_name": nom}):
        return False
    return True


def enregistrer_score(db, score):
    db.scores.insert_one(score)


def get_score_db(db):
    return list(db.scores.find())








