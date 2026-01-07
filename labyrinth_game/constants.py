ROOMS = {
    'entrance': {
        'description': (
            'Вы в темном входе лабиринта. Стены покрыты мхом. '
            'На полу лежит старый факел.'
        ),
        'exits': {'north': 'hall', 'east': 'trap_room'},
        'items': ['torch'],
        'puzzle': None,
    },
    'hall': {
        'description': (
            'Большой зал с эхом. По центру стоит пьедестал с запечатанным сундуком.'
        ),
        'exits': {'south': 'entrance', 'west': 'library', 'north': 'treasure_room'},
        'items': [],
        'puzzle': {
            'question': (
                'На пьедестале надпись: "Назовите число, которое идет после девяти". '
                'Введите ответ цифрой или словом.'
            ),
            'answers': ['10', 'ten'],
            'reward': 'magic_gem',
        },
    },
    'trap_room': {
        'description': (
            'Комната с хитрой плиточной поломкой. На стене видна надпись: '
            '"Осторожно — ловушка".'
        ),
        'exits': {'west': 'entrance'},
        'items': ['rusty_key'],
        'puzzle': {
            'question': (
                'Система плит активна. Чтобы пройти, назовите слово "шаг" '
                'три раза подряд (введите "шаг шаг шаг")'
            ),
            'answers': ['шаг шаг шаг'],
            'reward': 'artifact',
        },
    },
    'library': {
        'description': (
            'Пыльная библиотека. На полках старые свитки. Где-то здесь может быть ключ '
            'от сокровищницы.'
        ),
        'exits': {'east': 'hall'},
        'items': ['ancient_scroll'],
        'puzzle': None,
    },
    'treasure_room': {
        'description': (
            'Комната с сокровищами, освещенная таинственным светом. '
            'Здесь спрятан главный клад.'
        ),
        'exits': {'south': 'hall'},
        'items': ['golden_crown', 'magic_gem'],
        'puzzle': {
            'question': 'На сундуке кодовый замок. Сколько будет 5 + 5?',
            'answers': ['10', 'десять'],
            'reward': 'treasure'},
    },
}

COMMANDS = {
    "go ": "перейти в направлении (north/south/east/west)",
    "look": "посмотреть на комнату",
    "take ": "поднять предмет",
    "use ": "использовать предмет",
    "inventory": "показать инвентарь",
    "solve": "решить загадку",
    "help": "помощь по командам",
    "quit/exit": "выйти из игры",
}
