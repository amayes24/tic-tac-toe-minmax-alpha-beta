Assignment 3 – Minimax and Alpha-Beta Pruning
CSCE 5210


This submission contains two separate Python programs: minimax.py and alphabeta.py.
Both programs implement adversarial search for the Tic-Tac-Toe game.


Program 1 – minimax.py

This program implements the Minimax algorithm for Tic-Tac-Toe.
The Max player always plays optimally using minimax search.

Three different Min agents are included:
1. Optimal Min agent (plays optimally)
2. Random Min agent (chooses a random legal move)
3. Partial Min agent (chooses randomly 40% of the time and optimally 60% of the time)

When the program is run, the Max agent is first trained by playing
three separate games against each of the Min agents listed above.
After each training game, the number of nodes expanded during
the minimax search is printed.

Once all three training runs are complete, the user is prompted
to choose which trained Max agent to play against.

The user plays as X and the agent plays as O.
Moves are entered using numbers 0–8 corresponding to positions on the board.

To run this program, navigate to the Assignment3 folder in Terminal and type:

python3 minimax.py



Program 2 – alphabeta.py

This program implements Alpha-Beta pruning for Tic-Tac-Toe.
It includes both the standard Alpha-Beta search and a version
that uses move ordering to improve pruning efficiency.

When the program is run, it first performs Alpha-Beta search
without move ordering and prints the number of nodes expanded.
It then performs Alpha-Beta search again using move ordering
(center first, then corners, then edges) and prints the number
of nodes expanded for that version as well.

The efficiency of move ordering compared to vanilla Alpha-Beta
is also printed.

After this, the user is prompted to choose which agent to play against:
1. Alpha-Beta agent
2. Alpha-Beta agent with move ordering

The user plays as X and the agent plays as O.
Moves are entered using numbers 0–8.

To run this program, navigate to the Assignment3 folder in Terminal and type:

python3 alphabeta.py


Both programs were tested using Python 3 on macOS.