'''Created by Jiawei Xu in dic 2023'''
from Enemy import Enemy
import Constants
import pyxel


class Turtle(Enemy):
    '''Class to represent the enemy turtle, subclass of the class Enemy

    Attributes:
        (inherited from Enemy)
        _down_timer: int type, Timer for downed animation.
        _change_timer: int type, Timer for turning animation.
        _move_timer: int type, Timer for moving animation.

    Methods:
        __init__: Initializes the Turtle object.
        move: Implements the movement of the turtle.
        draw: Draws the turtle on the screen.
    '''
    def __init__(self, x: int, y: int, direction: str):
        '''Init method of the class Turtle
        :param x: int type, x coordinate
        :param y: int type, y coordinate
        :param direction: str type, direction ('left' or 'right')
        '''
        super().__init__('turtle', x, y, direction, h_vel=1, v_vel=0)
    def move(self):
        '''method to implement the movement of the turtle'''
        # Adjust horizontal velocity based on rage level
        if self._rage == 1:
            self._h_vel = 2
        if self._rage == 2:
            self._h_vel = 3

        if self.kicked:
            self._kicked_timer += 1
            if self._kicked_timer < 10 and self.x - self._h_vel > 0 and self.x + self._h_vel < Constants.WIDTH:
                self._h_vel += Constants.SPEED_M
                if self.direction == 'left':
                    self.x -= int(self._h_vel)
                elif self.direction == 'right':
                    self.x += int(self._h_vel)
            elif self.y < Constants.HEIGHT:
                self._v_vel += Constants.GRAVITY
                self.y += int(self._v_vel)
            # Set alive to False if fallen below screen
            if self.y >= Constants.HEIGHT:
                self.alive = False

        elif self.grounded and not self.downed and not self.change:
            if self.direction == 'left':
                self.x -= int(self._h_vel)
            elif self.direction == 'right':
                self.x += int(self._h_vel)

        if self.x > Constants.WIDTH:
            self.x = -Constants.SIZE
        elif self.x < -Constants.SIZE:
            self.x = Constants.WIDTH

        if not self.grounded:
            self._v_vel -= Constants.GRAVITY * 3
            self.y -= self._v_vel

    def draw(self):
        '''method to draw the turtle'''
        if self.immune_timer > 0:
            self.immune_timer -= 1
        w = Constants.SIZE
        if self.direction == 'right':
            w = -w
        if self._rage == 1:
            pyxel.pal(11, 8)  # red shell
        elif self._rage == 2:
            pyxel.pal(8, 5)  # blue turtle
            pyxel.pal(9, 5)
        # Kicked
        if self.kicked:
            action = Constants.TURTLE['down']
            state = int(self._down_timer // len(action) % len(action))
        # Downed animation
        if self.downed and self._down_timer < Constants.MAX_DOWN:
            self._down_timer += 1
            action = Constants.TURTLE['down']
            if self._down_timer < Constants.MAX_DOWN / 2:
                state = int(self._down_timer // len(action) % len(action))
            elif self._down_timer < Constants.MAX_DOWN:
                state = int(self._down_timer % len(action))
            else:
                if self._rage < 2:
                    self._rage += 1
                state = int(self._down_timer % len(action))
        # Turn animation
        elif self.change and self._change_timer < Constants.TURN_SP:
            w = -w
            action = Constants.TURTLE['turn']
            state = int(
                self._change_timer // (Constants.TURN_SP / len(action)))
            self._change_timer += 1
        # Moving animation
        else:
            self.change, self.downed = False, False
            action = Constants.TURTLE['move']
            state = self._move_timer
            if self.grounded:
                self._move_timer += 1
                if self._move_timer >= len(Constants.TURTLE['move']):
                    self._move_timer = 0
        action_list = []
        for i in action:
            action_list.append(i)
        pyxel.blt(self.x, self.y, 0, 16 * action_list[state],
                  Constants.Y[self.name], w, Constants.SIZE,
                  colkey=Constants.COLKEY0)


class Crab(Enemy):
    '''Class to represent the Crab Enemy, subclass of the class Enemy

    Special atribute:
        __enraged: bool type, Flag indicating if the crab is in an enraged
        state. (After been hit once)

    Methods:
        __init__: Initializes the Crab object.
        move: Implements the movement of the crab.
        draw: Draws the crab on the screen.
        hit: Handles logic when the crab is hit.
        '''
    def __init__(self, x: int, y: int, direction: str):
        '''Init method of the class Crab
        :param x: int type, x coordinate
        :param y: int type, y coordinate
        :param direction: str type, direction ('left' or 'right')
        '''
        super().__init__('crab', x, y, direction, h_vel=1, v_vel=0)
        self.__enraged = False

    @property
    def enraged(self) -> bool:
        return self.__enraged

    @enraged.setter
    def enraged(self, enraged):
        if type(enraged) is not bool:
            raise TypeError('enraged must be a boolean')
        self.__enraged = enraged

    def move(self):
        '''method to implement the movement of the crab'''
        if self._rage == 1:
            self._h_vel = 2
        if self._rage == 2:
            self._h_vel = 3

        if self.kicked:
            self._kicked_timer += 1
            if self._kicked_timer < 10 and self.x - self._h_vel > 0 and self.x + self._h_vel < Constants.WIDTH:
                self._h_vel += Constants.SPEED_M
                if self.direction == 'left':
                    self.x -= int(self._h_vel)
                elif self.direction == 'right':
                    self.x += int(self._h_vel)
            elif self.y < Constants.HEIGHT:
                self._v_vel += Constants.GRAVITY
                self.y += int(self._v_vel)
            if self.y >= Constants.HEIGHT:
                self.alive = False

        if self.grounded and not self.downed and not self.change:
            if self.direction == 'left':
                self.x -= int(self._h_vel)
            elif self.direction == 'right':
                self.x += int(self._h_vel)

        if self.x > Constants.WIDTH:
            self.x = -Constants.SIZE
        elif self.x < -Constants.SIZE:
            self.x = Constants.WIDTH

        if not self.grounded:
            self._v_vel -= Constants.GRAVITY * 3
            self.y -= self._v_vel

    def draw(self):
        '''Method to draw the crab'''
        if self.immune_timer > 0:
            self.immune_timer -= 1
        w = Constants.SIZE
        if self.direction == 'right':
            w = -w
        if self._rage == 1:
            pyxel.pal(8, 11)  # green
        elif self._rage == 2:
            pyxel.pal(11, 14)  # pink

        # Kicked
        if self.kicked:
            action = Constants.TURTLE['down']
            state = int(self._down_timer // len(action) % len(action))
        # Downed animation
        if self.downed and self._down_timer < Constants.MAX_DOWN:
            self._down_timer += 1
            action = Constants.CRAB['down']
            if self._down_timer < Constants.MAX_DOWN / 2:
                state = int(self._down_timer // len(action) % len(action))
            elif self._down_timer < Constants.MAX_DOWN:
                state = int(self._down_timer % len(action))
            else:
                if self._rage < 2:
                    self._rage += 1
                state = int(self._down_timer % len(action))
        # Turn animation
        elif self.change and self._change_timer < Constants.TURN_SP:
            w = -w
            action = Constants.CRAB['turn']
            state = int(
                self._change_timer // (Constants.TURN_SP / len(action)))
            self._change_timer += 1
        # Moving animation
        else:
            self.change, self.downed = False, False
            if self.__enraged:
                action = Constants.CRAB['enrage']
            action = Constants.CRAB['move']
            state = self._move_timer
            if self.grounded:
                self._move_timer += 1
                if self._move_timer >= len(action):
                    self._move_timer = 0
        action_list = []
        for i in action:
            action_list.append(i)
        pyxel.blt(self.x, self.y, 0, 16 * action_list[state],
                  Constants.Y[self.name], w, Constants.SIZE,
                  colkey=Constants.COLKEY0)

    def hit(self):
        '''Method to define the crab being hit'''
        if self.__enraged == False:
            self.__enraged = True
            self.h_vel = 1 + self._h_vel
        elif self.downed == True and self.__enraged == True:
            self.downed = False
        else:
            self.downed = True
        self.immune_timer = 2
        self._down_timer = 0


class Fly(Enemy):
    '''Class for the Fly enemy, subclass of the class Enemy

        Additional Attributes:
            __jump_timer (int): Timer for the jump.

        Methods:
            __init__: Initializes the Fly object.
            move: Implements the movement of the fly.
            draw: Draws the fly on the screen.
            reset_fly: Resets the jump timer to its initial state.
        '''
    def __init__(self, x: int, y: int, direction: str):
        '''Init method of the class Fly
        :param x: int type, x coordinate
        :param y: int type, y coordinate
        :param direction: str type, direction ('left' or 'right')
        '''
        super().__init__('fly', x, y, direction, h_vel=2, v_vel=0)
        self.jump_timer = 0

    @property
    def v_accel(self) -> int:
        return 12

    @property
    def jump_timer(self) -> int:
        return self.__jump_timer

    @jump_timer.setter
    def jump_timer(self, jump_timer: int):
        if type(jump_timer) is not int:
            raise TypeError('jump_timer must be integer')
        self.__jump_timer = jump_timer

    def move(self):
        '''Method to implement the movement of the fly'''
        if self._rage == 1:
            self._h_vel = 2
        if self._rage == 2:
            self._h_vel = 3

        if self.kicked:
            self._kicked_timer += 1
            if self._kicked_timer < 10 and self.x - self._h_vel > 0 and self.x + self._h_vel < Constants.WIDTH:
                self._h_vel += Constants.SPEED_M
                if self.direction == 'left':
                    self.x -= int(self._h_vel)
                elif self.direction == 'right':
                    self.x += int(self._h_vel)
            elif self.y < Constants.HEIGHT:
                self._v_vel += Constants.GRAVITY
                self.y += int(self._v_vel)
            if self.y >= Constants.HEIGHT:
                self.alive = False

        if not self.change and not self.downed:
            if self.grounded:
                self.jump_timer -= 1
                if self.jump_timer <= 0:
                    self.grounded = False
                    self._v_vel = self.v_accel
                    self.y -= self.v_vel
            else:
                if self.direction == 'left':
                    self.x -= int(self._h_vel)
                elif self.direction == 'right':
                    self.x += int(self._h_vel)
                self._v_vel -= Constants.GRAVITY * 2
                self.y -= self.v_vel

        if self.x > Constants.WIDTH:
            self.x = -Constants.SIZE
        elif self.x < -Constants.SIZE:
            self.x = Constants.WIDTH

    def draw(self):
        '''Method to draw the fly'''
        if self.immune_timer > 0:
            self.immune_timer -= 1
        w = Constants.SIZE
        if self.direction == 'right':
            w = -w
        if self._rage == 1:
            pyxel.pal(8, 2)  # magenta
        elif self._rage == 2:
            pyxel.pal(2, 11)  # green

        # Kicked
        if self.kicked:
            action = Constants.TURTLE['down']
            state = int(self._down_timer // len(action) % len(action))

        # Downed animation
        if self.downed and self._down_timer < Constants.MAX_DOWN:
            self._down_timer += 1
            action = Constants.FLY['down']
            if self._down_timer < Constants.MAX_DOWN / 2:
                state = int(self._down_timer // len(action) % len(action))
            elif self._down_timer < Constants.MAX_DOWN:
                state = int(self._down_timer % len(action))
            else:
                if self._rage < 2:
                    self._rage += 1
                state = int(self._down_timer % len(action))
        # Turn animation
        elif self.change and self._change_timer < Constants.TURN_SP:
            w = -w
            action = Constants.FLY['turn']
            state = int(
                self._change_timer // (Constants.TURN_SP / len(action)))
            self._change_timer += 1
        # Moving animation
        else:
            self.change, self.downed = False, False
            action = Constants.FLY['move']
            state = self._move_timer
            if self.grounded:
                self._move_timer += 1
                if self._move_timer >= len(action):
                    self._move_timer = 0
        action_list = []
        for i in action:
            action_list.append(i)
        pyxel.blt(self.x, self.y, 0, 16 * action_list[state],
                  Constants.Y[self.name], w, Constants.SIZE,
                  colkey=Constants.COLKEY0)

    def reset_fly(self):
        '''Method to reset the jump timer'''
        if self._rage == 1:
            self.jump_timer = 20
        elif self._rage == 2:
            self.jump_timer = 10
        else:
            self.jump_timer = 30