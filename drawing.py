from settings import *
from ray_casting import ray_casting
from textures import parse_textures
from menu_objects import *
import pygame

class Drawing:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 36, bold=True)
        self.font2 = pygame.font.SysFont("bell", 136, bold=True)
        self.textures = parse_textures()

    def background(self, angle):
        # sky
        sky_offset = -5 * math.degrees(angle) % WIDTH
        self.screen.blit(self.textures["S"], (sky_offset, 0))
        self.screen.blit(self.textures["S"], (sky_offset - WIDTH, 0))
        self.screen.blit(self.textures["S"], (sky_offset + WIDTH, 0))

        # ground
        pygame.draw.rect(
            self.screen, COLORS["DARKGREY"], (0, HALF_HEIGHT, WIDTH, HALF_HEIGHT)
        )

    def world(self, player_pos, player_angle, world_map):
        ray_casting(
            self.screen,
            player_pos,
            player_angle,
            self.textures,
            world_map,
        )

    def fps(self, clock):
        display_fps = str(int(clock.get_fps()))
        render = self.font.render(display_fps, False, COLORS["RED"])
        self.screen.blit(render, FPS_POS)

    def coins(self, coins_num, label):
        display = f"{label}: {coins_num}"
        render = self.font.render(display, False, COLORS["BLACK"])
        self.screen.blit(render, COINS_POS)

    def level(self, level, label):
        self.screen.fill(COLORS["GREY"])
        display_level = f"{label} " + str(level)
        render = self.font2.render(display_level, False, COLORS["GREEN"])
        place = render.get_rect(center=(HALF_WIDTH, HALF_HEIGHT))
        self.screen.blit(render, place)

    def menu(self, buttons):
        # background
        self.screen.fill(COLORS["GREEN"])

        # label
        display = "LABYRINTH"
        render = self.font2.render(display, False, COLORS["YELLOW"])
        place = render.get_rect(center=(HALF_WIDTH, HALF_HEIGHT // 3))
        self.screen.blit(render, place)

        # buttons
        for button in buttons:
            self.draw_button(buttons[button])

        # drawing all
        pygame.display.flip()

    def settings_menu(self, ui):
         # background
        self.screen.fill(COLORS["GREEN"])

        # volume slider
        self.draw_slider(ui["volume_slider"])

        # volume label
        display = ui["volume_label"][0]
        render = self.font.render(display, False, COLORS["BLACK"])
        place = ui["volume_label"][1]
        self.screen.blit(render, place)

        # textures button
        self.draw_button(ui["textures_button"])

        # language button
        self.draw_button(ui["language_button"])

        # drawing all
        pygame.display.flip()

    def language_menu(self, ui):
        self.screen.fill(COLORS["GREEN"])

        for button in ui:
            self.draw_button(ui[button])

        pygame.display.flip()

    def textures_menu(self, ui):
        self.screen.fill(COLORS["GREEN"])

        self.draw_imaged_button(ui["texture_1_button"])
        self.draw_imaged_button(ui["texture_2_button"])

        pygame.display.flip()

    def texture_changing_menu(self, ui):
        self.screen.fill(COLORS["GREEN"])

        for button in ui:
            if (isinstance(ui[button], ImagedButton)):
                self.draw_imaged_button(ui[button])
            elif (isinstance(ui[button], Button)):
                self.draw_button(ui[button])

        pygame.display.flip()

    def draw_imaged_button(self, imaged_button):
        image_rect = imaged_button.get_image_rect()
        self.screen.blit(imaged_button.image, image_rect)

        if (imaged_button.is_locked):
            pygame.draw.rect(self.screen, COLORS["BLACK"], image_rect, 0)

        if (imaged_button.extra_rectangle_added()):
            button = imaged_button.get_extra_rectangle()
            self.draw_button(button)

    def draw_slider(self, slider):
        pygame.draw.rect(self.screen, slider.active_line_color, slider.get_active_line_rect())
        pygame.draw.rect(self.screen, slider.nonactive_line_color, slider.get_nonactive_line_rect())
        pygame.draw.rect(self.screen, slider.color, slider.get_slider_rect())

    def draw_button(self, button):
        rect = button.get_rect()
        pygame.draw.rect(self.screen, button.color, rect)
        render = self.font.render(button.text , False, button.text_color)
        place = render.get_rect(center=rect.center)
        self.screen.blit(render, place)



    
