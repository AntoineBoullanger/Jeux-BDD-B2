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

# Aller chercher toutes les difficultés dans la DB
    # Retorune les difficultés dans un tableau
def get_all_difficulties(db):
    return list(db["difficultes"].find({}))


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


# Recupéré la liste de chance
    # Retourne
    
# Récupéré la rareté d'un objet
    # Retourne
 
# Retourne la proba de drop
    # Retorune
    
# Retourne un objet
    # retourne

# Enregistrer l'état actuel du jeu dans un fichier de sauvegarde dans la bdd
    # Enregistre les équipes (nom, vie restante, équipement), vague actuelle, inventaire du joueur



