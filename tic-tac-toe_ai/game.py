from board import print_board, check_winner
from ai import get_best_move

def play():
    board = [" "] * 9
    print("You are X. AI is O.")
    while True:
        print_board(board)
        move = int(input("Your move (0-8): "))
        if board[move] != " ":
            print("Cell taken! Try again.")
            continue
        board[move] = "X"
        if check_winner(board):
            break
        ai_move = get_best_move(board)
        board[ai_move] = "O"
        print(f"AI played at position {ai_move}")
        if check_winner(board):
            break
    print_board(board)
    print("Result:", check_winner(board))