import pyxel
import Board

board = Board.Board()
board.create_objects()

pyxel.run(board.update, board.draw)
