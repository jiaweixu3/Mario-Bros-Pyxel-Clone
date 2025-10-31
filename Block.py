import Constants
import pyxel

class Block:
    '''Class for a basic game element, such as a platform or obstacle

    Attributes:
        x: int type, X-coordinate of the block.
        y: int type, Y-coordinate of the block.
        width: int type, Width of the block.
        height: int type, Height of the block.
        _name: str type, Name identifier for the block.
        _bend: bool type, Flag indicating if the block is in a bent state.
        _bend_timer: int type, Timer for controlling the duration of the bending effect.

    Methods:
        __init__: Initializes the Block object.
        draw: Draws the block on the screen.
        bend_self: Initiates the bending effect.'''

    def __init__(self,x:int,y:int, width:int=Constants.BLOCKX,height:int=Constants.BLOCKY, name:str='center'):
        '''Init method of the class
        :param x: int type, x-coordinate
        :param y: int type, y-coordinate
        :param width: int type, width of the block default is Constants.BLOCKX)(
        :param height: int type, height of the block (default is Constants.BLOCKY)
        :param name: str type, name identifier for the block (default is 'center')
        '''
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self._name = name
        self._bend = False
        self._bend_timer = 0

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
    def y(self, y:int):
        if type(y) is not int:
            raise TypeError('y coordinate must be integer')
        if y > Constants.HEIGHT + 32 or y < 0:
            raise ValueError('y coordinate is too far from the screen or underground')
        self.__y = y

    @property
    def width(self) -> int:
        return self.__width
    @width.setter
    def width(self,width):
        if type(width) is not int:
            raise TypeError('width length must be integer')
        self.__width = width

    @property
    def height(self) -> int:
        return self.__height
    @height.setter
    def height(self,height):
        if type(height) is not int:
            raise TypeError('height length must be integer')
        self.__height = height

    @property
    def name(self) -> str:
        return self.__name
    @name.setter
    def name(self,name:str):
        if name not in ('left','center','right','pow','pipe','brick'):
            raise ValueError('Name must be in (left,center,right,pow,pipe,brick)')
        self.__name = name

    @property
    def bend(self) -> bool:
        return self.__bend
    @bend.setter
    def bend(self,bend:bool):
        if type(bend) is not bool:
            raise TypeError('bend must be a boolean')
        self.__bend = bend

    @property
    def bend_timer(self) -> int:
        if self._bend:
            return self.__bend_timer
    @bend_timer.setter
    def bend_timer(self,bend_timer:int):
        if type(bend_timer) is not int:
            raise TypeError('bend_timer must be integer')
        self.__bend_timer = bend_timer

    def draw(self):
        '''Method to draw the blocks'''
        if self._bend and self._bend_timer <= 5:
            self._bend_timer += 1
            pyxel.blt(self.x, self.y - self.height,1,0,Constants.Y['platform'],self.width,self.height)
        else:
            self._bend = False
            pyxel.blt(self.x,self.y,1,0,Constants.Y['platform'],self.width,self.height)

    def bend_self(self):
        '''Nethod to initiate the bending effect'''
        self._bend = True
        self._bend_timer = 0


class Pipe(Block):
    '''Subclass of Block, Class to represent a pipe
    Additional Attributes:
        _pos: str type, Position of the pipe ('top' or 'bottom').
        reverse: bool type, flag indicating if the pipe is reversed.

    Methods:
        draw: Draws the pipe on the screen.
    '''
    def __init__(self,pos:str, reverse:bool):
        '''Init method of the class
        :param pos: str type, position of the pipe ('top' or 'bottom')
        :param reverse: bool type, flag indicating if the pipe is reversed
        '''
        self._pos = pos
        if self._pos == 'top':
            width, height = 48,48
            y = Constants.HEIGHT/5 - 2*height/3
        else:
            width, height = 16,16
            y = 4*Constants.HEIGHT/5 - height
        self.reverse = reverse
        if self.reverse:
            x = Constants.WIDTH - width
            width = -width
        else:
            x = 0
        super().__init__(x, y,width,height,'pipe')

    def draw(self):
        if self._pos == 'top':
            aux = 1
        else:
            aux = 0
        pyxel.blt(self.x,self.y,1,16*aux,Constants.Y[self._name],self.width,self.height,colkey=Constants.COLKEY1)


class Pow(Block):
    '''Class for the pow block, a subclass of Block

    Additional Attributes:
        __uses: int type, Number of uses of the pow block.

    Properties:
        usable: bool type, ead-only property indicating if the pow is still
        usable.

    Methods:
        blow: Use one charge of the pow block.
        draw: Draws the pow on the screen.

    '''
    def __init__(self, x: int, y: int):
        '''Init method of the class
               :param x: int type, x-coordinate
               :param y: int type, y-coordinate'''
        super().__init__(x, y,16,16,'pow')
        self.__uses = 3

    @property
    def uses(self) -> int:
        return self.__uses
    @uses.setter
    def uses(self, uses:int):
        if type(uses) is not int:
            raise TypeError('Pow uses must be an integer')
        self.__uses = uses

    @property
    def usable(self) -> bool:
        return self.__uses > 0

    def blow(self):
        self.__uses -= 1
        
    def draw(self):
        if self.__uses > 0:
            pyxel.blt(self.x,self.y,1,16*(3-self.__uses),Constants.Y[self._name],self.width,self.height,colkey=Constants.COLKEY1)

class Brick(Block):
    '''Class for the brick floor, a subclass of Block
    Methods:
        draw: Draws the brick floor on the screen.
        '''
    def __init__(self,y: int):
        x = 0
        width,height = 16,16
        name = 'brick'
        super().__init__(x, y, width, height, name)

    def draw(self):
        for i in range(int((Constants.WIDTH//self.width) + 1)):
            for j in range(int((Constants.HEIGHT - self.y)//self.height + 1)):
                pyxel.blt(16*i,self.y + 16*j, 1, 0,Constants.Y[self._name], self.width,self.height)
