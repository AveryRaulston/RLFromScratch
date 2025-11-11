#!/usr/bin/python3

import random

WORLD = [[ 0, -1, -2, -3,  0],
         [ 0,  0, -5,  0,  0],
         [-6,  0, -9,  0, -1],
         [-7,  0, -3,  0,  0],
         [ 0,  0,  0, -1,  0],
         [ 0,  0,  0,  0,  0]]

GOAL_STATE = (0, 4)
ACTIONS = ["UP", "DOWN", "LEFT", "RIGHT"]

# Purpose: Returns a random state(coordinate) in WORLD
# PreConditions: None
def get_random_state() -> tuple[int, int]:
    row = random.randint(0, len(WORLD))
    col = random.randint(0, len(WORLD[0]))
    return (row, col)

# Purpose: To initialize all of the Q factors (state-action pairs) for grid world
# PreConditions: None
# PostConditions: value of all state-action pairs have been set to 0
def init_q_factors() -> dict[tuple[int, int, str], int]:
    states = [(row, col) for row in range(len(WORLD)) for col in range(len(WORLD[0]))]
    pairs = {(row, col, action): 0 for row, col in states for action in ACTIONS}
    return pairs

def main() -> None:
    start_state = get_random_state()
    q_factors = init_q_factors()
    return

if __name__ == "__main__":
    main()
