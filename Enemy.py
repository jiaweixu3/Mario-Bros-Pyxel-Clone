'''Created by Jiawei Xu in dic 2023'''
import pyxel
import Constants
class Enemy:
    '''Class for all the enemies
    Attrbutes:
        - name: Name of the enemy.
        - x: X-coordinate of the enemy.
        - y: Y-coordinate of the enemy.
        - h_vel: Horizontal velocity of the enemy.
        - v_vel: Vertical velocity of the enemy.
        - direction: Direction the enemy is facing.
        - grounded: Flag indicating if the enemy is on the ground.
        - downed: Flag indicating if the enemy is downed.
        - kicked: Flag indicating if the enemy is kicked.
        - alive: Flag indicating if the enemy is alive.
        - rage: Rage level of the enemy.
        - change: Flag indicating if the enemy is changing direction.
        - down_timer: Timer for downed state.
        - kicked_timer: Timer for kicked state.
        - change_timer: Timer for direction change state.
        - move_timer: Timer for movement animation.
        - immune_timer: Timer for immunity after being hit.

    Read-Only Attributes:
        - height: Height of the enemy.
        - width: Width of the enemy.
        - bottom: Bottom (y) coordinate of the sprite.
        - right: Right (x) coordinate of the sprite.

    Methods:
        - __init__: Initializes the enemy object.
        - change_direction: Changes the direction of the enemy.
        - hit: Handles logic when the enemy is hit.
        - kick: Handles logic when the enemy is kicked.
    '''

    def __init__(self, name: str, x: int, y: int,direction:str, h_vel: int, v_vel: int, ):
        '''init method for the class Enemy
        :param name: string type, the name of the enemy
        :param x: int type, x initial position of the enemy
        :param y: int type, y initial position of the enemy
        :param h_vel: int type, horizontal velocity of the enemy
        :param v_vel: int type, vertical velocity of the enemy
        '''
        self.x = x  # x-coordinate
        self.y = y  # y-coordinate
        self.direction = direction  # Current direction (left or right)

        # we define these as protected attributes since we need to use them
        # in the child classes
        self._name = name  # Name of the enemy
        self._h_vel = h_vel  # Horizontal velocity
        self._v_vel = v_vel  # Vertical velocity
        
        # Status booleans
        self.grounded = False  # Whether the enemy is on the ground
        self.alive = True  # Whether the enemy is alive
        self.downed = False  # Whether the enemy is downed
        self.kicked = False  # Whether the enemy has been kicked
        self._rage = 0  # Rage level
        self.change = False  # For change of direction animation

        # Timers
        self._down_timer = 0  # Down timer
        self._kicked_timer = 0  # Kicked timer
        self._change_timer = 0  # Change direction timer
        self._move_timer = 0  # Move timer
        self.immune_timer = 0  # Immunity timer

    @property
    def x(self) -> int:
            return self.__x
    @x.setter
    def x(self, x: int):
        if type(x) != int:
            raise TypeError('x must be int')
        elif x > Constants.WIDTH + Constants.SIZE or x < -Constants.SIZE - 32:
            raise ValueError('x too far from the screen')
        else:
            self.__x = x

    @property
    def y(self) -> int:
        return self.__y
    @y.setter
    def y(self, y: int):
        if type(y) != int:
            raise TypeError('y must be int')
        elif y > Constants.HEIGHT + 32 or y < 0:
            raise ValueError('y too far from the screen or underground')
        else:
            self.__y = y

    @property
    def direction(self) -> str:
        return self.__direction
    @direction.setter
    def direction(self, direction: str):
        if type(direction) != str:
            raise TypeError('direction must be a string')
        elif direction not in ['left', 'right']:
            raise ValueError('There is only left or right')
        else:
            self.__direction = direction

    @property
    def h_vel(self) -> int:
        return self.__h_vel
    @h_vel.setter
    def h_vel(self,h_vel:int):
        if type(h_vel) is not int:
            raise TypeError('h_vel velocity must be a integer')
        elif h_vel < 0:
            raise ValueError('h_vel velocity cannot be negative')
        self.__h_vel = h_vel

    @property
    def v_vel(self) -> int:
        return self._v_vel
    @v_vel.setter
    def v_vel(self,v_vel:int):
        if type(v_vel) is not int:
            raise TypeError('v_vel velocity must be a integer')
        elif v_vel < 0:
            raise ValueError('v_vel velocity cannot be negattive')
        self._v_vel = v_vel

    @property
    def name(self) -> str:
        return self._name
    @name.setter
    def name(self, name: str):
        if type(name) is not str:
            raise TypeError('name must be a string')
        elif name not in ['turtle', 'crab', 'fly']:
            raise ValueError('not such an enemy')
        else:
            self._name = name

    @property
    def change(self) -> bool:
        return self.__change
    @change.setter
    def change(self, change):
        if type(change) is not bool:
            raise TypeError('change must be a boolean')
        else:
            self.__change = change

    @property
    def grounded(self) -> bool:
        return self.__grounded
    @grounded.setter
    def grounded(self,grounded):
        if type(grounded) is not bool:
            raise TypeError('grounded must be a boolean')
        self.__grounded = grounded

    @property
    def kicked(self) -> bool:
        return self.__kicked
    @kicked.setter
    def kicked(self,kicked):
        if type(kicked) is not bool:
            raise TypeError('kicked must be a boolean')
        self.__kicked = kicked

    @property
    def grounded(self) -> bool:
        return self.__grounded
    @grounded.setter
    def grounded(self,grounded):
        if type(grounded) is not bool:
            raise TypeError('grounded must be a boolean')
        self.__grounded = grounded

    @property
    def alive(self) -> bool:
        return self.__alive
    @alive.setter
    def alive(self, alive):
        if type(alive) is not bool:
            raise TypeError('alive must be a boolean')
        else:
            self.__alive = alive

    @property
    def down_timer(self) -> int:
        return self.__down_timer
    @down_timer.setter
    def down_timer(self,down_timer:int):
        if type(down_timer) is not int:
            raise TypeError('down_timer must be integer')
        self.__down_timer = down_timer

    @property
    def kicked_timer(self) -> int:
        return self.__kicked_timer
    @kicked_timer.setter
    def kicked_timer(self,kicked_timer:int):
        if type(kicked_timer) is not int:
            raise TypeError('kicked_timer must be integer')
        self.__kicked_timer = kicked_timer

    @property
    def immune_timer(self) -> int:
        return self.__immune_timer
    @immune_timer.setter
    def immune_timer(self,immune_timer:int):
        if type(immune_timer) is not int:
            raise TypeError('immune_timer must be integer')
        self.__immune_timer = immune_timer

    @property
    def change_timer(self) -> int:
        return self.__change_timer
    @change_timer.setter
    def change_timer(self,change_timer:int):
        if type(change_timer) is not int:
            raise TypeError('change_timer must be integer')
        self.__change_timer = change_timer

    @property
    def move_timer(self) -> int:
        return self.__move_timer
    @move_timer.setter
    def move_timer(self,move_timer:int):
        if type(move_timer) is not int:
            raise TypeError('move_timer must be integer')
        self.__move_timer = move_timer


    #Read only
    #height and width are the same because, in this case, sprites are squared (16x16)
    @property
    def height(self) -> int:
        return Constants.SIZE
    @property
    def width(self) -> int:
        return Constants.SIZE

    @property
    def bottom(self) -> int:
        return self.y + self.height
    @property
    def right(self) -> int:
        return self.x + self.width

    def change_direction(self):
        '''Method to change the direction of the enemy'''
        self.change = True
        self._change_timer = 0
        if self.direction == 'left':
            self.x += 5
            self.direction = 'right'
        else:
            self.x -= 5
            self.direction = 'left'

    def hit(self):
        '''Method to implement hitting the enemy'''
        if self.downed:
            self.downed = False
        else:
            self.downed = True
        self.immune_timer = 2
        self._down_timer = 0

    def kick(self,dir:str):
        '''Method to implement kicking an enemy'''
        self.kicked = True
        self.direction = dir
