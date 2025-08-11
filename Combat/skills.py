class HealingSkill:
    def __init__(self, heal_amount):
        self.name = "Curacion"
        self.description = f"Te cura {heal_amount} HP"
        self.max_uses = 1
        self.uses_left = 1
        self.heal_amount = heal_amount
    
    def can_use(self):
        return self.uses_left > 0
    
    def use(self, caster, target=None):
        if not self.can_use():
            print(f"Ya no puedes usar {self.name}")
            return False
        
        print(f"{caster.name} usa {self.name}!")
        self.uses_left -= 1
        caster.heal(self.heal_amount)
        return True

class ShieldSkill:
    def __init__(self):
        self.name = "Escudo"
        self.description = "Reduce el daño por 3 turnos"
        self.max_uses = 1
        self.uses_left = 1
    
    def can_use(self):
        return self.uses_left > 0
    
    def use(self, caster, target=None):
        if not self.can_use():
            print(f"Ya no puedes usar {self.name}")
            return False
        
        print(f"{caster.name} usa {self.name}!")
        self.uses_left -= 1
        caster.apply_effect("shield", 3)
        return True

class CriticalBoostSkill:
    def __init__(self):
        self.name = "Ataque Critico"
        self.description = "Mas probabilidad de critico por 2 turnos"
        self.max_uses = 1
        self.uses_left = 1
    
    def can_use(self):
        return self.uses_left > 0
    
    def use(self, caster, target=None):
        if not self.can_use():
            print(f"Ya no puedes usar {self.name}")
            return False
        
        print(f"{caster.name} usa {self.name}!")
        self.uses_left -= 1
        caster.apply_effect("critical_boost", 2)
        return True

class PowerStrikeSkill:
    def __init__(self):
        self.name = "Golpe Fuerte"
        self.description = "Tu siguiente ataque hace mas daño"
        self.max_uses = 1
        self.uses_left = 1
    
    def can_use(self):
        return self.uses_left > 0
    
    def use(self, caster, target=None):
        if not self.can_use():
            print(f"Ya no puedes usar {self.name}")
            return False
        
        print(f"{caster.name} usa {self.name}!")
        self.uses_left -= 1
        caster.apply_effect("power_strike", 999)
        return True

class VampireStrikeSkill:
    def __init__(self):
        self.name = "Robar Vida"
        self.description = "Tu siguiente ataque te cura"
        self.max_uses = 1
        self.uses_left = 1
    
    def can_use(self):
        return self.uses_left > 0
    
    def use(self, caster, target=None):
        if not self.can_use():
            print(f"Ya no puedes usar {self.name}")
            return False
        
        print(f"{caster.name} usa {self.name}!")
        self.uses_left -= 1
        caster.apply_effect("vampire", 999)
        return True
