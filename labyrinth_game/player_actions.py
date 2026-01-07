from utils import describe_current_room, random_event


def show_inventory(game_state):
    """
    Показывает содержимое инвентаря игрока или сообщает, что инвентарь пуст.
    """
    inventory = game_state.get('inventory', [])
    if inventory:
        print("Ваш инвентарь:")
        for item in inventory:
            print(f"- {item}")
    else:
        print("Инвентарь пуст.")


def get_input(prompt="> "):
    try:
        user_input = input(prompt)
        return user_input
    except (KeyboardInterrupt, EOFError):
        print("\nВыход из игры.")
        return "quit"


def move_player(game_state, direction):
    """
    Перемещает игрока по лабиринту.
    Аргументы:
        game_state (dict): состояние игры, содержит текущую комнату, 
        счетчик шагов и описание комнат.
        direction (str): направление движения ('north', 'east', 'south', 'west').
    """

    current_room = game_state["current_room"]
    rooms = game_state["rooms"]
    inventory = game_state.get("inventory", [])

    # Проверяем, есть ли выход из текущей комнаты в заданном направлении
    exits = rooms[current_room]["exits"]
    if direction in exits:
        # Переход в новую комнату
        new_room = exits[direction]
        if new_room == "treasure_room":
            if "rusty_key" in inventory:
                print(
                    "Вы используете найденный ключ, чтобы открыть путь в комнату "
                    "сокровищ.")
                game_state["current_room"] = new_room
                game_state["steps"] += 1
                # Выводим описание новой комнаты
                describe_current_room(game_state)
            else:
                print("Дверь заперта. Нужен ключ, чтобы пройти дальше.")
        else:
            game_state["current_room"] = new_room
            game_state["steps"] += 1
            # Выводим описание новой комнаты
            describe_current_room(game_state)
            # После перехода вызываем случайное событие
            random_event(game_state)
    else:
        # Если выхода нет — сообщение
        print("Нельзя пойти в этом направлении.")


def take_item(game_state, item_name):
    """
    Позволяет игроку подобрать предмет в текущей комнате.
    Аргументы:
        game_state (dict): состояние игры (текущая комната, инвентарь, описание комнат).
        item_name (str): название предмета.
    """
    current_room = game_state["current_room"]
    rooms = game_state["rooms"]
    inventory = game_state.setdefault("inventory", [])

    items = rooms[current_room].get("items", [])

    if item_name in items:
        if item_name == 'treasure_chest':
            print("Вы не можете поднять сундук, он слишком тяжелый.")
            return
        else:
            # Добавить предмет в инвентарь
            inventory.append(item_name)
            # Удалить предмет из комнаты
            items.remove(item_name)
            print(f"Вы подняли: {item_name}")
            # random_event(game_state)
    else:
        print("Такого предмета здесь нет.")


def use_item(game_state, item_name):
    """
    Использует предмет из инвентаря игрока.
    Аргументы:
        game_state (dict): состояние игры
        item_name (str): название предмета
    """
    inventory = game_state.get("inventory", [])

    # Проверка наличия предмета
    if item_name not in inventory:
        print("У вас нет такого предмета.")
        return

    match item_name:
        case "torch":
            print("Вы зажигаете факел. Вокруг стало светлее!")
        case "sword":
            print("Меч в ваших руках придаёт вам уверенности.")
        case "bronze box":
            # Проверяем, есть ли ключ
            if "rusty_key" not in inventory:
                inventory.append("rusty_key")
                print("Вы открыли бронзовую шкатулку и нашли ржавый ключ!")
            else:
                print("Бронзовая шкатулка пуста.")
        case _:
            print("Вы не знаете, как использовать этот предмет.")
