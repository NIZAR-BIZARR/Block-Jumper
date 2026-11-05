from block import *
from player import *
import random
import pygame

pygame.init() 
screen = pygame.display.set_mode((640, 640))
pygame.display.set_caption("King of the sky")
clock = pygame.time.Clock()

background = pygame.image.load("background.png").convert() # make it draw faster

# create Player
player = Player(320, 100) # Start the player near the top middle
blocks = pygame.sprite.Group()

# a statring block
start_block = Block(100)
start_block.rect.centerx = 320
blocks.add(start_block) # add the start block to the rest of blocks

# Timer for spawning blocks
SPAWN_BLOCK_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(SPAWN_BLOCK_EVENT, 1200) # spawn a block every 1.2 sec


#Start screen loop:
running = True
while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit  #
            exit(0)      #quiot completley
        
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False





#Main game loop:
running = True
while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
       # if the time goes off spawn a block at y = -50
        if event.type == SPAWN_BLOCK_EVENT:
            blocks.add(Block(-50))
            
        # player controls    
        player.handle_event(event)
        
        # UPDATES:
    player.update()
    blocks.update()
        
    #Remove blocks that have fallen
    for block in blocks:
        if block.rect.top > 640:
            block.kill()
            
    # To check if the player is touching the block:
    hit_blocks = pygame.sprite.spritecollide(player, blocks, False)
    
    if hit_blocks:
         
        # Only land on the block if the player is falling down vy>0
        # so he doesn't teleport if he hits it from bottom
        if player.vy > 0: 
            player.rect.bottom = hit_blocks[0].rect.top #player on block
            player.vy = hit_blocks[0].vy              # player match block speed  
            player.on_ground = True                   # allow to jump

    else:
        # If player is touching a block
        player.on_ground = False
        
        # player fall and lose
    if player.rect.top > 640:
        print("Game Over!")
        running = False
        
    # draw background first  
    screen.blit(background, (0,0))
    
    # draw all blocks
    for block in blocks:
        block.draw(screen)
        
        # draw player last to he appear on top of block
    player.draw(screen)
        
    pygame.display.flip()
    clock.tick(80) # 80 frames per sec
    
pygame.quit()
