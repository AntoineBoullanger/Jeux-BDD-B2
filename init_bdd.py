from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
from constant import DB_NAME

db = client[DB_NAME]
characters = db["characters"]
enemies = db["monsters"]
drops = db["drops"]
chances_drop = db["chances_drop"]
users = db["scores"]



list_characters = [
    {"name": "Clovis Ier", "ATK": 18, "DEF": 17, "HP": 120},
    {"name": "Charlemagne", "ATK": 22, "DEF": 19, "HP": 140},
    {"name": "Philippe Auguste", "ATK": 20, "DEF": 18, "HP": 125},
    {"name": "Saint Louis", "ATK": 16, "DEF": 22, "HP": 150},
    {"name": "Philippe IV le Bel", "ATK": 19, "DEF": 19, "HP": 120},
    {"name": "Charles VII", "ATK": 17, "DEF": 16, "HP": 110},
    {"name": "Louis XI", "ATK": 21, "DEF": 17, "HP": 115},
    {"name": "François Ier", "ATK": 23, "DEF": 15, "HP": 125},
    {"name": "Henri IV", "ATK": 20, "DEF": 20, "HP": 135},
    {"name": "Louis XIV", "ATK": 24, "DEF": 21, "HP": 145}
]


list_enemies = [
    {"name": "Empire romain", "ATK": 10, "DEF": 5, "HP": 55, "drops": ["Casque en cuir", "Plastron en cuir", "Jambière en cuir", "Bottes en cuir", "Épée en bois"]},
    {"name": "Angleterre", "ATK": 13, "DEF": 7, "HP": 70, "drops": ["Casque en fer", "Plastron en fer", "Jambière en fer", "Bottes en fer", "Épée en fer"]},
    {"name": "Saint-Empire romain germanique", "ATK": 15, "DEF": 10, "HP": 85, "drops": ["Casque en or", "Plastron en or", "Jambière en or", "Bottes en or", "Épée en acier"]},
    {"name": "Allemagne", "ATK": 17, "DEF": 11, "HP": 95, "drops": ["Casque en diamant", "Plastron en diamant", "Jambière en diamant", "Bottes en diamant", "Epée en diamant"]},
    {"name": "Prusse", "ATK": 18, "DEF": 12, "HP": 105, "drops": ["Casque en diamant", "Plastron en diamant", "Jambière en diamant", "Bottes en diamant", "Epée en diamant"]},
    {"name": "Autriche", "ATK": 20, "DEF": 14, "HP": 115, "drops": ["Casque en diamant", "Plastron en diamant", "Jambière en diamant", "Bottes en diamant", "Epée en diamant"]},
    {"name": "Espagne", "ATK": 22, "DEF": 15, "HP": 125, "drops": ["Casque en diamant", "Plastron en diamant", "Jambière en diamant", "Bottes en diamant", "Epée en diamant"]},
    {"name": "Russie", "ATK": 23, "DEF": 16, "HP": 135, "drops": ["Casque en diamant", "Plastron en diamant", "Jambière en diamant", "Bottes en diamant", "Epée en diamant"]},
    {"name": "Empire ottoman", "ATK": 25, "DEF": 18, "HP": 145, "drops": ["Casque en diamant", "Plastron en diamant", "Jambière en diamant", "Bottes en diamant", "Epée en diamant"]},
    {"name": "Bourgogne", "ATK": 27, "DEF": 20, "HP": 160, "drops": ["Casque en diamant", "Plastron en diamant", "Jambière en diamant", "Bottes en diamant", "Epée en diamant"]}
]

list_drop = [
    {"name" : "Casque en cuir", "ATK": 0, "DEF" : 2, "HP": 0, "rarity": "Commun"},
    {"name" : "Casque en fer", "ATK": 0, "DEF" : 4, "HP": 0, "rarity": "Rare"},
    {"name" : "Casque en or", "ATK": 0, "DEF" : 6, "HP": 0, "rarity": "Épique"},
    {"name" : "Casque en diamant", "ATK": 0, "DEF" : 8, "HP": 0, "rarity": "Légendaire"},
    {"name" : "Plastron en cuir", "ATK": 0, "DEF" : 3, "HP": 0, "rarity": "Commun"},
    {"name" : "Plastron en fer", "ATK": 0, "DEF" : 6, "HP": 0, "rarity": "Rare"},
    {"name" : "Plastron en or", "ATK": 0, "DEF" : 9, "HP": 0, "rarity": "Épique"},
    {"name" : "Plastron en diamant", "ATK": 0, "DEF" : 12, "HP": 0, "rarity": "Légendaire"},
    {"name" : "Jambière en cuir", "ATK": 0, "DEF" : 2, "HP": 0, "rarity": "Commun"},
    {"name" : "Jambière en fer", "ATK": 0, "DEF" : 4, "HP": 0, "rarity": "Rare"},
    {"name" : "Jambière en or", "ATK": 0, "DEF" : 6, "HP": 0, "rarity": "Épique"},
    {"name" : "Jambière en diamant", "ATK": 0, "DEF" : 8, "HP": 0, "rarity": "Légendaire"},
    {"name" : "Bottes en cuir", "ATK": 0, "DEF" : 1, "HP": 0, "rarity": "Commun"},
    {"name" : "Bottes en fer", "ATK": 0, "DEF" : 2, "HP": 0, "rarity": "Rare"},
    {"name" : "Bottes en or", "ATK": 0, "DEF" : 3, "HP": 0, "rarity": "Épique"},
    {"name" : "Bottes en diamant", "ATK": 0, "DEF" : 4, "HP": 0, "rarity": "Légendaire"},
    {"name" : "Épée en bois", "ATK": 3, "DEF" : 0, "HP": 0, "rarity": "Commun"},
    {"name" : "Épée en fer", "ATK": 5, "DEF" : 0, "HP": 0, "rarity": "Rare"},
    {"name" : "Épée en acier", "ATK": 7, "DEF" : 0, "HP": 0, "rarity": "Épique"},
    {"name" : "Epée en diamant", "ATK": 8, "DEF" : 0, "HP": 0, "rarity": "Légendaire"}
]

list_chances_drop = [
    {"name" : "Commun", "chance": 0.5},
    {"name" : "Rare", "chance": 0.3},
    {"name" : "Épique", "chance": 0.15},
    {"name" : "Légendaire", "chance": 0.05}
]

characters.insert_many(list_characters)
enemies.insert_many(list_enemies)
drops.insert_many(list_drop)
chances_drop.insert_many(list_chances_drop)
