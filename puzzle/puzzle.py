import random 
from typing import Final

def randomize_puzzle(puzzle):
    board = puzzle.state()
    for _ in range(100):
        move = random.choice(puzzle.actions(board))
        board = puzzle.result(board, move)
    return board

class Puzzle:
    MOVES: Final[dict[str, int]] = {"t": -3, "d": 3, "l": -1, "r": 1}
    
    def __init__(self):
        self.goal = (1,2,3,4,5,6,7,8,0)
        self.puzzle = self.goal
        self.puzzle = randomize_puzzle(self)
        # self.puzzle = (7, 4, 1, 3, 8, 5, 0, 2, 6)


    def state(self):
        return self.puzzle
    
    def actions(self, state):
        actions = []
        blank = state.index(0)
        col = blank % 3
        for move, offset in self.MOVES.items():
            if offset == -1 and col == 0:
                continue
            if offset == 1 and col == 2:
                continue
            if 0 <= blank + offset <= 8:
                actions.append(move)
        return actions

    def result(self, state, action):
        blank = state.index(0)
        target = blank + self.MOVES[action]
        new_state = list(state)
        new_state[blank], new_state[target] = new_state[target], new_state[blank]
        return tuple(new_state)

    def action_cost(self, s, action, s_result):
        return 1

    def take_action(self, action):
        for move, new_state in self.actions(self.state()):
            if move == action:
                self.puzzle = new_state
                return
        print("Invalid")

    def is_solved(self):
        if self.state == [1,2,3,4,5,6,7,8,0]:
            return True
        else:
            return False


