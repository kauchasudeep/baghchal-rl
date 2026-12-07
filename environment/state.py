from __future__ import annotations

from dataclasses import dataclass

@dataclass
class GameState:
    board: list # board state from board.py
    current_player: int # from constants TIGER or GOAT
    goats_placed: int 
    goats_captured: int
    game_over: bool
    winner: int | None # from constants TIGER or GOAT