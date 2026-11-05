import pygame

class Player(pygame.sprite.Sprite):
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
            
            if event.key == pygame.K_LEFT:
                self.vx = -self.speed
            if event.key == pygame.K_RIGHT:
                self.vx = self.speed
            if event.key == pygame.K_UP:
                
                if self.on_ground:
                    self.vy = self.jump_power
                    self.on_ground = False
                
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT and self.vx < 0:
                self.vx = 0
            if event.key == pygame.K_RIGHT and self.vx > 0:
                self.vx = 0
                
      # FOR PLAYER 2
      
    def handle_event2(self, event):
        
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
                
                
    def update(self, blocks):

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
        
    def draw(self, screen):
        screen.blit(self.image, self.rect)
    
                    
    
    