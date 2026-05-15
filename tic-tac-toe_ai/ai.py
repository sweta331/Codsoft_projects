from board import check_winner

def minimax(board, depth, alpha, beta, is_max):
    result = check_winner(board)
    if result == "O": return 10 - depth
    if result == "X": return depth - 10
    if result == "Draw": return 0

    if is_max:
        best = -1000
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                best = max(best, minimax(board, depth+1, alpha, beta, False))
                board[i] = " "
                alpha = max(alpha, best)
                if beta <= alpha: break
        return best
    else:
        best = 1000
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                best = min(best, minimax(board, depth+1, alpha, beta, True))
                board[i] = " "
                beta = min(beta, best)
                if beta <= alpha: break
        return best

def get_best_move(board):
    best_score, best_move = -1000, -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, -1000, 1000, False)
            board[i] = " "
            if score > best_score:
                best_score, best_move = score, i
    return best_move