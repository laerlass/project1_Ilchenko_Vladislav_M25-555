ROOMS = {
    'entrance': {
        'description': 'Вы в темном входе лабиринта. Стены покрыты мхом. На полу лежит старый факел.',
        'exits': {'north': 'hall', 'east': 'trap_room'},
        'items': ['torch'],
        'puzzle': None
    },
    'hall': {
        'description': 'Большой зал с эхом. По центру стоит пьедестал с запечатанным сундуком.',
        'exits': {'south': 'entrance', 'west': 'library', 'north': 'treasure_room'},
        'items': [],
        'puzzle': ('На пьедестале надпись: "Назовите число, которое идет после девяти". Введите ответ цифрой или словом.',
                   ['10', 'ten'], 'magic_gem')
    },
    'trap_room': {
        'description': 'Комната с хитрой плиточной поломкой. На стене видна надпись: "Осторожно — ловушка".',
        'exits': {'west': 'entrance'},
        'items': ['rusty_key'],
        'puzzle': ('Система плит активна. Чтобы пройти, назовите слово "шаг" три раза подряд (введите "шаг шаг шаг")',
                   ['шаг шаг шаг'], 'artifact')
    },
    'library': {
        'description': 'Пыльная библиотека. На полках старые свитки. Где-то здесь может быть ключ от сокровищницы.',
        'exits': {'east': 'hall', 'north': 'armory'},
        'items': ['ancient_book'],
        'puzzle': ('В одном свитке загадка: "Что растет, когда его съедают?" (ответ одно слово)',
                   ['резонанс'], 'mysterious_scroll')
    },
    'armory': {
        'description': 'Старая оружейная комната. На стене висит меч, рядом — небольшая бронзовая шкатулка.',
        'exits': {'south': 'library'},
        'items': ['sword', 'bronze_box'],
        'puzzle': None
    },
    'treasure_room': {
        'description': 'Комната, на столе большой сундук. Дверь заперта — нужен особый ключ.',
        'exits': {'south': 'hall'},
        'items': ['treasure_chest'],
        'puzzle': ('Замок защищен кодом. Введите код (подсказка: это число пятикратного шага, 2*5= ? )',
                   ['10', 'ten'], 'diamond')
    },
    'garden': {
        'description': 'Тихий сад с высокой травой и редкими цветущими кустами. В воздухе слышен запах жасмина.',
        'exits': {'west': 'entrance', 'north': 'fountain'},
        'items': ['herb_bundle'],
        'puzzle': ('Найдите траву, которую не едят куры. Введите ее название.',
                   ['жасмин'], 'flower_crown')
    },
    'fountain': {
        'description': 'Красивая фонтанная площадь с мерцающей водой. В центре — древний фонтан с таинственной статуей.',
        'exits': {'south': 'garden', 'east': 'secret_passage'},
        'items': [],
        'puzzle': ('Что течет, но никогда не устает? (ответ одно слово)',
                   ['вода'], 'aqua_pearl')
    },
    'secret_passage': {
        'description': 'Темный тайный проход, ведущий к неизвестным частям лабиринта.',
        'exits': {'west': 'fountain', 'north': 'underground_chamber'},
        'items': ['old_map'],
        'puzzle': None
    },
    'underground_chamber': {
        'description': 'Тайная подземная комната с таинственными письменами на стенах.',
        'exits': {'south': 'secret_passage', 'north': 'final_chamber'},
        'items': ['ancient_scroll'],
        'puzzle': ('Расшифруйте надпись: "Что выше неба, а ниже земли? (одно слово)"',
                   ['пустота'], 'secret_code')
    },
    'final_chamber': {
        'description': 'Последняя комната лабиринта. Здесь находится древний алтарь и последнее испытание.',
        'exits': {'south': 'underground_chamber'},
        'items': ['golden_statue'],
        'puzzle': ('Выполните последнее задание: введите слово, обозначающее бесконечность.',
                   ['бесконечность'], 'eternity_ring')
    }
}

COMMANDS = {
    "go <direction>": "перейти в направлении (north/south/east/west)",
    "look": "посмотреть на комнату",
    "take <item>": "поднять предмет",
    "use <item>": "использовать предмет",
    "inventory": "показать инвентарь",
    "solve": "решить загадку",
    "help": "помощь по командам",
    "quit/exit": "выйти из игры"
}

