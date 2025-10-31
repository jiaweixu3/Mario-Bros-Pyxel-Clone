import pyxel
import random
import Constants
import Mario
import Platform
import Block
import Enemies

class Board:
    '''
    The Board class controls the game. It creates various game objects and manages the main logic during a stage.

    Attributes:
        - stage: Current stage number.
        - platforms: List of normal platforms.
        - pow: Pow block object.
        - brick: Brick floor object.
        - mario: Mario object.
        - lives: Number of lives remaining.
        - score: Total score of this game
        - spawn_timer: Timer to limit enemy spawning.
        - enemies: List of all enemies of a stage.
        - active_enemies: List of currently active enemies.
        - pipes: List of pipes.

    Methods:
        - create_objects: Creates normal platforms, pow block, bricks, and pipes for the stage.
        - create_enemies: Creates enemies based on the current stage.
        - check_collisions: Checks collisions between different game objects.
        - teleport: Teleports the enemy object to the other side of the pipe.
        - spawn: Spawns enemies at a specific location.
        - draw: Draws the game objects on the screen.
        - update: Updates the game state, including player and enemy movement.
        - new_stage: Advances to the next stage and creates new enemies.
    '''
    def __init__(self):
        '''Init method of the class'''
        pyxel.init(Constants.WIDTH,Constants.HEIGHT, title ='Mario Bros', fps=Constants.FPS)
        pyxel.load('characters.pyxres')
        self.stage = 0
        self.platforms = []
        self.pow = None
        self.brick = None
        self.mario = Mario.Mario(Constants.MARIO_X,Constants.MARIO_Y)
        self.lives = 3
        self.score = 0
        self.spawn_timer = Constants.FPS*2
        self.enemies = []
        self.active_enemies = []
        self.pipes = []

    def create_objects(self):
        '''Create normal platforms, pow block, bricks, and pipes'''
        #Create normal platforms
        for i in range(len(Constants.BLOCKS1)):
            offset = 0      #offset for the middle platform
            if i == 1:
                offset = 8
            self.platforms.append(Platform.Platform(-Constants.BLOCKX, ((i+1)*Constants.HEIGHT/5) + 16 + offset,Constants.BLOCKS1[i]))
            self.platforms.append(Platform.Platform(Constants.WIDTH - ((Constants.BLOCKS1[i] -1) * Constants.BLOCKX), ((i+1)*Constants.HEIGHT/5) + 16 + offset,Constants.BLOCKS1[i]))
        self.platforms.append(Platform.Platform(Constants.WIDTH//5 - 3, 2*Constants.HEIGHT/5 + 16,Constants.BLOCKS2))
        #Create pow
        self.pow = Block.Pow(int(Constants.WIDTH/2 - 8),int(self.platforms[5].y))
        #Create bricks
        self.brick = Block.Brick(int(4.05*Constants.HEIGHT/5))
        #Create pipes   [[reversed(top,bottom)],[not reversed(top,bottom)]]
        pos = ('top','bottom')
        reverse = (True,False)
        for i in range(len(reverse)):
            aux = []
            for j in range(len(pos)):
                aux.append(Block.Pipe(pos[j],reverse[i]))
            self.pipes.append(aux)

    def create_enemies(self):
        '''Create enemies based on the stage and store them in the enemies list'''
        dir = ('left','right')
        if self.stage < 3:
            for _ in range(random.randint(1,Constants.MAX_ENEMIES)):
                self.enemies.append(Enemies.Turtle(0, 0, dir[random.randrange(0,2)]))
        elif self.stage < 5:
            aux = random.randint(1,Constants.MAX_ENEMIES)
            for _ in range(aux):
                self.enemies.append(Enemies.Turtle(0, 0, dir[random.randrange(0,2)]))
            if aux != Constants.MAX_ENEMIES:
                for _ in range(Constants.MAX_ENEMIES-aux):
                    self.enemies.append(Enemies.Crab(0, 0, dir[random.randrange(0,2)]))
        elif self.stage < 6:
            aux = random.randint(1,Constants.MAX_ENEMIES)
            aux2 = random.randint(1,Constants.MAX_ENEMIES)
            while aux + aux2 >= 6:
                aux = random.randint(1,Constants.MAX_ENEMIES)
                aux2 = random.randint(1,Constants.MAX_ENEMIES)
            for _ in range(aux):
                self.enemies.append(Enemies.Turtle(0, 0, dir[random.randrange(0,2)]))
            for _ in range(aux2):
                self.enemies.append(Enemies.Crab(0, 0, dir[random.randrange(0,2)]))
            for _ in range(Constants.MAX_ENEMIES - aux - aux2):
                self.enemies.append(Enemies.Fly(0, 0, dir[random.randrange(0,2)]))


    def check_collisions(self):
        '''Check collisions between different objects'''
        if not self.mario.dead:
            #Between mario and platforms
                #The platforms
            self.mario.grounded = False
            active = get_active_platforms(self.platforms,self.mario)
            for platform in active:
                above = self.mario.bottom <= platform.y
                if above and self.mario.bottom - self.mario.v_vel >= platform.y:
                    self.mario.y = int(platform.y - self.mario.height)
                    self.mario.grounded = True
                #Mario hit platform block
                if not above and self.mario.y + self.mario.height/2 - self.mario.v_vel <= platform.y and self.mario.v_vel > 0:
                    for block in platform.blocks:
                        if self.mario.right >= block.x and self.mario.x <= block.x + block.width - 4:
                            block.bend_self()
                            self.mario.y = int(block.y + block.height/2)
                            if self.mario.v_vel > 0:
                                self.mario.v_vel = 0
                            #Check if enemy is above block
                            for enemy in self.active_enemies:
                                if abs(enemy.bottom - block.y) <= block.height and enemy.x <= block.x + block.width and enemy.right >= block.x:
                                    if enemy.immune_timer == 0:
                                        enemy.hit()
                #The ground
            if self.mario.y >= self.brick.y - self.mario.height:
                self.mario.y = self.brick.y - self.mario.height
                self.mario.grounded = True
                #Pow block
            if self.pow.usable:
                above_pow = self.mario.bottom <= self.pow.y
                mario_pow_eq_x = self.mario.right >= self.pow.x and self.mario.x <= self.pow.x + self.pow.width
                if above_pow and self.mario.bottom - self.mario.v_vel >= self.pow.y and mario_pow_eq_x:
                    self.mario.y = int(self.pow.y - self.mario.height)
                    self.mario.grounded = True
                if not above_pow and self.mario.y + self.mario.height/2 - self.mario.v_vel <= self.pow.y and self.mario.v_vel > 0 and mario_pow_eq_x:
                    #pow blow up 
                    self.pow.blow()
                    for enemy in self.active_enemies:
                        if enemy.grounded:
                            enemy.hit()
                    if self.mario.v_vel > 0:
                        self.mario.v_vel = 0

        #Enemies
        for enemy in self.active_enemies:
            if enemy.kicked:
                continue
            #Between enemies and mario
            if not self.mario.dead:
                if (self.mario.right > enemy.x and self.mario.x < enemy.right
                    and self.mario.y + self.mario.height/2 >= enemy.y and self.mario.y <= enemy.y + enemy.height/2):
                    if enemy.downed:
                        if self.mario.right > enemy.x and self.mario.x > enemy.x:
                            enemy.kick('left')
                            self.score += Constants.SCORE
                        else:
                            enemy.kick('right')
                            self.score += Constants.SCORE
                    else:
                        self.mario.died()
                        self.lives -= 1
            #Enemy and platforms
            #The ground
            enemy.grounded = False
            if enemy.y >= self.brick.y - Constants.SIZE:
                enemy.y = self.brick.y - Constants.SIZE
                enemy.grounded = True
                if isinstance(enemy,Enemies.Fly):
                    enemy.reset_fly()
            # The platforms
            active = get_active_platforms(self.platforms, enemy)
            for platform in active:
                above = enemy.bottom <= platform.y
                if above and enemy.bottom - enemy.v_vel >= platform.y:
                    enemy.y = int(platform.y - Constants.SIZE)
                    enemy.grounded = True
                    enemy.v_vel = 0
                    if isinstance(enemy,Enemies.Fly):
                        if enemy.jump_timer <= 0:
                            enemy.reset_fly()
            # The pipes
            if enemy.direction == 'right':
                pipe = self.pipes[0][1]
                if ((pipe.y < enemy.bottom and pipe.y + pipe.height > enemy.y) and 
                    (pipe.x + pipe.width >= enemy.x and pipe.x <= enemy.right)):
                    self.teleport(enemy)
            else:
                pipe = self.pipes[1][1]
                if ((pipe.y < enemy.bottom and pipe.y + pipe.height > enemy.y) and 
                    (pipe.x + pipe.width >= enemy.x and pipe.x <= enemy.right)): 
                    self.teleport(enemy)         
            
        # Between enemies (Really bugged)
        for i in range(len(self.active_enemies)):
            if self.active_enemies[i].kicked:
                continue
            for j in range(len(self.active_enemies)):
                if i >= j:
                    continue
                if self.active_enemies[j].kicked:
                    continue
                enemy1 = self.active_enemies[i]
                enemy2 = self.active_enemies[j]
                if ((enemy1.bottom >= enemy2.y and enemy1.y <= enemy2.bottom) 
                        or (enemy2.bottom <= enemy1.y and enemy2.y >= enemy1.bottom)):  #Same y
                    if enemy1.direction == enemy2.direction:
                        if enemy1.direction == 'left':
                            if enemy1.right > enemy2.x and enemy1.x < enemy2.right:   #enemy 2 on the right of enemy 1
                                enemy2.change_direction()
                            elif enemy2.right > enemy1.x and enemy2.x < enemy1.right:
                                enemy1.change_direction()
                        else:
                            if enemy1.right > enemy2.x and enemy1.x < enemy2.right:
                                enemy1.change_direction()
                            elif enemy2.right > enemy1.x and enemy2.x < enemy1.right:
                                enemy2.change_direction()
                    else:
                        if abs(enemy1.right - enemy2.x) > Constants.SIZE and abs(enemy1.x - enemy2.right) < Constants.SIZE:
                            enemy1.change_direction()
                            enemy2.change_direction()


    def teleport(self, enemy: Enemy):
        '''Teleports the enemy object to the top pipes, depending on it's direction
            :param enemy: The enemy object to be teleported
        '''
        if enemy.direction == 'left':
            enemy.direcion = 'right'
        else:
            enemy.direction = 'left'
        if enemy.direction == 'left':
            enemy.x = int(self.pipes[0][0].x)
            enemy.y = int(self.pipes[0][0].y)
            enemy.v_vel = 0
        else:
            enemy.x = int(self.pipes[1][0].x + self.pipes[1][0].width/2)
            enemy.y = int(self.pipes[1][0].y)
            enemy.v_vel = 0

    def spawn(self):
        '''Spawns a new enemy from the enemies list'''
        self.active_enemies.append(self.enemies[0])
        self.teleport(self.enemies[0])
        del(self.enemies[0])
        

    def draw(self):
        '''Draws the game objects'''
        pyxel.cls(1)
        if self.lives > 0:
            pyxel.pal()                      #resets the palette of colors (see enraged enemies draw method)
            pyxel.text(Constants.WIDTH/2 - 15, 3*Constants.HEIGHT/5, f'stage {self.stage}', 7)
            pyxel.text(20, 10, f'Lives: {self.lives}', 15)
            pyxel.text(60, 10, f'Score: {self.score}',11)
            for platform in self.platforms:
                platform.draw()
            self.pow.draw()
            for pipes in self.pipes:
                for pipe in pipes:
                    pipe.draw() 
            self.brick.draw()
            self.mario.draw()
            for enemy in self.active_enemies:
                enemy.draw()
        else:
            pyxel.cls(1)
            pyxel.text(Constants.WIDTH/3, 3*Constants.HEIGHT/5, 'Game Over! Please restart the program', 7)
            pyxel.text(Constants.WIDTH/3, 3*Constants.HEIGHT/5 + 10, f'Your score was {self.score} in stage {self.stage}', 7)
            for platform in self.platforms:
                platform.draw()
            self.pow.draw()
            for pipes in self.pipes:
                for pipe in pipes:
                    pipe.draw() 
            self.brick.draw()
            
            

    def update(self):
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()
        else:
            if self.lives > 0:
                self.new_stage()
                if len(self.enemies) != 0:
                    self.spawn_timer -= 1
                    if pyxel.frame_count % random.randint(1,100) == 0 and self.spawn_timer <= 0:
                        self.spawn()
                        self.spawn_timer = Constants.FPS * 4
                self.mario.move()
                aux = []
                for enemy in self.active_enemies:
                    enemy.move()
                #In order to check alive enemies
                    if enemy.alive:
                        aux.append(enemy)
                self.active_enemies = aux
                self.check_collisions()

    def new_stage(self):
        if len(self.active_enemies) == 0 and len(self.enemies) == 0:
            self.mario.x,self.mario.y = Constants.MARIO_X, Constants.MARIO_Y
            self.stage += 1
            self.create_enemies()


def get_active_platforms(plats:list[object],obj:object):
    act = []
    for plat in plats:
        if obj.x <= plat.x + plat.width - 4 and obj.x + (obj.width/2) >= plat.x:
            act.append(plat)
    return act
