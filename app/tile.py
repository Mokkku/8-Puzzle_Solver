import pygame

class Tile(pygame.sprite.Sprite):
    SLIDE_TIME = 200
    def __init__(self, x, y, size, text, font, colour = (70, 130, 180)):
        super().__init__()
        self.image = pygame.Surface((size, size))
        self.image.fill(colour)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.text = text
        self.font = font
        self.size = size
        self.render_text()
        self.target = None

    def slide_to(self, target):
        self.start = pygame.math.Vector2(self.rect.topleft)
        self.target = pygame.math.Vector2(target)
        self.start_time = pygame.time.get_ticks()

    def render_text(self):
        text_surface = self.font.render(str(self.text), True, (200, 200, 200))
        self.image.blit(text_surface, text_surface.get_rect(center=(self.size // 2, self.size // 2)))

    def update(self):
        if self.target is None:
            return
        t = min((pygame.time.get_ticks() - self.start_time) / self.SLIDE_TIME, 1)
        self.rect.topleft = self.start.lerp(self.target, t)
        if t == 1:
            self.target = None

