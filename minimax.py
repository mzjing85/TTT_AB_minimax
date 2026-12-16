from game import has_won
from scoring import curr_node_score2


def choose_move(board, player):
    # possible moves
    possible_moves = {}
    for row in range(len(board)):
        for col in range(len(board[row])):
            if board[row][col] == -1:
                possible_moves[(row, col)] = 0

    for move in possible_moves:
        row, col = move
        board[row][col] = player
        score = minimax(board, move, 3, False, float('-inf'), float('inf'))
        possible_moves[move] = score
        board[row][col] = -1

    # return the move with the highest score
    return max(possible_moves, key=possible_moves.get)

def minimax(board, node, depth, isMaximizingPlayer, alpha, beta):
    if has_won(board, 0):
        return float('inf')
    if has_won(board, 1):
        return float('-inf')
    if depth == 0 or all(cell != -1 for row in board for cell in row):
        player = 0 if isMaximizingPlayer else 1
        return curr_node_score2(board, 0, player)
    
    if isMaximizingPlayer:
        maxEval = float('-inf')
        for row in range(len(board)):
            for col in range(len(board[row])):
                if board[row][col] == -1:
                    board[row][col] = 0
                    eval = minimax(board, node, depth - 1, False, alpha, beta)
                    board[row][col] = -1
                    maxEval = max(maxEval, eval)
                    alpha = max(alpha, eval)
                    if beta <= alpha:
                        break
        return maxEval
    else:
        minEval = float('inf')
        for row in range(len(board)):
            for col in range(len(board[row])):
                if board[row][col] == -1:
                    board[row][col] = 1
                    eval = minimax(board, node, depth - 1, True, alpha, beta)
                    board[row][col] = -1
                    minEval = min(minEval, eval)
                    beta = min(beta, eval)
                    if beta <= alpha:
                        break
        return minEval
