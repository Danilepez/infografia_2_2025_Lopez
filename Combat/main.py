from tools import (
    get_player_count, 
    create_character, 
    select_character_class, 
    get_character_name,
    randomize_turn_order,
    show_all_players_status,
    get_alive_players,
    player_turn,
    check_game_over,
    declare_winner
)

def main():
    print("="*60)
    print("🗡️  JUEGO DE COMBATE POR TURNOS  ⚔️")
    print("="*60)
    print("¡Bienvenido al campo de batalla!")
    print("Cada jugador elegirá un personaje y luchará hasta que solo quede uno en pie!.")
    print()
    
    n_players = get_player_count()
    
    players = []
    used_classes = []
    
    print("\n" + "="*40)
    print("CREACIÓN DE PERSONAJES")
    print("="*40)
    
    for i in range(n_players):
        print(f"\n--- Jugador {i+1} ---")
        
        available_classes = [1, 2, 3, 4]
        for used_class in used_classes:
            if used_class in available_classes:
                available_classes.remove(used_class)
        
        if len(available_classes) < 4:
            print(f"Personajes ya seleccionadas: {used_classes}")
            print(f"Personajes disponibles: {available_classes}")
        
        while True:
            character_choice = select_character_class()
            if character_choice in available_classes:
                break
            else:
                print("Ese personaje ya fue seleccionado. Elige otro.")
        
        used_classes.append(character_choice)
        
        character = create_character(character_choice)

        name = get_character_name(character_choice)
        character.set_name(name)
        
        players.append(character)
        print(f"✓ {name} ({character.get_class_name()}) se ha unido a la batalla!")
    
    print("\n" + "="*40)
    print("PARTICIPANTES DEL COMBATE")
    print("="*40)
    for player in players:
        print(f"• {player.name} ({player.get_class_name()}) - {player.hp} HP")
    
    print("\n¡Determinando orden de combate...")
    input("Presiona Enter para continuar...")
    turn_order = randomize_turn_order(players)
    
    print("\n" + "="*50)
    print("🔥 ¡COMIENZA EL COMBATE! 🔥")
    print("="*50)
    input("Presiona Enter para comenzar...")
    
    turn_count = 1
    current_player_index = 0
    
    while True:
        alive_players = get_alive_players(turn_order)
        
        if check_game_over(alive_players):
            break
        
        while (current_player_index >= len(turn_order) or 
               not turn_order[current_player_index].is_alive):
            current_player_index = (current_player_index + 1) % len(turn_order)
        
        current_player = turn_order[current_player_index]
        
        if current_player_index == 0:
            print(f"\n{'🔴' * 20} RONDA {turn_count} {'🔴' * 20}")
            turn_count += 1
        
        show_all_players_status(alive_players)
        
        player_turn(current_player, alive_players)
        
        input("\nPresiona Enter para continuar al siguiente turno...")
        
        current_player_index = (current_player_index + 1) % len(turn_order)
    
    final_alive = get_alive_players(players)
    declare_winner(final_alive)
    
    print("\n" + "="*40)
    print("ESTADÍSTICAS FINALES")
    print("="*40)
    for player in players:
        status = "GANADOR" if player.is_alive else "DERROTADO"
        print(f"{player.name} ({player.get_class_name()}): {status}")
        if player.is_alive:
            print(f"  HP final: {player.hp}/{player.max_hp}")
    
    print("\n¡Gracias por jugar!")
    print("="*60)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🚪 Juego interrumpido por el usuario. ¡Hasta luego!")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")