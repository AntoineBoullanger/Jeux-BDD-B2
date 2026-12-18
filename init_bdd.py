from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
from constant import DB_NAME

db = client[DB_NAME]
characters = db["characters"]
enemies = db["monsters"]
drops = db["drops"]
chances_drop = db["chances_drop"]
users = db["scores"]
difficultes = db["difficultes"]




list_characters = [
    {"name": "Clovis Ier", "ATK": 18, "DEF": 18, "HP": 125},
    {"name": "Charlemagne", "ATK": 21, "DEF": 19, "HP": 135},
    {"name": "Philippe Auguste", "ATK": 20, "DEF": 19, "HP": 130},
    {"name": "Saint Louis", "ATK": 17, "DEF": 22, "HP": 145},
    {"name": "Philippe IV le Bel", "ATK": 19, "DEF": 20, "HP": 130},
    {"name": "Charles VII", "ATK": 18, "DEF": 18, "HP": 125},
    {"name": "Louis XI", "ATK": 21, "DEF": 18, "HP": 125},
    {"name": "François Ier", "ATK": 23, "DEF": 17, "HP": 130},
    {"name": "Henri IV", "ATK": 20, "DEF": 21, "HP": 140},
    {"name": "Louis XIV", "ATK": 22, "DEF": 22, "HP": 145}
]


list_enemies = [
    {"name": "Empire romain", "ATK": 12, "DEF": 7, "HP": 70, "niveau": 1, "drop": ["Casque en cuir", "Plastron en cuir", "Jambière en cuir", "Bottes en cuir", "Épée en bois"]},
    {"name": "Angleterre", "ATK": 14, "DEF": 8, "HP": 80, "niveau": 1, "drop": ["Casque en cuir", "Plastron en cuir", "Jambière en cuir", "Bottes en cuir", "Épée en bois"]},
    {"name": "Saint-Empire romain germanique", "ATK": 15, "DEF": 10, "HP": 95, "niveau": 2, "drop": ["Casque en cuir", "Plastron en cuir", "Jambière en cuir", "Bottes en cuir", "Épée en bois"]},
    {"name": "Allemagne", "ATK": 17, "DEF": 11, "HP": 105, "niveau": 2, "drop": ["Casque en cuir", "Plastron en cuir", "Jambière en cuir", "Bottes en cuir", "Épée en bois"]},
    {"name": "Prusse", "ATK": 18, "DEF": 13, "HP": 115, "niveau": 3, "drop": ["Casque en cuir", "Plastron en cuir", "Jambière en cuir", "Bottes en cuir", "Épée en bois"]},
    {"name": "Autriche", "ATK": 20, "DEF": 14, "HP": 125, "niveau": 3, "drop": ["Casque en cuir", "Plastron en cuir", "Jambière en cuir", "Bottes en cuir", "Épée en bois"]},
    {"name": "Espagne", "ATK": 21, "DEF": 15, "HP": 135, "niveau": 4, "drop": ["Casque en cuir", "Plastron en cuir", "Jambière en cuir", "Bottes en cuir", "Épée en bois"]},
    {"name": "Russie", "ATK": 22, "DEF": 16, "HP": 145, "niveau": 4, "drop": ["Casque en cuir", "Plastron en cuir", "Jambière en cuir", "Bottes en cuir", "Épée en bois"]},
    {"name": "Empire ottoman", "ATK": 24, "DEF": 18, "HP": 155, "niveau": 5, "drop": ["Casque en cuir", "Plastron en cuir", "Jambière en cuir", "Bottes en cuir", "Épée en bois"]},
    {"name": "Bourgogne", "ATK": 25, "DEF": 19, "HP": 165, "niveau": 5, "drop": ["Casque en cuir", "Plastron en cuir", "Jambière en cuir", "Bottes en cuir", "Épée en bois"]}
]

list_drop = [
    {"name" : "Casque en cuir", "ATK": 0, "DEF" : 2, "HP": 0, "rarity": "Commun", "type": "head"},
    {"name" : "Casque en fer", "ATK": 0, "DEF" : 4, "HP": 0, "rarity": "Rare", "type": "head"},
    {"name" : "Casque en or", "ATK": 0, "DEF" : 6, "HP": 0, "rarity": "Épique", "type": "head"},
    {"name" : "Casque en diamant", "ATK": 0, "DEF" : 8, "HP": 0, "rarity": "Légendaire", "type": "head"},
    {"name" : "Plastron en cuir", "ATK": 0, "DEF" : 3, "HP": 0, "rarity": "Commun", "type": "chest"},
    {"name" : "Plastron en fer", "ATK": 0, "DEF" : 6, "HP": 0, "rarity": "Rare", "type": "chest"},
    {"name" : "Plastron en or", "ATK": 0, "DEF" : 9, "HP": 0, "rarity": "Épique", "type": "chest"},
    {"name" : "Plastron en diamant", "ATK": 0, "DEF" : 12, "HP": 0, "rarity": "Légendaire", "type": "chest"},
    {"name" : "Jambière en cuir", "ATK": 0, "DEF" : 2, "HP": 0, "rarity": "Commun", "type": "legs"},
    {"name" : "Jambière en fer", "ATK": 0, "DEF" : 4, "HP": 0, "rarity": "Rare", "type": "legs"},
    {"name" : "Jambière en or", "ATK": 0, "DEF" : 6, "HP": 0, "rarity": "Épique", "type": "legs"},
    {"name" : "Jambière en diamant", "ATK": 0, "DEF" : 8, "HP": 0, "rarity": "Légendaire", "type": "legs"},
    {"name" : "Bottes en cuir", "ATK": 0, "DEF" : 1, "HP": 0, "rarity": "Commun", "type": "feet"},
    {"name" : "Bottes en fer", "ATK": 0, "DEF" : 2, "HP": 0, "rarity": "Rare", "type": "feet"},
    {"name" : "Bottes en or", "ATK": 0, "DEF" : 3, "HP": 0, "rarity": "Épique", "type": "feet"},
    {"name" : "Bottes en diamant", "ATK": 0, "DEF" : 4, "HP": 0, "rarity": "Légendaire", "type": "feet"},
    {"name" : "Épée en bois", "ATK": 3, "DEF" : 0, "HP": 0, "rarity": "Commun", "type": "weapon"},
    {"name" : "Épée en fer", "ATK": 5, "DEF" : 0, "HP": 0, "rarity": "Rare", "type": "weapon"},
    {"name" : "Épée en acier", "ATK": 7, "DEF" : 0, "HP": 0, "rarity": "Épique", "type": "weapon"},
    {"name" : "Epée en diamant", "ATK": 8, "DEF" : 0, "HP": 0, "rarity": "Légendaire", "type": "weapon"}
]

list_chances_drop = [
    {"name" : "Commun", "chance": 0.5},
    {"name" : "Rare", "chance": 0.3},
    {"name" : "Épique", "chance": 0.15},
    {"name" : "Légendaire", "chance": 0.05}
]

list_difficultes = [
    {"name": "Facile", "niveau": 1,"min_wave": 1, "max_wave": 5},
    {"name": "Moyen", "niveau": 2,"min_wave": 6, "max_wave": 10},
    {"name": "Difficile", "niveau": 3,"min_wave": 11, "max_wave": 15},
    {"name": "Expert", "niveau": 4,"min_wave": 16, "max_wave": 20},
    {"name": "Légendaire", "niveau": 5,"min_wave": 21, "max_wave": 25}
]

characters.insert_many(list_characters)
enemies.insert_many(list_enemies)
drops.insert_many(list_drop)
chances_drop.insert_many(list_chances_drop)
difficultes.insert_many(list_difficultes)
