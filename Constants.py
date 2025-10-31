# Game size
WIDTH = 350
HEIGHT = 300
FPS = 30

#Acceleration constants
GRAVITY = 1
FRICTION = 0.75


# y coordinates in the image bank
Y = {
#Bank 0
    'turtle':0,
    'crab':16,
    'fly':32,
    'red fire':48,
    'green fire':64,
    'slipice':80,
    'respawn':96,
    'coin':112,
    'water':128,
    'mario':144,
#Bank 1
    'frozen':0,
    'pow':16,
    'platform':32,
    'pipe':48,
    'brick':64}


# Different sprites for animations 
# name = {state:(range start, range end)} for 16x16 and 16x32 sprites with states
# name = (range start, range end) for 16x16  sprites without states

MARIO = {'move':range(0,6),'dead':range(6,9),'jump': range(9,10),'stop':range(10,12)}
TURTLE = {'move':range(0,4),'down':range(4,8),'turn':range(8,11)}
CRAB = {'move':range(0,3),'down':range(3,6),'enrage':range(6,9), 'turn':range(1,2)}
FLY = {'move':range(0,3),'down':range(3,5),'turn':range(1,2)}
REDFLAME = {'move':range(0,3),'down':range(3,8)}
GREENFLAME = {'move':range(0,3),'down':range(3,8)}
SLIPICE = {'move':range(0,5),'down':range(5,10),'freeze':range(10,14)}
RESPAWN = range(0,4)
COIN = {'move':range(0,6),'death':range(6,11)}
WATER = range(0,4)
FROZEN = range(0,3)
#Pipe doens't have one because both sprites have different dimensions
#Brick only have one sprite

#Turn animation speed (in frames)
TURN_SP = 45

#Max downed duration of enemies
MAX_DOWN = FPS * 8
# For color transparency (0 for images in bank 0, 1 for images in bank 1...)
COLKEY0 = 1
COLKEY1 = 0

#Mario starting coordinates
MARIO_X = 40
MARIO_Y = 200

#Mario speed limit
SPEED_M = 4.5

#Number of blocks of platforms that start at x=0 (will be doubled)
BLOCKS1 = (18,5,16)
#Number of blocks of the middle platform
BLOCKS2 = 26
#Block size
BLOCKX, BLOCKY = 8,8

#Size of the enemies
SIZE = 16

#Maximum number of enemies of a stage
MAX_ENEMIES = 6

#Score given by enemies
SCORE = 800

