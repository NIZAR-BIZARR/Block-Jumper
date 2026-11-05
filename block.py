import pygame
import math
import random

class Block(pygame.sprite.Sprite):
    
    def __init__(self, x, y):
        
        self.image = pygame.image.load("block.png")
        self.rect = self.image.get_rect()
        
        block_x = [0,64,128,192,256]
        #block_x = [for _ in range(9):]
        
        self.rect.midbottom = (random.choice(block_x),0)
        
        self.vy = 2
        self.vx = 0
       
    def handle_event(self):
        
        self.y += self.vy # to bring it down
        
    
    
        
    
    def draw(self):
        screen.blit(self.image,(0,0))
        