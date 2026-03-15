import math
import pygame

# game settings
WIDTH = 1200
HEIGHT = 800
HALF_WIDTH = WIDTH // 2
HALF_HEIGHT = HEIGHT // 2
FPS = 60
TILE = 100
FPS_POS = (WIDTH - 65, 5)
COINS_POS = (0, 5)
COINS_MAX_VALUE = 10000
COINS_PER_LEVEl = 10
TEXTURE_PRICE_COINS = 200

# logging
LOG_FILE_PATH = 'log/'

# labyrinth settings
STRAIGHT_PATH_COEFF = 3
PLAYER_TO_EXIT_LENGTH = 15
LABYRINTH_START_WIDTH = 20
LABYRINTH_START_HEIGHT = 20

# texture settings
TEXTURE_WIDTH = 100
TEXTURE_HEIGHT = 100
TEXTURE_SCALE = TEXTURE_WIDTH // TILE

# ray casting settings
FOV = math.pi / 3
HALF_FOV = FOV / 2
NUM_RAYS = 300
DELTA_ANGLE = FOV / NUM_RAYS
DIST = NUM_RAYS / (2 * math.tan(HALF_FOV))
PTOJ_COEFF = 3 * DIST * TILE
SCALE = WIDTH // NUM_RAYS
POOL_SIZE = 5
TIME_TO_RETURN_FALSE = 5
TIMER_SECONDS = 0

# player settings
PLAYER_BASE_SPEED = 3
PLAYER_BASE_TURN_SPEED = 0.025

PLAYER_SPEED_MOD = 2
PLAYER_TURN_SPEED_MOD = 2

# keys
RUN_KEY = pygame.K_LSHIFT
GO_FORWARD_KEY = pygame.K_w
GO_BACK_KEY = pygame.K_s
GO_LEFT_KEY = pygame.K_a
GO_RIGHT_KEY = pygame.K_d
TURN_LEFT_KEY = pygame.K_LEFT
TURN_RIGHT_KEY = pygame.K_RIGHT
SKIP_LEVEL_KEY = pygame.K_c

#music
MUSIC_VOLUME = 0.05
MUSIC_MAX_VOLUME = 0.1
MUSIC_LOOPS = 999999
BG_MUSIC = 'sounds/bg-music.mp3'

# colors
COLORS = {
    "BLACK": (0, 0, 0),
    "WHITE": (255, 255, 255),
    "RED": (220, 0, 0),
    "GREEN": (0, 80, 0),
    "BLUE": (0, 0, 220),
    "DARKGREY": (110, 110, 110),
    "PURPLE": (120, 0, 120),
    "SKYBLUE": (0, 186, 255),
    "YELLOW": (220, 220, 0),
    "SANDY": (244, 164, 96),
    "GREY": (220, 220, 220)
}

# textures
ALL_TEXTURES = {}
TEXTURE_TO_BE_CHANGED = ''

# languages
LANGUAGE = 'eng'
LANGUAGES = {
    "russian": "ru",
    "english": "eng"
}

LABELS = {
    "menu": {
        "play_button": {
            "eng": "Play",
            "ru": "Играть"
        },
        "settings_button": {
            "eng": "Settings",
            "ru": "Настройки"
        } 
    },
    "game": {
        "level_num_label": {
            "eng": "level",
            "ru": "Уровень"
        },
        "coins": {
            "eng": "COINS",
            "ru": "Монеты"
        }
    },
    "settings": {
        "volume": {
            "eng": "Volume:",
            "ru": "Громкость:"
        },
        "textures_button": {
            "eng": "Textures",
            "ru": "Текстуры"
        },
        "language_button": {
            "eng": "Language",
            "ru": "Язык"
        }
    },
    "textures_menu": [],
    "textures_changing_menu": {
        "coins": {
            "eng": "COINS",
            "ru": "Монеты"
        }
    },
    "language_menu": []
}