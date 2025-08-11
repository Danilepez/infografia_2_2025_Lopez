from character import Character
from skills import ShieldSkill, HealingSkill

class Tank(Character):
    def __init__(self, name: str = None):
        super().__init__(
            hp=100,
            base_damage=15,
            parry_prob=0.35,
            crit_prob=0.2,
            name=name
        )
        
        self.add_skill(ShieldSkill())
        self.add_skill(HealingSkill(25))
    
    def get_class_name(self):
        return "Tank"