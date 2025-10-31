import Constants
import pyxel


class Mario:
    '''Class for Mario:
    Attributes:
        - x: X-coordinate of Mario.
        - y: Y-coordinate of Mario.
        - __h_vel: Horizontal velocity of Mario.
        - __h_accel: Horizontal acceleration of Mario.
        - v_vel: Vertical velocity of Mario.
        - __move_timer: Timer for Mario's movement.
        - __direction: Direction Mario is facing.
        - grounded: Flag indicating if Mario is on the ground.
        - dead: Flag indicating if Mario is dead.
        - __death_timer: Timer for Mario's death animation.

    Read-Only Properties:
        - bottom: Bottom (y) coordinate of Mario.
        - right: Right (x) coordinate of Mario.
        - width: Width of Mario.
        - height: Height of Mario.

    Methods:
        - __init__: Initializes the Mario object.
        - move: Handles Mario's movement logic.
        - draw: Draws Mario on the screen.
        - change_dir: Changes Mario's direction.
        - died: Handles the logic for when Mario dies.
        - respawn: Respawns Mario after death.
    '''

    def __init__(self, x: int, y: int):
        '''init method of the class
        :param x: int type, the initial x position of Mario
        :param y: int type, the initial y position of Mario'''
        self.x = x
        self.y = y
        self.__h_vel = 0
        self.__h_accel = 0
        self.v_vel = 0
        self.__move_timer = [0, 0]  # First to indicate positive accel,
                                    # Second one to indicate negative accel
        self.__direction = 'right'
        self.grounded = False
        self.dead = False
        self.__death_timer = 0

    @property
    def x(self) -> int:
        return self.__x

    @x.setter
    def x(self, x: int):
        if type(x) is not int:
            raise TypeError('x coordinate must be integer')
        if x > Constants.WIDTH + 32 or x < -32:
            raise ValueError('x coordinate is too far from the screen')
        self.__x = x

    @property
    def y(self) -> int:
        return self.__y

    @y.setter
    def y(self, y: int):
        if type(y) is not int:
            raise TypeError('y coordinate must be integer')
        if y > Constants.HEIGHT + 32 or y < - 32:
            raise ValueError(
                'y coordinate is too far from the screen or underground')
        self.__y = y

    @property
    def move_timer(self) -> list[int]:
        return self.__move_timer

    @move_timer.setter
    def move_timer(self, move_timer: list[int]):
        if type(move_timer) is not list:
            raise TypeError('move_timer must be a list of integers')
        if len(move_timer) != 2:
            raise ValueError('move_timer must have two integers')
        for i in move_timer:
            if type(i) is not int:
                raise TypeError('move_timer must be a list of integers')
            if i < 0:
                raise ValueError("move_timer integers can't be smaller than 0")
        self.__move_timer = move_timer
    @property
    def death_timer(self) -> int:
        return self.__death_timer

    @death_timer.setter
    def death_timer(self, death_timer: int):
        if type(death_timer) is not int:
            raise TypeError('death_timer must be integer')
        self.__death_timer = death_timer

    @property
    def direction(self) -> str:
        return self.__direction

    @direction.setter
    def direction(self, direction):
        if type(direction) is not str:
            raise TypeError('Direction must be string')
        if direction != 'left' and direction != 'right':
            raise ValueError('Direction must be either left or right')
        self.__direction = direction

    @property
    def h_vel(self) -> float:
        return self.__h_vel

    @h_vel.setter
    def h_vel(self, h_vel: float):
        if type(h_vel) is not float:
            raise TypeError('h_vel velocity must be a floating number')
        if h_vel < 0:
            raise ValueError('h_vel velocity cannot be negative')
        self.__h_vel = h_vel

    @property
    def h_accel(self) -> float:
        return self.__h_accel

    @h_accel.setter
    def h_accel(self, h_accel: float):
        if type(h_accel) is not float:
            raise TypeError('h_accel acceleration must be a floating number')
        self.__h_accel = h_accel

    @property
    def v_vel(self) -> int:
        return self.__v_vel

    @v_vel.setter
    def v_vel(self, v_vel: int):
        if type(v_vel) is not int:
            raise TypeError('v_vel velocity must be a integer')
        self.__v_vel = v_vel

    @property
    def grounded(self) -> bool:
        return self.__grounded

    @grounded.setter
    def grounded(self, grounded):
        if type(grounded) is not bool:
            raise TypeError('grounded must be a boolean')
        self.__grounded = grounded

    # read only attributes
    @property
    def height(self) -> int:
        return 32

    @property
    def width(self) -> int:
        return 16

    @property
    def bottom(self) -> int:
        return self.y + self.height

    @property
    def right(self) -> int:
        return self.x + self.width

    def move(self):
        '''Method to handle Mario's movement'''
        # If mario is dead
        if self.dead:
            self.__h_vel = 0.0
            if self.__death_timer > 5:
                self.v_vel -= Constants.GRAVITY
                if self.v_vel < -10 * Constants.GRAVITY:
                    self.v_vel = -10 * Constants.GRAVITY
                self.y -= self.v_vel
                if self.y > Constants.HEIGHT:
                    self.respawn()
        else:
            # Detect boton presses
            if self.grounded:
                # Horizontal changes
                if pyxel.btn(pyxel.KEY_RIGHT) and pyxel.btn(pyxel.KEY_LEFT):
                    self.__h_accel = 0.0
                elif pyxel.btn(pyxel.KEY_LEFT):
                    if self.__direction == 'left':
                        self.__h_accel = Constants.FRICTION * 2
                    else:
                        if self.__h_vel == 0:
                            self.change_dir()
                            self.__h_accel = Constants.FRICTION * 2
                elif pyxel.btn(pyxel.KEY_RIGHT):
                    if self.__direction == 'right':
                        self.__h_accel = Constants.FRICTION * 2
                    else:
                        if self.__h_vel == 0:
                            self.change_dir()
                            self.__h_accel = Constants.FRICTION * 2
                self.__h_accel -= Constants.FRICTION
                # capping horizontal speed
                if self.__h_vel + self.__h_accel > 0:
                    if self.__h_vel + self.__h_accel < Constants.SPEED_M:
                        self.__h_vel += self.__h_accel
                    else:
                        self.__h_vel = Constants.SPEED_M
                else:
                    self.__h_vel = 0.0
                    self.__h_accel = 0.0
                # Vertical changes
                if pyxel.btnp(pyxel.KEY_UP):
                    self.v_vel = Constants.GRAVITY * 12
                    self.grounded = False

            # Update x and y
            if self.__direction == 'left':
                self.x -= int(self.__h_vel)
            else:
                self.x += int(self.__h_vel)
            if not self.grounded:
                self.v_vel -= Constants.GRAVITY
            else:
                self.v_vel = 0
            self.y -= self.v_vel

        # If Mario crosses a border
        if self.x > Constants.WIDTH:
            self.x = -self.width
        elif self.x < - self.width:
            self.x = Constants.WIDTH

    def change_dir(self):
        '''Method to change mario's direction'''
        if self.__direction == 'right':
            self.__direction = 'left'
        else:
            self.__direction = 'right'

    def draw(self):
        'Method to draw Mario based on his state'
        w, h = self.width, self.height
        action = Constants.MARIO['move']
        state = self.__move_timer[0]
        if self.__direction == 'right':
            w = -w
        if self.grounded:
            if self.__h_vel == 0 and self.__h_accel == 0:
                self.__move_timer = [0, 0]
                action = Constants.MARIO['move']
                state = 5
            elif self.__h_vel == 0 and self.__h_accel < 0:
                self.__move_timer[1] += 1
                action = Constants.MARIO['stop']
                if self.__move_timer[1] >= len(Constants.MARIO['stop']):
                    self.__move_timer[1] = 0
                state = self.__move_timer[1]
            elif self.__h_vel >= 0 and self.__h_accel > 0:
                self.__move_timer[0] += 1
                action = Constants.MARIO['move']
                if self.__move_timer[0] >= len(Constants.MARIO['move']):
                    self.__move_timer[0] = int(
                        len(Constants.MARIO['move']) / 4)
                state = self.__move_timer[0]
        else:
            if self.v_vel > 0:
                action = Constants.MARIO['jump']
                state = 0
        if self.dead:
            action = Constants.MARIO['dead']
            self.__death_timer += 1
            if self.__death_timer < 5:
                state = 0
            elif self.__death_timer < 7:
                self.y += 2
                state = 1
            else:
                state = 2
        action_list = []
        for i in action:
            action_list.append(i)
        pyxel.blt(self.x, self.y, 0, 16 * action_list[state],
                  Constants.Y['mario'], w, h, colkey=Constants.COLKEY0)

    def died(self):
        '''Method to handle Mario's death'''
        self.dead = True
        self.__death_timer = 0

    def respawn(self):
        '''Method to respawn Mario'''
        self.dead = False
        self.x, self.y = 15, 100
        self.__death_timer = 0
