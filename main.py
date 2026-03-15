from settings import *
from drawing import Drawing
from controller import Controller
from stage_handler import Stage_Handler
from tools import log
import pygame


if __name__ == "__main__":
    try:
        pygame.init()

        screen = pygame.display.set_mode((WIDTH, HEIGHT))

        drawing = Drawing(screen)

        controller = Controller(drawing, screen)

        controller.set_background_music()

        stage_handler = Stage_Handler(controller)

        while True:
            stage_handler.handle_stage()

            events = pygame.event.get()
            controller.handle_quit(events)
            
    except Exception as exception:
        log(exception)