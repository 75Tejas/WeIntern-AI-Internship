
import unittest
import sys
import os

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "src")
    )
)

from game import create_board
from minimax import find_best_move


class TestMinimax(unittest.TestCase):

    def test_ai_takes_winning_move(self):
        board = [
            "O", "O", " ",
            "X", "X", " ",
            " ", " ", " "
        ]

        self.assertEqual(find_best_move(board), 2)

    def test_ai_blocks_human_winning_move(self):
        board = [
            "X", "X", " ",
            "O", " ", " ",
            " ", " ", " "
        ]

        self.assertEqual(find_best_move(board), 2)

    def test_ai_returns_valid_empty_position(self):
        board = create_board()
        move = find_best_move(board)

        self.assertIn(move, range(9))
        self.assertEqual(board[move], " ")

    def test_ai_does_not_change_board(self):
        board = create_board()
        original_board = board.copy()

        find_best_move(board)

        self.assertEqual(board, original_board)


if __name__ == "__main__":
    unittest.main()
