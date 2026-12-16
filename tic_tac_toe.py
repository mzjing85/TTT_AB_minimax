from game import has_won
from minimax import choose_move


AI_PLAYER = 0
HUMAN_PLAYER = 1


def print_board(board):
    print("  0 1 2")
    for row_index, row in enumerate(board):
        cells = " | ".join({-1: ".", 0: "W", 1: "B"}[cell] for cell in row)
        print(f"{row_index} {cells}")


def main():
    board = [[-1] * 3 for _ in range(3)]
    player = AI_PLAYER

    while True:
        print_board(board)
        color = "White" if player == 0 else "Black"

        if player == AI_PLAYER:
            row, column = choose_move(board, player)
        else:
            try:
                row, column = map(int, input(f"{color}, enter row,column (0-2): ").split(","))
            except ValueError:
                print("Enter two numbers separated by a comma, such as 0,2.")
                continue

        if not (0 <= row < 3 and 0 <= column < 3):
            if player == AI_PLAYER:
                raise ValueError(f"The AI returned an invalid position: ({row}, {column}).")
            print("Row and column must be between 0 and 2.")
            continue
        if board[row][column] != -1:
            if player == AI_PLAYER:
                raise ValueError(f"The AI selected an occupied position: ({row}, {column}).")
            print("That position is already taken.")
            continue

        board[row][column] = player

        if has_won(board, player):
            print_board(board)
            print(f"{color} wins!")
            break
        if all(cell != -1 for line in board for cell in line):
            print_board(board)
            print("It's a draw!")
            break

        player = 1 - player


if __name__ == "__main__":
    main()
