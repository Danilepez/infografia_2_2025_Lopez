from character import Character
from skills import CriticalBoostSkill, VampireStrikeSkill

class Rogue(Character):
    def __init__(self, name: str = None):
        super().__init__(
            hp=100,
            base_damage=20,
            parry_prob=0.15,
            crit_prob=0.25,
            name=name
        )
        
        self.add_skill(CriticalBoostSkill())
        self.add_skill(VampireStrikeSkill())
    
    def get_class_name(self):
        return "Rogue"