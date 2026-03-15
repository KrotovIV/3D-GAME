from settings import *
import pygame

class Controller:
    def __init__(self, drawing, screen):
        self.drawing = drawing    
        self.screen = screen
    
    def handle_quit(self, events):
        for event in events:
                if event.type == pygame.QUIT:
                    exit()
    
    def returned(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                keys = pygame.key.get_pressed()
                if keys[pygame.K_ESCAPE]:
                    return True
        return False
    
    def level_skipped(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                keys = pygame.key.get_pressed()
                if keys[SKIP_LEVEL_KEY]:
                    return True
        return False
    
    def left_mousebutton_pressed(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    return True
        return False
    
    def handle_player_movement(self):
        keys = pygame.key.get_pressed()
        response = {
            "GO_FORWARD_KEY_PRESSED": keys[GO_FORWARD_KEY],
            "GO_BACK_KEY_PRESSED": keys[GO_BACK_KEY],
            "GO_LEFT_KEY_PRESSED": keys[GO_LEFT_KEY],
            "GO_RIGHT_KEY_PRESSED": keys[GO_RIGHT_KEY],
            "TURN_LEFT_KEY_PRESSED": keys[TURN_LEFT_KEY],
            "TURN_RIGHT_KEY_PRESSED": keys[TURN_RIGHT_KEY],
            "RUN_KEY_PRESSED": keys[RUN_KEY]
        }
        return response

    def set_background_music(self):
        pygame.mixer.music.load(BG_MUSIC)
        pygame.mixer.music.set_volume(MUSIC_VOLUME)
        pygame.mixer.music.play(loops=MUSIC_LOOPS)

    def set_music_volume(self, volume):
        MUSIC_VOLUME = volume
        pygame.mixer.music.set_volume(MUSIC_VOLUME)