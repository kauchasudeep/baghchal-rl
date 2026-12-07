from environment.env import BaghchalEnv
from environment.state import GameState
from environment.board import board
from environment.constants import TIGER, GOAT, MAX_GOAT_COUNTS

board = board
board[0] = TIGER
board[4] = TIGER
board[20] = TIGER
board[24] = TIGER
state = GameState(
    board,
    GOAT,
    0,
    0,
    False,
    None
)
print(state)
env = BaghchalEnv(state)
print(len(env.legal_actions(state)))