# func goal is to score position based on how many tiles white can still play that still allow for 3 in a row
def curr_node_score1(position):
    score = 0
    
    for row in range(0, len(position), 1):
        for piece in range(0, len(position[row]), 1):
            curr_row = position[row]
            if curr_row[piece] == -1:
                # return 1 if any 3 in a row combo is still open
                count = 0
                
                # horizontal search
                for index in range(0, len(curr_row), 1):
                    if curr_row[index] == 1:
                        break
                    elif index == len(curr_row)-1 and curr_row[index] != 1:
                        count = 1

                # vertical search 
                if count == 0:
                    for index in range(0, len(position), 1):
                        if position[index][piece] == 1:
                            break
                        elif index == len(position)-1 and position[index][piece] != 1:
                            count = 1

                # '/' diagonal search
                if count == 0 and ((row != 1 and piece != 1 and row != piece) or (row == 1 and piece == 1)):
                    for index in range(0, len(position), 1):
                        if position[2-index][index] == 1:
                            break
                        elif index == len(position)-1 and position[2-index][index] != 1:
                            count = 1

                # '\' diagonal search
                if count == 0 and ((row != 1 and piece != 1 and row == piece) or (row == 1 and piece == 1)):
                    for index in range(0, len(position), 1):
                        if position[index][index] == 1:
                            break
                        elif index == len(position)-1 and position[index][index] != 1:
                            count = 1
                            
                score += count
    return score


    
# func goal is to score position the equation above, from white's perspective
def curr_node_score2(position, num_moves, player):
    num_wins = 0

    # horitonal row
    for row in position:
        if max(row) == 0 and min(row) == 0:
            num_wins+=1

    # vertical col
    for col in zip(*position):
        if max(col) == 0 and min(col) == 0:
            num_wins+=1

    # \ diagonal
    diagonal = list(position[i][i] for i in range(0, len(position), 1))
    if max(diagonal) == 0 and min(diagonal) == 0:
        num_wins+=1

    # / diagonal
    diagonal = list(position[2-i][i] for i in range(0, len(position), 1))
    if max(diagonal) == 0 and min(diagonal) == 0:
        num_wins+=1
        

    if num_wins > 0:
        return (1/num_moves) 
    else:

        # check if black wins, return a negative score if so
        for row in position:
            if sum(row) == 3: return -1/num_moves

        for col in zip(*position):
            if sum(col) == 3: return -1/num_moves

        if sum(position[i][i] for i in range(3)) == 3: return -1/num_moves
        if sum(position[2-i][i] for i in range(3)) == 3: return -1/num_moves

        
        total = 0
        for row in range(0, len(position), 1):
            for col in range(0, len(position[row]), 1):
                if position[row][col] == -1:
                    new_board = [r[:] for r in position]
                    new_board[row][col] = player
                    total += curr_node_score2(new_board, num_moves+1, 1-player)


    return total
         