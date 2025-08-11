import random

class Character:
    def __init__(
        self, 
        hp: int, 
        base_damage: int, 
        parry_prob: float, 
        crit_prob: float,
        name: str = None
    ):
        self.max_hp = hp
        self.hp = hp
        self.base_damage = base_damage
        self.parry_prob = parry_prob
        self.crit_prob = crit_prob
        self.name = name
        self.skills = []
        self.active_effects = {}
        self.is_alive = True
    
    def attack(self, other):
        if not self.is_alive:
            print(f"{self.name} esta muerto y no puede atacar")
            return
            
        current_crit_prob = self.crit_prob
        if "critical_boost" in self.active_effects:
            current_crit_prob += 0.3
            
        base_damage = self.base_damage
        power_strike_used = False
        if "power_strike" in self.active_effects:
            base_damage = int(base_damage * 1.5)
            power_strike_used = True
            del self.active_effects["power_strike"]
            print(f"{self.name} usa su golpe fuerte!")
            
        is_critical = random.random() <= current_crit_prob
        damage = base_damage * 2 if is_critical else base_damage
        
        if is_critical:
            damage_type = "critico"
        elif power_strike_used:
            damage_type = "fuerte"
        else:
            damage_type = "normal"
            
        print(f"{self.name} ataca a {other.name} con {damage} de daño {damage_type}")
        
        if "vampire" in self.active_effects:
            heal_amount = damage // 3
            self.heal(heal_amount)
            print(f"{self.name} roba {heal_amount} HP!")
            del self.active_effects["vampire"]
        
        other.hurt(damage)

    def hurt(self, damage: int):
        if not self.is_alive:
            return
            
        if "shield" in self.active_effects:
            damage = damage // 2
            print(f"{self.name} tiene un escudo! Daño reducido a {damage}")
        
        damage_taken = 0 if random.random() <= self.parry_prob else damage
        
        if damage_taken == 0:
            print(f"{self.name} esquivo el ataque!")
        else:
            self.hp -= damage_taken
            print(f"{self.name} recibio {damage_taken} de daño. HP: {self.hp}")
            
        if self.hp <= 0:
            self.hp = 0
            self.is_alive = False
            print(f"{self.name} ha sido derrotado!")
    
    def set_name(self, name):
        self.name = name
    
    def add_skill(self, skill):
        self.skills.append(skill)
    
    def use_skill(self, skill_index, target=None):
        if not self.is_alive:
            print(f"{self.name} está muerto y no puede usar habilidades")
            return False
            
        if skill_index < 0 or skill_index >= len(self.skills):
            print("Índice de habilidad inválido")
            return False
            
        skill = self.skills[skill_index]
        return skill.use(self, target)
    
    def apply_effect(self, effect_name, duration):
        self.active_effects[effect_name] = duration
        if duration == 999:
            print(f"{self.name} tiene efecto '{effect_name}' para el siguiente ataque")
        else:
            print(f"{self.name} tiene efecto '{effect_name}' por {duration} turnos")
    
    def update_effects(self):
        effects_to_remove = []
        for effect, duration in self.active_effects.items():
            if effect in ["power_strike", "vampire"]:
                continue
            
            duration -= 1
            if duration <= 0:
                effects_to_remove.append(effect)
                print(f"El efecto '{effect}' de {self.name} termino")
            else:
                self.active_effects[effect] = duration
        
        for effect in effects_to_remove:
            del self.active_effects[effect]
    
    def heal(self, amount):
        if not self.is_alive:
            return
            
        old_hp = self.hp
        self.hp = min(self.max_hp, self.hp + amount)
        healed = self.hp - old_hp
        print(f"{self.name} se curo {healed} HP. HP: {self.hp}")
    
    def show_status(self):
        status = f"{self.name}: {self.hp}/{self.max_hp} HP"
        if self.active_effects:
            effects = ", ".join([f"{effect}({turns})" for effect, turns in self.active_effects.items()])
            status += f" | Efectos: {effects}"
        return status
    
    def show_skills(self):
        if not self.skills:
            return "No tiene habilidades"
        
        skill_list = []
        for i, skill in enumerate(self.skills):
            skill_list.append(f"{i+1}. {skill.name} ({skill.uses_left} usos)")
        return "\n".join(skill_list)