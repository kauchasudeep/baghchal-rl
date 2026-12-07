from __future__ import annotations

from .state import GameState
from .constants import EMPTY, TIGER, GOAT, MAX_GOAT_COUNTS, BOARD_POSITIONS_COUNTS
from .actions import Action, ActionType
from .board import adjacency, jump_map

class BaghchalEnv:
    def __init__(self, state: GameState):
        self.state = state

    def reset(self):
        pass

    def _get_goat_actions(self, state: GameState):
        actions = []

        # goat placement phase
        print(state.goats_placed)
        if state.goats_placed < MAX_GOAT_COUNTS:
            for position in range(BOARD_POSITIONS_COUNTS):
                if state.board[position] == EMPTY:
                    actions.append(
                        Action(
                            ActionType.PLACE,
                            None,
                            position
                        )
                    )
                    print(actions)

        # goat movement phase
        else:
            for position in range(BOARD_POSITIONS_COUNTS):
                if state.board[position] == GOAT:
                    for neighbor in adjacency[position]:
                        if state.board[neighbor] == EMPTY:
                            actions.append(
                                Action(
                                    ActionType.MOVE,
                                    position,
                                    neighbor
                                )
                            )

        return actions

    def _get_tiger_actions(self, state: GameState):
        actions = []

        for position in range(BOARD_POSITIONS_COUNTS):
            if state.board[position] != TIGER:
                continue

            # normal movement
            for neighbor in adjacency[position]:
                if state.board[neighbor] == EMPTY:
                    actions.append(
                        Action(
                            ActionType.MOVE,
                            position,
                            neighbor
                        )
                    )

            # capture movement
            for (start, goat_pos), landing in jump_map.items():
                if start != position:
                    continue

                if state.board[goat_pos] == GOAT:
                    if state.board[landing] == EMPTY:
                        actions.append(
                            Action(
                                ActionType.CAPTURE,
                                position,
                                landing,
                                goat_pos
                            )
                        )

        return actions
    
    def legal_actions(self, state: GameState | None = None):
        if state is None:
            state = self.state

        if state.game_over:
            return []

        if state.current_player == GOAT:
            return self._get_goat_actions(state)

        elif state.current_player == TIGER:
            return self._get_tiger_actions(state)
        else:
            raise ValueError(f"Unknown current player: {state.current_player}")

    def is_valid_action(self, action):
        pass

    def step(self, action):
        pass

    def apply_action(self, action):
        pass

    def switch_player(self):
        pass

    def check_winner(self):
        pass

    def is_terminal(self):
        pass

    def get_observation(self):
        pass

    def render(self):
        pass