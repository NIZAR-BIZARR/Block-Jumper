from block import *
from player import *
import pygame
# window stuff
pygame.init() 
screen = pygame.display.set_mode((640, 640))
pygame.display.set_caption("Block jumper")
clock = pygame.time.Clock()
# score Font
score_font = pygame.font.Font("Ka1.ttf", 20) 
# backgrounds
startpage = pygame.image.load("startpage.jpg").convert()
background = pygame.image.load("background.png").convert() # make it draw faster
endpage = pygame.image.load("endpage.png").convert()
#sounds
gg_sound = pygame.mixer.Sound("gameover.mp3")

# create Player
player = Player(320, 100, player1=True) # Start the player near the top middle --> add the use_arrow = True/False
player2 = Player(320, 100, player1=False)# Start the player2 near the top middle
blocks = pygame.sprite.Group()

# a statring block
start_block = Block(100) # height cordinates
start_block.rect.centerx = 320 # x cordinates
blocks.add(start_block) # add the start block to the rest of blocks

# Timer for spawning blocks
SPAWN_BLOCK_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(SPAWN_BLOCK_EVENT, 800) # spawn a block every 1.2 sec

# start screen buttons and text(options):

menu_font = pygame.font.Font("Ka1.ttf",50)

                            ## Invisible click zones To dettect click ## 
# button rectangles(width = 200, height = 60) and center them
start_rect = pygame.Rect(0,0,200,60) # creates a invisble box for the start button text
start_rect.center = (320,400) # x,y

quit_rect = pygame.Rect(0,0,200,60) # creates a invisble box for the quit button text
quit_rect.center= (320,520) # x,y

                            ## Visible button labels ##
# button labels centered in the buttons
start_text = menu_font.render("START", True, (255, 255, 255)) 
start_text_rect = start_text.get_rect(center=start_rect.center) # this helps the text move with the button

quit_text = menu_font.render("QUIT", True, (255, 255, 255))
quit_text_rect = quit_text.get_rect(center=quit_rect.center) # this helps the text move with the button

#Start screen loop:
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()  
            exit(0)      #quit completley
        
        
        # Check for a left mouse click (button 1). We use ht Invisible boxes here
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if start_rect.collidepoint(event.pos):
                running = False # Exits menu loop and starts the game
            if quit_rect.collidepoint(event.pos):
                pygame.quit()   # Closes the game completely
                exit(0)
            
     # draw startpage  
    screen.blit(startpage,(0,0))
    # draw START button
    screen.blit(start_text, start_text_rect)
    # draw QUIT button
    screen.blit(quit_text, quit_text_rect)
    
    pygame.display.flip()
    clock.tick(60)


# Background music.
pygame.mixer.music.load("BG.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1) # -1 makes it loop forever

scroll_y = 0 # tracks world shift
SCROLL_TRIGGER = 200 # player cant go above the screen height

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
        
        # UPDATES:
    framcount +=1
    blocks.update()
    player.update(blocks, framcount)
    player2.update(blocks, framcount)
    
    highest_top = min(player.rect.top, player2.rect.top)
    
    if highest_top < SCROLL_TRIGGER:
        diff = SCROLL_TRIGGER - highest_top
        scroll_y += diff
        player.rect.y += diff
        player2.rect.y += diff
        for block in blocks:
            block.rect.y += diff
         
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
