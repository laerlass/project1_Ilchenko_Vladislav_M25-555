import math

def describe_current_room(game_state):
    from constants import ROOMS
    
    room_key = game_state['current_room']
    room = ROOMS[room_key]

    # Название комнаты в верхнем регистре
    print(f"== {room_key.upper()} ==")
    # Описание комнаты
    print(room['description'])

    # Видимые предметы
    items = room.get('items', [])
    if items:
        print("Заметные предметы:")
        for item in items:
            print(f"- {item}")

    # Доступные выходы
    exits = room.get('exits', [])
    if exits:
        print("Выходы:")
        for direction in exits:
            print(f"- {direction}")

    # Сообщение о наличии загадки
    if room.get('puzzle'):
        print("Кажется, здесь есть загадка (используйте команду solve).")

def solve_puzzle(game_state):
    """
    Функция решения загадок в текущей комнате.
    game_state: dict с ключами 'current_room', 'rooms', 'player'
    """
    room = game_state['rooms'][game_state['current_room']]
    puzzle = room.get('puzzle')
    if not puzzle:
        print("Загадок здесь нет.")
        return

    print(puzzle['question'])
    user_answer = input("Ваш ответ: ")

    question, answers, reward = puzzle
    user_answer = input("Ответ: ").strip().lower()
    valid_answers = [a.lower() for a in answers]
    
    # Проверяем ответ
    if user_answer in valid_answers:
        print("Вы успешно решили загадку!")
        # Удаляем загадку, чтобы нельзя было решить дважды:
        room.pop('puzzle')
        # Добавляем награду игроку (например, предмет или очки):
        if reward:
            game_state['inventory'].append(reward)
            print(f"Вы получили награду: {reward}")
    else:
        print("Неверно. Попробуйте снова.")
        if room == "trap_room":
            from utils import trigger_trap
            trigger_trap(game_state)

def attempt_open_treasure(game_state):
    global game_over

    room_key = game_state["current_room"]
    room = game_state["rooms"][room_key]
    items = room.get("items", [])
    inventory = game_state.get("inventory", [])

    if "treasure_chest" not in items:
        print("Здесь нет сундука с сокровищами.")
        return

    if "treasure_key" in inventory:
        print("Вы применяете ключ, и замок щёлкает. Сундук открыт!")
        items.remove("treasure_chest")
        room["items"] = items
        print("В сундуке сокровище! Вы победили!")
        game_over = True
        return

    print("Сундук заперт. Похоже, его можно открыть кодом.")
    choice = input("Ввести код? (да/нет): ").strip().lower()

    if choice != "да":
        print("Вы отступаете от сундука.")
        return

    puzzle = room.get("puzzle")
    if not puzzle:
        print("Кода для сундука вы не находите. Взлом не удаётся.")
        return
    print(puzzle[0])
    code = input("Введите код: ")

    if code and str(code).strip().lower() == str(puzzle[1]).strip().lower():
        print("Код верный! Замок щёлкает, и сундук открывается.")
        items.remove("treasure_chest")
        room["items"] = items
        room.pop("puzzle", None)
        print("В сундуке сокровище! Вы победили!")
        game_over = True
    else:
        print("Код неверный. Сундук остаётся запертым.")

def pseudo_random(seed, modulo):
    """
    Генерирует псевдослучайное целое число в диапазоне [0, modulo)
    на основе арифметики и синуса, без использования random.
    """
    x = math.sin(seed * 12.9898) * 43758.5453
    fractional_part = x - math.floor(x)
    result = int(fractional_part * modulo)
    return result

def show_help(commands):
    print("Доступные команды:")
    for cmd, desc in commands.items():
        print(f"{cmd:<16} — {desc}")


def trigger_trap(game_state):
    """
    Имитация срабатывания ловушки.
    В случае наличия предметов — случайно забирает один из инвентаря.
    Если инвентарь пуст — шанс на 'гибель'.
    """
    print("Ловушка активирована! Пол стал дрожать...")

    inventory = game_state.get("inventory", [])
    if inventory:
        # Есть предметы — случайно теряем один
        idx = pseudo_random(game_state['steps'], len(inventory))
        lost_item = inventory.pop(idx)
        print(f"Вы потеряли предмет: {lost_item}")
    else:
        # Нет предметов — шанс проиграть
        chance = pseudo_random(game_state['steps'], 10)
        if chance < 3:
            print("Вас поглотила ловушка... Игра окончена!")
            game_state['game_over'] = True
        else:
            print("Вам удалось избежать фатальных последствий!")

def random_event(game_state):
    """
    Имитация случайных событий при перемещении игрока.
    Используйте pseudo_random() для определения события.
    """
    # Событие происходит с низкой вероятностью (например, 1/10)
    if pseudo_random(game_state['steps'], 10) != 0:
        return  # Ничего не произошло

    # Определяем тип события
    event_type = pseudo_random(game_state['steps'] + 42, 3)
    current_room = game_state["current_room"]
    rooms = game_state["rooms"]
    inventory = game_state.get("inventory", [])

    if event_type == 0:
        # Сценарий 1 — находка
        print("Вы заметили на полу монетку!")
        rooms[current_room].setdefault("items", []).append("coin")
    elif event_type == 1:
        # Сценарий 2 — испуг
        print("Вы слышите странный шорох в темноте...")
        if "sword" in inventory:
            print("Вы вытаскиваете меч — существо пугается и убегает!")
    elif event_type == 2:
        # Сценарий 3 — ловушка
        if current_room == "trap_room" and "torch" not in inventory:
            print("В этой комнате очень опасно двигаться без света...")
            from utils import trigger_trap  # если trigger_trap реализован тут же
            trigger_trap(game_state)
