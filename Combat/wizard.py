from character import Character
from skills import PowerStrikeSkill, HealingSkill

class Wizard(Character):
    def __init__(self, name: str = None):
        super().__init__(
            hp=100,
            base_damage=12,
            parry_prob=0.15,
            crit_prob=0.35,
            name=name
        )
        
        self.add_skill(PowerStrikeSkill())
        self.add_skill(HealingSkill(20))
    
    def get_class_name(self):
        return "Wizard"
