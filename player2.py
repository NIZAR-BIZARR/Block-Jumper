import pygame

class Player2(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        self.image = pygame.image.load("player.png").convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        
        self.vx = 0
        self.vy = 0
        self.speed = 5
        self.gravity = 0.8
        self.jump_power = -20
        
        self.on_ground = False
        
    def handle_event(self, event):
        
        if event.type == pygame.KEYDOWN:
            
            if event.key == pygame.K_a:
                self.vx = -self.speed
            if event.key == pygame.K_d:
                self.vx = self.speed
            if event.key == pygame.K_w:
                
                if self.on_ground:
                    self.vy = self.jump_power
                    self.on_ground = False
                
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_a and self.vx < 0:
                self.vx = 0
            if event.key == pygame.K_d and self.vx > 0:
                self.vx = 0
                
    def update(self):
        
        self.vy += self.gravity
        
        self.rect.x += self.vx
        
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > 640:
            self.rect.right = 640
            
        self.rect.y += self.vy
        
    def draw(self, screen):
        screen.blit(self.image, self.rect)