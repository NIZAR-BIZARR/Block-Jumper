from block import *
import pygame

pygame.init() 
screen = pygame.display.set_mode((640, 640))
blue = (0,255,0)

block = Block(0,0)
block.draw(screen)

screen.fill(blue)
pygame.display.flip()