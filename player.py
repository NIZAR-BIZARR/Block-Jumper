import pygame

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, player1):
        super().__init__()
        
        if player1:
            self.left_key = pygame.K_LEFT
            self.right_key = pygame.K_RIGHT
            self.up_key = pygame.K_UP
        else:
            self.left_key = pygame.K_a
            self.right_key = pygame.K_d
            self.up_key = pygame.K_w
        
        if player1:
            self.image = pygame.image.load("player.png").convert_alpha()
        else:
            self.image = pygame.image.load("fire_slime.png").convert_alpha()
            
        # sound effect:
        self.jump_sound = pygame.mixer.Sound("Jump.mp3")
        self.jump_sound.set_volume(0.5)
            
        
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.score = 0
        self.vx = 0
        self.vy = 0
        self.speed = 7
        self.gravity = 0.8
        self.jump_power = -20
        self.jump_buffer = 0 # to fix the "Jump buffering"
        
        self.on_ground = False
        
    def handle_event(self, event):
        
        if event.type == pygame.KEYDOWN:
            
            if event.key == self.left_key: # insted of pygame.K_LEFT we use this self to make it easier
                self.vx = -self.speed
            if event.key == self.right_key:
                self.vx = self.speed       
            if event.key == self.up_key: 
                self.jump_buffer = 6 # to remember the press
         
        if event.type == pygame.KEYUP:
            if event.key == self.left_key and self.vx < 0:
                self.vx = 0
            if event.key == self.right_key and self.vx > 0:
                self.vx = 0
                
                
                
    def update(self, blocks, framcount):

        self.vy += self.gravity
        
        self.rect.x += self.vx
        
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > 640:
            self.rect.right = 640
            
        self.rect.y += self.vy
        
        # To check if the player is touching the block:
        hit_blocks = pygame.sprite.spritecollide(self, blocks, False)

        # Player #
        if hit_blocks:
            # Only land on the block if the player is falling down vy>0
            # so he doesn't teleport if he hits it from bottom
            if self.vy > 0: 
                self.rect.bottom = hit_blocks[0].rect.top #player on block
                self.vy = hit_blocks[0].vy              # player match block speed  
                self.on_ground = True# allow to jump
        else:
            # If player is touching a block
            self.on_ground = False
        
        if self.jump_buffer > 0:
            self.jump_buffer -=1
            if self.on_ground:
                self.vy = self.jump_power
                self.on_ground = False
                self.jump_sound.play()
                self.jump_buffer = 0
                
        
        # counting time in minutes
        if framcount%60 == 0:
            self.score +=1
            

    def draw(self, screen):
        screen.blit(self.image, self.rect)
    
                    
    
    