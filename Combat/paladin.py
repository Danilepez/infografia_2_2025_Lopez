from character import Character
from skills import HealingSkill, ShieldSkill

class Paladin(Character):
    def __init__(self, name: str = None):
        super().__init__(
            hp=100,
            base_damage=13,
            parry_prob=0.3,
            crit_prob=0.1,
            name=name
        )
        
        self.add_skill(HealingSkill(30))
        self.add_skill(ShieldSkill())
    
    def get_class_name(self):
        return "Paladin"
