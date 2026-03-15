from functools import singledispatch
import pygame

class Slider:
    def __init__(self, left_top_x, left_top_y, value, slider_color, active_line_color, nonactive_line_color, line_width, line_height, slider_size):
        '''
        0 <= value <= 1
        '''
        self._left_top_x = left_top_x
        self._left_top_y = left_top_y
        self._value = value
        self._slider_color = slider_color
        self._active_line_color = active_line_color
        self._nonactive_line_color = nonactive_line_color
        self.line_height = line_height
        self.line_width = line_width
        self.slider_size = slider_size

    @property
    def x(self):
        return self._left_top_x
    
    @property
    def y(self):
        return self._left_top_y

    @property
    def value(self):
        return self._value

    @property    
    def color(self):
        return self._slider_color
    
    @property
    def active_line_color(self):
        return self._active_line_color
    
    @property
    def nonactive_line_color(self):
        return self._nonactive_line_color

    @x.setter
    def x(self, x):
        self.left_top_x = x

    @y.setter
    def y(self, y):
        self._y = y
    
    @value.setter
    def value(self, value):
        self._value = value
    
    @color.setter
    def color(self, color):
        self._slider_color = color
    
    @active_line_color.setter
    def active_line_color(self, active_line_color):
        self._active_line_color = active_line_color
    
    @nonactive_line_color.setter
    def nonactive_line_color(self, nonactive_line_color):
        self._nonactive_line_color = nonactive_line_color

    def get_active_line_width(self):
        return self.line_width * self.value
    
    def get_nonactive_line_width(self):
        return self.line_width - self.get_active_line_width()
    
    def get_active_line_place(self):
        return (self._left_top_x + self.get_active_line_width() / 2, 
                self._left_top_y + self.line_height / 2)
    
    def get_nonactive_line_place(self):
        return (self._left_top_x + self.get_active_line_width() + self.get_nonactive_line_width() / 2,
                self._left_top_y + self.line_height / 2)
    
    def get_active_line_rect(self):
        return pygame.Rect(*self.get_active_line_place(), 0, 0).inflate(self.get_active_line_width(), self.line_height)
    
    def get_nonactive_line_rect(self):
        return pygame.Rect(*self.get_nonactive_line_place(), 0, 0).inflate(self.get_nonactive_line_width(), self.line_height)
    
    def get_slider_rect(self):
        return pygame.rect.Rect((
            self.get_active_line_rect().x + self.get_active_line_width() - 0.5 * self.slider_size,
            self.get_active_line_rect().y - 0.5 * (self.slider_size - self.line_height),
            self.slider_size,
            self.slider_size
            ))
    
    def collide_with_mouse(self, mouse_pos):
        return self.get_active_line_rect().collidepoint(mouse_pos) \
              or self.get_nonactive_line_rect().collidepoint(mouse_pos) \
              or self.get_slider_rect().collidepoint(mouse_pos)

    def calculate_value_percent(self, mouse_pos):
        return (mouse_pos[0] - self._left_top_x) / self.line_width

class Button:
    def __init__(self, mid_x, mid_y, width, height, text, unhovered_color, hovered_color, text_color):
        self.mid_x = mid_x
        self.mid_y = mid_y
        self.width = width
        self.height = height
        self.text = text
        self.color = unhovered_color
        self.unhovered_color = unhovered_color
        self.hovered_color = hovered_color
        self.hovered = False
        self.text_color = text_color
    
    def hover(self):
        self.color = self.hovered_color
        self.hovered = True

    def unhover(self):
        self.color = self.unhovered_color
        self.hovered = False

    def get_rect(self):
        return pygame.rect.Rect(self.mid_x, self.mid_y, 0, 0).inflate(self.width, self.height)

    def collide_with_mouse(self, mouse_pos):
        return self.get_rect().collidepoint(mouse_pos)

class ImagedButton(Button):
    def __init__(self, mid_x, mid_y, width, height, image, is_locked, image_name):
        self.mid_x = mid_x
        self.mid_y = mid_y
        self.width = width
        self.height = height
        self.image = pygame.transform.scale(image, (width, height))
        self.extra_rectangle = None
        self.extra_rectangle_width = 0
        self.extra_rectangle_height = 0
        self.is_locked = is_locked
        self.image_name = image_name

    def get_image_rect(self):
        rect = self.image.get_rect()
        top = self.mid_y - 0.5 * self.height
        rect.center = (self.mid_x, top + self.height * 4 / 10)
        return rect

    def add_extra_rectangle(self, height, text, color, text_color):
        self.extra_rectangle = Button(self.mid_x, self.mid_y + self.height / 2, self.width, height, text, color, color, text_color)
    
    def extra_rectangle_added(self):
        return self.extra_rectangle is not None
    
    def get_extra_rectangle(self):
        return self.extra_rectangle

@singledispatch
def collide_with_mouse(obj):
    raise Exception("trying to collide an unknown object type with mouse")

@collide_with_mouse.register(pygame.rect.Rect)
def _(obj):
    return obj.collidepoint(pygame.mouse.get_pos())

@collide_with_mouse.register(Slider)
def _(obj):
    return obj.collide_with_mouse(pygame.mouse.get_pos())

@collide_with_mouse.register(Button)
def _(obf):
    return obf.collide_with_mouse(pygame.mouse.get_pos())