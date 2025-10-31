import Constants
import pyxel
import Block

class Platform:
    '''Class to represent a platform composed of multiple blocks.

    Attributes:
        x: int type, X-coordinate of the platform.
        y: int type, Y-coordinate of the platform.
        n_blocks: int type, Number of blocks in the platform.
        width: int type, Width of the platform.
        height: int type, Height of the platform.
        blocks: list type, List of Block objects composing the platform.

    Methods:
        __init__: Initializes the Platform object.
        create_blocks: Creates Block objects for the platform.
        draw: Draws the platform on the screen.

    '''
    def __init__(self, x: int, y: int, n_blocks:int):
        '''Init method of the class Platform
        :param x: int type, x coordinate
        :param y: int type, y coordinate
        :param n_blocks: int type, number of blocks in the platform
        '''
        self.x = x
        self.y = y
        self.n_blocks= n_blocks
        self.width = n_blocks * Constants.BLOCKX
        self.height = Constants.BLOCKY
        self.blocks = []
        self.create_blocks()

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
    def n_block(self) -> int:
        return self.__n_block
    @x.setter
    def n_block(self, n_block: int):
        if type(n_block) is not int:
            raise TypeError('n_block must be integer')
        if n_block <=  0:
            raise ValueError('number of blocks must be bigger than zero')
        self.__n_block = n_block

    def create_blocks(self):
        '''Creates Block objects for the platform.'''
        for i in range(self.n_blocks):
            if i == 0:
                self.blocks.append(Block.Block(self.x + (i*Constants.BLOCKX),self.y, name='left'))
            elif i == self.n_blocks - 1:
                self.blocks.append(Block.Block(self.x + (i*Constants.BLOCKX),self.y,name='right'))
            else:
                self.blocks.append(Block.Block(self.x + (i*Constants.BLOCKX),self.y))

    def draw(self):
        '''Draws the platform on the screen.'''
        for block in self.blocks:
            block.draw()