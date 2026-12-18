from constant import TEAM_SIZE


class Joueur:
    def __init__(self, name, waves, actual_wave, equipe, enemies, inventory):
        self.name = name
        self.waves = waves
        self.actual_wave = actual_wave
        self.equipe = equipe
        self.enemies = enemies
        self.inventory = inventory
        
    def afficher_score(self):
        print(f"{self.name} a atteint la vague {self.waves}")

    def to_db_score(self):
        return {"player_name": self.name, "waves": self.waves}
    
    def est_equipe_complete(self):
        return len(self.equipe) >= TEAM_SIZE
    

    
class Character:
    def __init__(self, name, ATK, DEF, HP, head=None, chest=None, legs=None, feet=None, weapon=None):
        self.name = name
        self.atk = ATK
        self.defe = DEF
        self.max_HP = HP
        self.hp = HP
        self.head = head
        self.chest = chest
        self.legs = legs
        self.feet = feet
        self.weapon = weapon
        
    def infliger_degats(self, degats):
        self.hp -= degats
        if self.hp < 0:
            self.hp = 0
    
    def add_def(self, value):
        self.defe += value
    
    def add_atk(self, value):
        self.atk += value
        
    def add_hp(self, value):
        if self.hp + value > self.max_HP:
            self.hp = self.max_HP
        else:
            self.hp += value


class Enemy(Character):
    def __init__(self, name, ATK, DEF, HP,drop):
        super().__init__(name, ATK, DEF, HP)
        self.drop = drop
        


