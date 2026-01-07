# main.py
from constants import COMMANDS, ROOMS
from player_actions import move_player, take_item, use_item
from utils import attempt_open_treasure, describe_current_room, show_help, solve_puzzle


def process_command(game_state, command):
    """
    Обрабатывает команду пользователя.
    """
    parts = command.strip().split(maxsplit=1)
    cmd = parts[0].lower() if parts else ""
    arg = parts[1] if len(parts) > 1 else ""

    directions = {"north", "south", "east", "west"}

    # движение по односложным командам
    if cmd in directions:
        move_player(game_state, cmd)
        return True

    match cmd:
        case "look":
            describe_current_room(game_state)
        case "go":
            if arg:
                move_player(game_state, arg)
            else:
                print("Куда идти?")
        case "take":
            if arg:
                take_item(game_state, arg)
            else:
                print("Что взять?")
        case "use":
            if arg:
                use_item(game_state, arg)
            else:
                print("Что использовать?")
        case "inventory":
            inventory = game_state.get("inventory", [])
            if inventory:
                print("Ваш инвентарь:", ", ".join(inventory))
            else:
                print("Инвентарь пуст.")
        case "quit" | "exit":
            print("Вы вышли из игры.")
            return False
        case 'solve':
            if game_state['current_room'] == 'treasure_room':
                attempt_open_treasure(game_state)
            else:
                solve_puzzle(game_state)
        case "help" | "show help":
            show_help(COMMANDS)
        case _:
            print("Неизвестная команда. Попробуйте еще раз.")
    return True


def main():
    game_state = {
        "current_room": "entrance",
        "steps": 0,
        "rooms": ROOMS,
        "inventory": [],
        "game_over": False

    }
    print("Добро пожаловать в Лабиринт сокровищ!")
    describe_current_room(game_state)

    while not game_state['game_over']:
        user_input = input("> ")
        if not process_command(game_state, user_input):
            break

    if game_state['game_over']:
        print("Игра завершена. Поздравляем с победой!")


if __name__ == "__main__":
    main()
