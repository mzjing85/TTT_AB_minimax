# Tic-Tac-Toe Minimax AI

A Python Tic-Tac-Toe project exploring how board evaluation affects an AI that
uses minimax with alpha-beta pruning.

## Project overview

The AI represents the board as a 3×3 list (`0` and `1` for the two players,
`-1` for an empty square), searches candidate moves with minimax, and detects
wins across rows, columns, and diagonals. I implemented and compared two
evaluation approaches:

- A snapshot heuristic that scores the current board by counting open winning
  lines.
- A recursive evaluator that explores possible future moves and scores
  eventual wins and losses.

## Key finding

The scoring function matters because minimax uses it to judge positions at its
search horizon: it only has the board snapshot at that point unless the
evaluator itself looks further ahead. The recursive evaluator was more
informative because it considered future continuations, but that extra
lookahead was overkill when paired with minimax. Minimax already explores
future moves, so recursively exploring them again inside the scoring function
duplicates work. The project demonstrated that a more sophisticated evaluator
is not automatically a better fit; its value depends on how much of the game
tree the search already covers.

## Validation

The testing notebook checks that the AI does not lose against every possible
opponent reply when playing as either side, verifies that it blocks an
immediate threat, and checks that recursive scoring does not mutate the input
board.

## Resume summary

Built a Python Tic-Tac-Toe AI using minimax with alpha-beta pruning; compared
snapshot-based and recursive board evaluation, finding that recursive
lookahead can duplicate minimax search and add unnecessary complexity.
