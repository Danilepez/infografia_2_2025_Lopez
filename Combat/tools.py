import random

def get_valid_input(prompt, valid_options, input_type=int):
    while True:
        try:
            user_input = input(prompt)
            
            if input_type == int:
                value = int(user_input)
            elif input_type == str:
                value = str(user_input).strip()
            else:
                value = user_input
                
            if value in valid_options:
                return value
            else:
                print(f"Opción inválida. Opciones válidas: {valid_options}")
        except ValueError:
            print("Entrada inválida. Intente de nuevo.")

def get_player_count():
    return get_valid_input(
        "Ingrese número de jugadores (2-4): ", 
        [2, 3, 4]
    )

def create_character(class_name):
    from rogue import Rogue
    from tank import Tank
    from wizard import Wizard
    from paladin import Paladin
    
    classes = {
        1: Rogue,
        2: Tank,
        3: Wizard,
        4: Paladin
    }
    
    return classes[class_name]()

def show_character_classes():
    print("\n=== PERSONAJES DISPONIBLES ===")
    print("1. Rogue - Alto daño crítico, posibilidad de doble ataque")
    print("   • HP: 80 | Daño: 18 | Crítico: 35% | Esquive: 25%")
    print("   • Habilidades: Furia de Combate, Golpe Vampírico, Aturdimiento")
    
    print("\n2. Tank - Alta defensa y vida, resistencia natural")
    print("   • HP: 120 | Daño: 12 | Crítico: 10% | Esquive: 40%")
    print("   • Habilidades: Escudo Protector, Curación, Frenesí")
    
    print("\n3. Wizard - Ataques mágicos variables, habilidades de área")
    print("   • HP: 70 | Daño: 15 | Crítico: 25% | Esquive: 15%")
    print("   • Habilidades: Bola de Fuego, Curación, Misiles Mágicos")
    
    print("\n4. Paladin - Equilibrado, excelente curación")
    print("   • HP: 100 | Daño: 14 | Crítico: 20% | Esquive: 30%")
    print("   • Habilidades: Curación Divina, Escudo Sagrado, Golpe Divino")
    print("="*50)

def select_character_class():
    show_character_classes()
    return get_valid_input(
        "\nSeleccione su personaje (1-4): ",
        [1, 2, 3, 4]
    )

def get_character_name(class_name):
    class_names = {1: "Rogue", 2: "Tank", 3: "Wizard", 4: "Paladin"}
    while True:
        name = input(f"Ingrese el nombre de su {class_names[class_name]}: ").strip()
        if name:
            return name
        print("El nombre no puede estar vacío.")

def randomize_turn_order(players):
    shuffled_players = players.copy()
    random.shuffle(shuffled_players)
    
    print("\n=== ORDEN DE TURNOS ===")
    for i, player in enumerate(shuffled_players, 1):
        print(f"{i}. {player.name} ({player.get_class_name()})")
    print("="*30)
    
    return shuffled_players

def show_all_players_status(players):
    print("\n=== ESTADO DE JUGADORES ===")
    for player in players:
        if player.is_alive:
            print(f"✓ {player.show_status()}")
        else:
            print(f"✗ {player.name}: DERROTADO")
    print("="*40)

def get_alive_players(players):
    return [player for player in players if player.is_alive]

def select_target(attacker, alive_players):
    targets = [player for player in alive_players if player != attacker]
    
    if not targets:
        return None
    
    print(f"\n{attacker.name}, selecciona tu objetivo:")
    for i, target in enumerate(targets, 1):
        print(f"{i}. {target.name} ({target.hp}/{target.max_hp} HP)")
    print("0. Atras")
    
    choice = get_valid_input(
        "Selecciona el número del objetivo: ",
        list(range(0, len(targets) + 1))
    )
    
    if choice == 0:
        return None  # indica que usuario quiere regresar
    
    return targets[choice - 1]

def player_turn(player, alive_players):
    """
    Maneja el turno completo de un jugador
    """
    print(f"\n{'='*20} TURNO DE {player.name.upper()} {'='*20}")
    print(f"Personaje: {player.get_class_name()}")
    print(f"Estado: {player.show_status()}")
    
    if "stunned" in player.active_effects:
        print(f"{player.name} está aturdido y pierde su turno!")
        player.update_effects()
        return
    
    print("\n¿Qué quieres hacer?")
    print("1. Atacar")
    print("2. Usar habilidad")
    
    if hasattr(player, 'magic_missile') and player.magic_missile.can_use():
        print("3. Misiles Mágicos (Wizard)")
    if hasattr(player, 'divine_strike') and player.divine_strike.can_use():
        print("3. Golpe Divino (Paladin)")
    
    action = get_valid_input(
        "Selecciona tu acción (1-3): ",
        [1, 2, 3] if (hasattr(player, 'magic_missile') or hasattr(player, 'divine_strike')) else [1, 2]
    )
    
    if action == 1:
        target = select_target(player, alive_players)
        if target is None:  # usuario eligio atras
            player_turn(player, alive_players)
            return
        player.attack(target)
    
    elif action == 2:
        print("\nHabilidades disponibles:")
        if not player.skills:
            print("No tienes habilidades")
        else:
            print(player.show_skills())
        
        print("0. Atras")
        
        available_skills = [i+1 for i, skill in enumerate(player.skills) if skill.can_use()]
        available_options = available_skills + [0]  # agregar opcion atras
        
        if not available_skills:
            print("No tienes habilidades con usos restantes")
        
        skill_choice = get_valid_input(
            "Selecciona la habilidad (número): ",
            available_options
        )
        
        if skill_choice == 0:
            print("Regresando al menu principal...")
            player_turn(player, alive_players)
            return
        else:
            skill_choice -= 1  # ajustar indice
            skill = player.skills[skill_choice]
            
            player.use_skill(skill_choice)
    
    elif action == 3:
        if hasattr(player, 'magic_missile') and player.magic_missile.can_use():
            targets = [p for p in alive_players if p != player]
            player.use_magic_missile(targets)
        elif hasattr(player, 'divine_strike') and player.divine_strike.can_use():
            target = select_target(player, alive_players)
            if target is None:
                player_turn(player, alive_players)
                return
            player.use_divine_strike(target)
    
    player.update_effects()

def check_game_over(alive_players):
    if len(alive_players) <= 1:
        return True
    return False

def declare_winner(alive_players):
    if len(alive_players) == 1:
        winner = alive_players[0]
        print(f"\n{'='*50}")
        print(f"🏆 ¡{winner.name} ({winner.get_class_name()}) HA GANADO! 🏆")
        print(f"HP final: {winner.hp}/{winner.max_hp}")
        print(f"{'='*50}")
    else:
        print("\n¡Empate! No hay ganadores.")