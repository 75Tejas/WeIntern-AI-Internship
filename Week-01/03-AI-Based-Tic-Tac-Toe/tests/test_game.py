
import unittest
import sys
import os

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "src")
    )
)

from game import create_board, check_winner, is_draw, make_move


class TestGame(unittest.TestCase):

    def test_empty_board(self):
        board = create_board()
        self.assertEqual(len(board), 9)
        self.assertEqual(board, [" "] * 9)

    def test_x_wins(self):
        board = [
            "X", "X", "X",
            " ", " ", " ",
            " ", " ", " "
        ]
        self.assertEqual(check_winner(board), "X")

    def test_o_wins(self):
        board = [
            "O", " ", " ",
            "O", " ", " ",
            "O", " ", " "
        ]
        self.assertEqual(check_winner(board), "O")

    def test_no_winner(self):
        board = [
            "X", "O", "X",
            "O", "X", "O",
            "O", "X", " "
        ]
        self.assertIsNone(check_winner(board))

    def test_draw(self):
        board = [
            "X", "O", "X",
            "X", "O", "O",
            "O", "X", "X"
        ]
        self.assertTrue(is_draw(board))

    def test_valid_move(self):
        board = create_board()
        result = make_move(board, 0, "X")

        self.assertTrue(result)
        self.assertEqual(board[0], "X")

    def test_occupied_position(self):
        board = [
            "X", " ", " ",
            " ", " ", " ",
            " ", " ", " "
        ]
        result = make_move(board, 0, "O")

        self.assertFalse(result)
        self.assertEqual(board[0], "X")

    def test_invalid_position(self):
        board = create_board()

        self.assertFalse(make_move(board, 9, "X"))
        self.assertFalse(make_move(board, -1, "X"))

    def test_diagonal_winner(self):
        board = [
            "X", "O", " ",
            "O", "X", " ",
            " ", " ", "X"
        ]
        self.assertEqual(check_winner(board), "X")


if __name__ == "__main__":
    unittest.main()
