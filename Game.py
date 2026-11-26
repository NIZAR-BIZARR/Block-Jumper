from block import *
from player import *
import random
import pygame
# window stuff
pygame.init() 
screen = pygame.display.set_mode((640, 640))
pygame.display.set_caption("King of the sky")
clock = pygame.time.Clock()
# score Font
score_font = pygame.font.Font(None, 40) # score font
# backgrounds
startpage = pygame.image.load("startup.png").convert()
background = pygame.image.load("background.png").convert() # make it draw faster
endpage = pygame.image.load("endpage.png").convert()
#sounds
gg_sound = pygame.mixer.Sound("gameover.mp3")

# create Player
player = Player(320, 100, player1=True) # Start the player near the top middle --> add the use_arrow = True/False
player2 = Player(320, 100, player1=False)# Start the player2 near the top middle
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
            pygame.quit()  #
            exit(0)      #quiot completley
        
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
            
        
    screen.blit(startpage,(0,0))
    pygame.display.flip()


# Back ground music.
pygame.mixer.music.load("BG.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1) # -1 makes it loop forever

#Main game loop:
running = True
framcount = 0
while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()  #
            exit(0)
            
            
       # if the time goes off spawn a block at y = -50
        if event.type == SPAWN_BLOCK_EVENT:
            blocks.add(Block(-50))
            
        # player controls    
        player.handle_event(event)
        player2.handle_event(event)
        
        # UPDATES:a
    framcount +=1
    blocks.update()
    player.update(blocks, framcount)
    player2.update(blocks, framcount)
         
    #Remove blocks that have fallen
    for block in blocks:
        if block.rect.top > 640:
            block.kill()
     
        
        # both players fall and lose  ## maybe add to update
    if player.rect.top > 640 and player2.rect.top > 640:
        print("Game Over!")
        running = False
       
        
    # draw background first  
    screen.blit(background, (0,0))
    
    # draw all blocks
    for block in blocks:
        block.draw(screen)
        
        # draw player last to he appear on top of block
    player.draw(screen)
    player2.draw(screen)
    
    score_text = score_font.render(f"Score: {player.score}", True, (0, 0, 0)) # to call the score counter
    score_rect = score_text.get_rect(topright=(620, 20))
    screen.blit(score_text, score_rect)
        
    pygame.display.flip()
    clock.tick(60) # 60 frames per sec
    
pygame.mixer.music.stop() # stop the BG music to play the death sound    
gg_sound.play() # death sound(out of the loop to not play 60fps)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.blit(endpage,(0,0))
    pygame.display.flip()
    
    
pygame.quit()
