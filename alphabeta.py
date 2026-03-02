import copy

ab_nodes = 0
ord_nodes = 0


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


# -------- Vanilla Alpha Beta --------

def max_ab(state, a, b):
    global ab_nodes
    ab_nodes += 1

    if state.terminal_test():
        return state.utility(), None

    best_val = float('-inf')
    best_mv = None

    for mv in moves(state):

        val, _ = min_ab(make_move(state, mv), a, b)

        if val > best_val:
            best_val = val
            best_mv = mv

        if best_val >= b:
            return best_val, best_mv

        a = max(a, best_val)

    return best_val, best_mv


def min_ab(state, a, b):
    global ab_nodes
    ab_nodes += 1

    if state.terminal_test():
        return state.utility(), None

    best_val = float('inf')
    best_mv = None

    for mv in moves(state):

        val, _ = max_ab(make_move(state, mv), a, b)

        if val < best_val:
            best_val = val
            best_mv = mv

        if best_val <= a:
            return best_val, best_mv

        b = min(b, best_val)

    return best_val, best_mv


# -------- Move Ordering --------

def ordered_moves(state):

    priority = [4, 0, 2, 6, 8, 1, 3, 5, 7]

    legal = moves(state)
    ordered = []

    for mv in priority:
        if mv in legal:
            ordered.append(mv)

    return ordered


def ordered_max(state, a, b):
    global ord_nodes
    ord_nodes += 1

    if state.terminal_test():
        return state.utility(), None

    best_val = float('-inf')
    best_mv = None

    for mv in ordered_moves(state):

        val, _ = ordered_min(make_move(state, mv), a, b)

        if val > best_val:
            best_val = val
            best_mv = mv

        if best_val >= b:
            return best_val, best_mv

        a = max(a, best_val)

    return best_val, best_mv


def ordered_min(state, a, b):
    global ord_nodes
    ord_nodes += 1

    if state.terminal_test():
        return state.utility(), None

    best_val = float('inf')
    best_mv = None

    for mv in ordered_moves(state):

        val, _ = ordered_max(make_move(state, mv), a, b)

        if val < best_val:
            best_val = val
            best_mv = mv

        if best_val <= a:
            return best_val, best_mv

        b = min(b, best_val)

    return best_val, best_mv


# -------- Agents --------

def ab_agent(state):
    _, mv = max_ab(state, float('-inf'), float('inf'))
    return mv


def ordered_agent(state):
    _, mv = ordered_max(state, float('-inf'), float('inf'))
    return mv


# -------- Play Game --------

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


if __name__ == "__main__":

    g = TicTacToe()

    max_ab(g, float('-inf'), float('inf'))
    print("Alpha Beta nodes:", ab_nodes)

    ordered_max(g, float('-inf'), float('inf'))
    print("Ordered Alpha Beta nodes:", ord_nodes)

    eff = ab_nodes / ord_nodes if ord_nodes != 0 else 0
    print("Efficiency:", eff)

    print("\nPlay against:")
    print("1. Alpha Beta")
    print("2. Ordered Alpha Beta")

    choice = input("Enter choice: ")

    if choice == '1':
        play_game(ab_agent)
    else:
        play_game(ordered_agent)
