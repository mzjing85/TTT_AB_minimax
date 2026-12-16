def has_won(board, player):
    lines = board + [
        [board[row][column] for row in range(3)]
        for column in range(3)
    ]
    lines += [
        [board[index][index] for index in range(3)],
        [board[index][2 - index] for index in range(3)],
    ]
    return any(all(cell == player for cell in line) for line in lines)
