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
    {"name": "Clovis Ier", "ATK": 36, "DEF": 27, "HP": 250},
    {"name": "Charlemagne", "ATK": 42, "DEF": 29, "HP": 270},
    {"name": "Philippe Auguste", "ATK": 40, "DEF": 29, "HP": 260},
    {"name": "Saint Louis", "ATK": 34, "DEF": 33, "HP": 290},
    {"name": "Philippe IV le Bel", "ATK": 38, "DEF": 30, "HP": 260},
    {"name": "Charles VII", "ATK": 36, "DEF": 27, "HP": 250},
    {"name": "Louis XI", "ATK": 42, "DEF": 27, "HP": 250},
    {"name": "François Ier", "ATK": 46, "DEF": 26, "HP": 260},
    {"name": "Henri IV", "ATK": 40, "DEF": 32, "HP": 280},
    {"name": "Louis XIV", "ATK": 44, "DEF": 33, "HP": 290}
]

list_enemies = [
    # ==================== NIVEAU 1 ====================
    {"name": "Empire romain", "ATK": 24, "DEF": 11, "HP": 140, "niveau": 1,
     "drop": ["Casque en cuir", "Épée en bois"]},

    {"name": "Angleterre", "ATK": 26, "DEF": 12, "HP": 150, "niveau": 1,
     "drop": ["Plastron en cuir"]},

    {"name": "Royaume de France", "ATK": 28, "DEF": 12, "HP": 160, "niveau": 1,
     "drop": ["Jambière en cuir", "Épée en bois"]},

    {"name": "Vikings", "ATK": 30, "DEF": 11, "HP": 170, "niveau": 1,
     "drop": ["Bottes en cuir"]},

    {"name": "Empire byzantin", "ATK": 30, "DEF": 14, "HP": 180, "niveau": 1,
     "drop": ["Casque en cuir", "Plastron en cuir"]},

    # ==================== NIVEAU 2 ====================
    {"name": "Saint-Empire romain germanique", "ATK": 32, "DEF": 15, "HP": 200, "niveau": 2,
     "drop": ["Casque en cuir", "Épée en fer"]},

    {"name": "Allemagne", "ATK": 34, "DEF": 17, "HP": 220, "niveau": 2,
     "drop": ["Plastron en fer"]},

    {"name": "Pologne", "ATK": 36, "DEF": 17, "HP": 230, "niveau": 2,
     "drop": ["Jambière en fer", "Épée en fer"]},

    {"name": "Danemark", "ATK": 36, "DEF": 18, "HP": 240, "niveau": 2,
     "drop": ["Casque en fer"]},

    {"name": "Hongrie", "ATK": 38, "DEF": 18, "HP": 250, "niveau": 2,
     "drop": ["Bottes en fer", "Plastron en cuir"]},

    # ==================== NIVEAU 3 ====================
    {"name": "Prusse", "ATK": 40, "DEF": 20, "HP": 270, "niveau": 3,
     "drop": ["Casque en fer", "Épée en acier"]},

    {"name": "Autriche", "ATK": 42, "DEF": 21, "HP": 290, "niveau": 3,
     "drop": ["Plastron en fer", "Jambière en fer"]},

    {"name": "Suède", "ATK": 44, "DEF": 21, "HP": 300, "niveau": 3,
     "drop": ["Épée en acier"]},

    {"name": "Portugal", "ATK": 46, "DEF": 23, "HP": 310, "niveau": 3,
     "drop": ["Bottes en fer", "Casque en fer"]},

    {"name": "Empire mongol", "ATK": 48, "DEF": 23, "HP": 330, "niveau": 3,
     "drop": ["Plastron en fer", "Épée en acier"]},

    # ==================== NIVEAU 4 ====================
    {"name": "Espagne", "ATK": 50, "DEF": 24, "HP": 350, "niveau": 4,
     "drop": ["Casque en or", "Épée en acier"]},

    {"name": "Russie", "ATK": 52, "DEF": 26, "HP": 370, "niveau": 4,
     "drop": ["Plastron en or"]},

    {"name": "Japon féodal", "ATK": 54, "DEF": 26, "HP": 380, "niveau": 4,
     "drop": ["Jambière en or", "Épée en acier"]},

    {"name": "Chine impériale", "ATK": 56, "DEF": 27, "HP": 400, "niveau": 4,
     "drop": ["Bottes en or", "Casque en or"]},

    {"name": "Royaume de Naples", "ATK": 58, "DEF": 29, "HP": 420, "niveau": 4,
     "drop": ["Plastron en or", "Épée en acier"]},

    # ==================== NIVEAU 5 ====================
    {"name": "Empire ottoman", "ATK": 60, "DEF": 30, "HP": 440, "niveau": 5,
     "drop": ["Casque en or", "Épée en acier"]},

    {"name": "Bourgogne", "ATK": 62, "DEF": 32, "HP": 460, "niveau": 5,
     "drop": ["Plastron en or", "Jambière en or"]},

    {"name": "Empire britannique", "ATK": 64, "DEF": 32, "HP": 480, "niveau": 5,
     "drop": ["Bottes en or", "Épée en acier"]},

    {"name": "Empire napoléonien", "ATK": 68, "DEF": 33, "HP": 500, "niveau": 5,
     "drop": ["Casque en diamant", "Épée en diamant"]},

    {"name": "Empire aztèque", "ATK": 70, "DEF": 35, "HP": 540, "niveau": 5,
     "drop": ["Plastron en diamant", "Jambière en diamant"]}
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
    {"name" : "Commun", "chance": 0.2},
    {"name" : "Rare", "chance": 0.1},
    {"name" : "Épique", "chance": 0.08},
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
