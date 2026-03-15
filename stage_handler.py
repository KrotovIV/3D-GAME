import pygame
from settings import *
from menu_objects import *
from textures import parse_all_textures
from player import Player
from movement import Movement
from map import Map
import time

class Stage_Handler:
    def __init__(self, controller):
        self.game_stage = "menu"
        self.level_num = 1
        self.controller = controller
        self.coins = 0

        self.unlocked_textures = parse_all_textures()
        for i in self.unlocked_textures.keys():
            self.unlocked_textures[i] = False
        self.unlocked_textures["1"] = True
        self.unlocked_textures["2"] = True

    def handle_stage(self):
        if (self.game_stage == "menu"):
            self.handle_menu()
        if (self.game_stage == "game"):
            self.handle_level()
        if (self.game_stage == "settings"):
            self.handle_settings_menu()
        if (self.game_stage == "textures_menu"):
            self.handle_textures_menu()
        if (self.game_stage == "textures_changing_menu"):
            self.handle_texture_changing_menu()
        if (self.game_stage == "language_menu"):
            self.handle_language_menu()

    def handle_menu(self):
        play_button_width, play_button_height = 200, 100
        settings_button_width, settings_button_height = 200, 100
        place = (self.controller.screen.get_rect().center[0], 550)

        buttons = {
            "play": Button(*self.controller.screen.get_rect().center, 
                           play_button_width, play_button_height,
                           LABELS["menu"]["play_button"][LANGUAGE],
                           COLORS["WHITE"],
                           COLORS["RED"],
                           COLORS["BLACK"]
                           ),
            "settings": Button(*place, 
                           settings_button_width, settings_button_height,
                           LABELS["menu"]["settings_button"][LANGUAGE],
                           COLORS["WHITE"],
                           COLORS["RED"],
                            COLORS["BLACK"]
                           )
        }

        while True:
            events = pygame.event.get()

            self.controller.handle_quit(events)

            for button in buttons:
                buttons[button].unhover()

            # if play button hovered
            if collide_with_mouse(buttons["play"]):
                buttons["play"].hover()
                
                # if play button pressed
                if self.controller.left_mousebutton_pressed(events):
                    self.game_stage = "game"
                    return

            # if settings button hovered
            if collide_with_mouse(buttons["settings"]):
                buttons["settings"].hover()

                #if settings button pressed
                if self.controller.left_mousebutton_pressed(events):
                    self.game_stage = "settings"
                    return

            # drawing     
            self.controller.drawing.menu(buttons)

    def handle_settings_menu(self):
         global MUSIC_VOLUME, MUSIC_MAX_VOLUME
         volume_slider = Slider(350, 50, MUSIC_VOLUME / MUSIC_MAX_VOLUME, COLORS["RED"], COLORS["SKYBLUE"], COLORS["GREY"], 300, 20, 40)
         textures_button = Button(250, 200, 300, 100, LABELS["settings"]["textures_button"][LANGUAGE], COLORS["WHITE"], COLORS["RED"], COLORS["BLACK"])
         language_button = Button(250, 330, 300, 100, LABELS["settings"]["language_button"][LANGUAGE], COLORS["WHITE"], COLORS["RED"], COLORS["BLACK"])

         while True:
            events = pygame.event.get()

            self.controller.handle_quit(events)

            if (self.controller.returned(events)):
                self.game_stage = "menu"
                return

            textures_button.unhover()
            language_button.unhover()

            # if textures button hovered
            if collide_with_mouse(textures_button):
                textures_button.hover()

                #if textures button pressed
                if self.controller.left_mousebutton_pressed(events):
                    self.game_stage = "textures_menu"
                    return
            
            # if textures button hovered
            if collide_with_mouse(language_button):
                language_button.hover()

                #if textures button pressed
                if self.controller.left_mousebutton_pressed(events):
                    self.game_stage = "language_menu"
                    return

            if (collide_with_mouse(volume_slider)):
                if self.controller.left_mousebutton_pressed(events):
                    percent = volume_slider.calculate_value_percent(pygame.mouse.get_pos())
                    value = MUSIC_MAX_VOLUME * percent
                    self.controller.set_music_volume(value)
                    volume_slider.value = percent

            ui = {
                "volume_slider": volume_slider,
                "volume_label": (LABELS["settings"]["volume"][LANGUAGE], (100, 40)),
                "textures_button": textures_button, 
                "language_button": language_button
            }

            self.controller.drawing.settings_menu(ui)

    def handle_language_menu(self):
         global LANGUAGE
         russian_language_button = Button(250, 200, 300, 100, "Русский", COLORS["WHITE"], COLORS["RED"], COLORS["BLACK"])
         english_language_button = Button(600, 200, 300, 100, "English", COLORS["WHITE"], COLORS["RED"], COLORS["BLACK"])

         while True:
            events = pygame.event.get()
            
            self.controller.handle_quit(events)

            russian_language_button.unhover()
            english_language_button.unhover()

            if (self.controller.returned(events)):
                self.game_stage = "settings"
                return
            

            # if textures button hovered
            if collide_with_mouse(russian_language_button):
                russian_language_button.hover()

                #if textures button pressed
                if self.controller.left_mousebutton_pressed(events):
                    LANGUAGE = LANGUAGES["russian"]
                    self.game_stage = "settings"
                    return
            
             # if textures button hovered
            if collide_with_mouse(english_language_button):
                english_language_button.hover()

                #if textures button pressed
                if self.controller.left_mousebutton_pressed(events):
                    LANGUAGE = LANGUAGES["english"]
                    self.game_stage = "settings"
                    return
            
            ui = {
                "russian_language_button": russian_language_button,
                "english_language_button": english_language_button

            }

            self.controller.drawing.language_menu(ui)

    def handle_textures_menu(self):
        global TEXTURE_TO_BE_CHANGED
        selected_texture_1 = ImagedButton(250, 200, 300, 300, self.controller.drawing.textures["1"], False, "1")
        selected_texture_2 = ImagedButton(650, 200, 300, 300, self.controller.drawing.textures["2"], False, "2")

        while True:
            events = pygame.event.get()
            
            self.controller.handle_quit(events)

            if (self.controller.returned(events)):
                self.game_stage = "settings"
                return

            if collide_with_mouse(selected_texture_1):

                #if button pressed
                if self.controller.left_mousebutton_pressed(events):
                    TEXTURE_TO_BE_CHANGED = '1'
                    self.game_stage =  "textures_changing_menu"
                    return
            
            if collide_with_mouse(selected_texture_2):

                #if button pressed
                if self.controller.left_mousebutton_pressed(events):
                    TEXTURE_TO_BE_CHANGED = '2'
                    self.game_stage = "textures_changing_menu"
                    return

            ui = {
                "texture_1_button": selected_texture_1,
                "texture_2_button": selected_texture_2
            }

            self.controller.drawing.textures_menu(ui)

    def handle_texture_changing_menu(self):
        textures = parse_all_textures()
        coins = Button(150, 25, 300, 50, f"{LABELS["textures_changing_menu"]["coins"][LANGUAGE]}: {self.coins}", COLORS["YELLOW"], COLORS["YELLOW"], COLORS["BLACK"])
        texture_1 = ImagedButton(310, 500, 200, 200, textures["1"], not self.unlocked_textures["1"], "1")
        texture_2 = ImagedButton(310, 200, 200, 200, textures["2"], not self.unlocked_textures["2"], "2")
        texture_3 = ImagedButton(620, 200, 200, 200, textures["3"], not self.unlocked_textures["3"], "3")
        texture_4 = ImagedButton(930, 200, 200, 200, textures["4"], not self.unlocked_textures["4"], "4")

        # price tags
        for texture in [texture_1, texture_2, texture_3, texture_4]:
            if not self.unlocked_textures[texture.image_name]:
                texture.add_extra_rectangle(50, str(TEXTURE_PRICE_COINS), COLORS["YELLOW"], COLORS["BLACK"])


        while True:
            events = pygame.event.get()
            
            self.controller.handle_quit(events)

            if (self.controller.returned(events)):
                self.game_stage = "textures_menu"
                return

            if self.handle_imaged_button_collision(texture_1, events):
                return
            if self.handle_imaged_button_collision(texture_2, events):
                return
            if self.handle_imaged_button_collision(texture_3, events):
                return
            if self.handle_imaged_button_collision(texture_4, events):
                return

            ui = {
                "coins": coins,
                "texture_1_button": texture_1,
                "texture_2_button": texture_2,
                "texture_3_button": texture_3,
                "texture_4_button": texture_4
            }

            self.controller.drawing.texture_changing_menu(ui)
    
    def handle_imaged_button_collision(self, imaged_button, events):
        global TEXTURE_TO_BE_CHANGED

        if  not collide_with_mouse(imaged_button):
            return False
        
        if not self.controller.left_mousebutton_pressed(events):
            return False

        if imaged_button.is_locked:
            if (self.coins < TEXTURE_PRICE_COINS):
                return False
            self.coins -= TEXTURE_PRICE_COINS
            self.unlocked_textures[imaged_button.image_name] = True
            self.controller.drawing.textures[TEXTURE_TO_BE_CHANGED] = imaged_button.image
            TEXTURE_TO_BE_CHANGED = ''
            self.game_stage = "textures_menu"
            return True

        self.controller.drawing.textures[TEXTURE_TO_BE_CHANGED] = imaged_button.image
        TEXTURE_TO_BE_CHANGED = ''
        self.game_stage = "textures_menu"
        return True

    def handle_level(self):
        # labyrinth size increases every level
        current_labyrinth_width = LABYRINTH_START_WIDTH + 2 * self.level_num
        current_labyrinth_height = LABYRINTH_START_HEIGHT + 2 * self.level_num

        map = Map()

        world_map, player_pos = map.build_labyrinth((current_labyrinth_width, current_labyrinth_height))
        
        player = Player(player_pos)

        movement = Movement()
        
        clock = pygame.time.Clock()

        self.controller.drawing.level(self.level_num, LABELS["game"]["level_num_label"][LANGUAGE])
        pygame.display.flip()
        time.sleep(1)


        # game process
        running = True
        while running:
            events = pygame.event.get()

            self.controller.handle_quit(events)

            if (self.controller.returned(events)):
                self.game_stage = "menu"
                return

            # if player skipped level
            if (self.controller.level_skipped(events)):
                running = False
            
            # if player reached exit
            keys = self.controller.handle_player_movement()
            if not movement.move_player(player, world_map, keys):
                self.level_num += 1
                # coins accrual
                self.coins = min(self.coins + COINS_PER_LEVEl, COINS_MAX_VALUE)
                
                running = False

            
            self.controller.drawing.background(player.angle)
            self.controller.drawing.world(player.pos, player.angle, world_map)
            self.controller.drawing.fps(clock)
            self.controller.drawing.coins(self.coins, LABELS["game"]["coins"][LANGUAGE])

            pygame.display.flip()
            clock.tick(FPS)