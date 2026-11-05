import pygame
import math
import random

class Block(pygame.sprite.Sprite):
    
    def __init__(self, y):
        
        super().__init__()
        
        self.image = pygame.image.load("block.png")
        self.rect = self.image.get_rect()
        
        block_columns = [0, 64, 128, 192, 256, 320, 384, 448, 512, 576]
        
        self.rect.x = random.choice(block_columns)
        self.rect.y = y
        
        self.vy = 2
    
    def update(self):
        
        self.rect.y += self.vy # to bring it down
        
    def draw(self, screen):
        screen.blit(self.image, self.rect)
        
        