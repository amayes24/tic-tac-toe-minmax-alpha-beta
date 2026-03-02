import copy
import random

node_count = 0

class TicTacToe:

    def __init__(self):
        self.board = [' ' for _ in range(9)]
        self.player = 'X'

    def print_board(self):
        b = self.board
        print(f"\n{b[0]} | {b[1]} | {b[2]}")
        print("--+---+--")
        print(f"{b[3]} | {b[4]} | {b[5]}")
        print("--+---+--")
        print(f"{b[6]} | {b[7]} | {b[8]}\n")

    def terminal_test(self):
        return self.utility() is not None

    def utility(self):

        wins = [(0,1,2),(3,4,5),(6,7,8),
                (0,3,6),(1,4,7),(2,5,8),
                (0,4,8),(2,4,6)]

        for (i,j,k) in wins:
            if self.board[i] == self.board[j] == self.board[k] != ' ':
                return 1 if self.board[i] == 'X' else -1

        if ' ' not in self.board:
            return 0

        return None


def moves(state):
    return [i for i in range(9) if state.board[i] == ' ']


def make_move(state, mv):

    nxt = copy.deepcopy(state)

    if state.player == 'X':
        nxt.board[mv] = 'X'
        nxt.player = 'O'
    else:
        nxt.board[mv] = 'O'
        nxt.player = 'X'

    return nxt


def max_step(state):
    global node_count
    node_count += 1

    if state.terminal_test():
        return state.utility()

    best = float('-inf')

    for mv in moves(state):
        val = min_step(make_move(state, mv))
        if val > best:
            best = val

    return best


def min_step(state):
    global node_count
    node_count += 1

    if state.terminal_test():
        return state.utility()

    best = float('inf')

    for mv in moves(state):
        val = max_step(make_move(state, mv))
        if val < best:
            best = val

    return best


def optimal_min(state):

    worst = float('inf')
    worst_mv = None

    for mv in moves(state):
        val = max_step(make_move(state, mv))
        if val < worst:
            worst = val
            worst_mv = mv

    return worst_mv


def rand_min(state):
    return random.choice(moves(state))


def par_min(state):

    if random.random() < 0.4:
        return random.choice(moves(state))

    return optimal_min(state)


# ---------------- TRAINING ----------------

def train(agent):

    global node_count
    node_count = 0

    game = TicTacToe()

    while not game.terminal_test():

        if game.player == 'X':
            best = float('-inf')
            best_mv = None

            for mv in moves(game):
                val = min_step(make_move(game, mv))
                if val > best:
                    best = val
                    best_mv = mv

            game = make_move(game, best_mv)

        else:
            mv = agent(game)
            game = make_move(game, mv)

    return node_count


# ---------------- PLAY ----------------

def play_game(agent):

    game = TicTacToe()

    while not game.terminal_test():

        game.print_board()

        if game.player == 'X':
            mv = int(input("Enter move (0-8): "))
        else:
            mv = agent(game)

        game = make_move(game, mv)

    game.print_board()
    print("Utility:", game.utility())


# ---------------- MAIN ----------------

if __name__ == "__main__":

    print("Training Max vs Optimal Min...")
    n1 = train(optimal_min)
    print("Nodes Expanded:", n1)

    print("\nTraining Max vs Random Min...")
    n2 = train(rand_min)
    print("Nodes Expanded:", n2)

    print("\nTraining Max vs Partial Min...")
    n3 = train(par_min)
    print("Nodes Expanded:", n3)

    print("\nChoose opponent:")
    print("1. Optimal Min")
    print("2. Random Min")
    print("3. Partial Min")

    choice = input("Enter choice: ")

    if choice == '1':
        play_game(optimal_min)
    elif choice == '2':
        play_game(rand_min)
    else:
        play_game(par_min)
