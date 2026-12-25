
def create_board():
    board = [
        " ", " ", " ",
        " ", " ", " ",
        " ", " ", " "
    ]
    return board


def display_board(board):
    print()
    print(" " + board[0] + " | " + board[1] + " | " + board[2])
    print("---+---+---")
    print(" " + board[3] + " | " + board[4] + " | " + board[5])
    print("---+---+---")
    print(" " + board[6] + " | " + board[7] + " | " + board[8])
    print()


def check_winner(board):
    winning_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c] != " ":
            return board[a]

    return None


def is_draw(board):
    if check_winner(board) is None and " " not in board:
        return True

    return False


def make_move(board, position, player):
    if position < 0 or position > 8:
        return False

    if board[position] != " ":
        return False

    board[position] = player

    return True
