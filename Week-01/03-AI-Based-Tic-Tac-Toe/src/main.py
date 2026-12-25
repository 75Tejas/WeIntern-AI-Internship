
from game import create_board, display_board, check_winner, is_draw, make_move
from minimax import find_best_move


def play_game():
    board = create_board()

    print("\nWelcome to AI Tic-Tac-Toe!")
    print("You are X and the AI is O.")
    print("\nPosition guide:")
    print(" 1 | 2 | 3 ")
    print("---+---+---")
    print(" 4 | 5 | 6 ")
    print("---+---+---")
    print(" 7 | 8 | 9 ")

    while True:
        display_board(board)

        try:
            position = int(input("Enter your position (1-9): ")) - 1
        except ValueError:
            print("Please enter a valid number.")
            continue

        if not make_move(board, position, "X"):
            print("Invalid position. Try again.")
            continue

        if check_winner(board) == "X":
            display_board(board)
            print("Congratulations! You win!")
            break

        if is_draw(board):
            display_board(board)
            print("The game is a draw!")
            break

        ai_move = find_best_move(board)
        make_move(board, ai_move, "O")

        print(f"\nAI selected position {ai_move + 1}.")

        if check_winner(board) == "O":
            display_board(board)
            print("AI wins! Better luck next time.")
            break

        if is_draw(board):
            display_board(board)
            print("The game is a draw!")
            break


if __name__ == "__main__":
    play_game()
