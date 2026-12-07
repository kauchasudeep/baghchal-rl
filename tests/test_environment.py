import unittest

from environment.actions import ActionType
from environment.board import jump_map
from environment.constants import EMPTY, GOAT, TIGER
from environment.env import BaghchalEnv
from environment.state import GameState


def make_state(board, current_player, goats_placed=0, game_over=False):
    return GameState(
        board=board,
        current_player=current_player,
        goats_placed=goats_placed,
        goats_captured=0,
        game_over=game_over,
        winner=None,
    )


class BaghchalLegalActionTests(unittest.TestCase):
    def test_package_imports_and_jump_map(self):
        self.assertEqual(jump_map[(0, 1)], 2)
        self.assertEqual(jump_map[(0, 5)], 10)
        self.assertEqual(jump_map[(0, 6)], 12)

    def test_goats_can_be_placed_on_empty_positions(self):
        state = make_state([EMPTY] * 25, GOAT)
        actions = BaghchalEnv(state).legal_actions()

        self.assertEqual(len(actions), 25)
        self.assertTrue(all(action.action_type is ActionType.PLACE for action in actions))
        self.assertEqual({action.destination for action in actions}, set(range(25)))

    def test_goats_move_after_all_have_been_placed(self):
        board = [EMPTY] * 25
        board[0] = GOAT
        board[1] = TIGER
        state = make_state(board, GOAT, goats_placed=20)

        actions = BaghchalEnv(state).legal_actions()

        self.assertEqual(
            {(action.source, action.destination) for action in actions},
            {(0, 5), (0, 6)},
        )
        self.assertTrue(all(action.action_type is ActionType.MOVE for action in actions))

    def test_tiger_can_capture_goat_when_landing_is_empty(self):
        board = [EMPTY] * 25
        board[0] = TIGER
        board[1] = GOAT
        state = make_state(board, TIGER, goats_placed=20)

        captures = [
            action
            for action in BaghchalEnv(state).legal_actions()
            if action.action_type is ActionType.CAPTURE
        ]

        self.assertEqual(len(captures), 1)
        self.assertEqual(
            (captures[0].source, captures[0].destination, captures[0].captured_position),
            (0, 2, 1),
        )

    def test_tiger_cannot_capture_onto_occupied_landing(self):
        board = [EMPTY] * 25
        board[0] = TIGER
        board[1] = GOAT
        board[2] = TIGER
        state = make_state(board, TIGER, goats_placed=20)

        captures = [
            action
            for action in BaghchalEnv(state).legal_actions()
            if action.action_type is ActionType.CAPTURE
        ]

        self.assertEqual(captures, [])

    def test_no_actions_after_game_is_over(self):
        board = [EMPTY] * 25
        board[0] = TIGER
        state = make_state(board, TIGER, game_over=True)

        self.assertEqual(BaghchalEnv(state).legal_actions(), [])

    def test_no_placement_actions_when_board_is_full(self):
        board = [TIGER] * 25
        state = make_state(board, GOAT)

        self.assertEqual(BaghchalEnv(state).legal_actions(), [])


if __name__ == "__main__":
    unittest.main()
