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
MAX_ITERATIONS = 1000000

# Purpose: Returns a random state(coordinate) in WORLD != GOAL_STATE
# PreConditions: None
def get_random_state() -> tuple[int, int]:
    row, col = GOAL_STATE
    while (row, col) == GOAL_STATE:
        row = random.randint(0, len(WORLD))
        col = random.randint(0, len(WORLD[0]))
    return (row, col)

# Purpose: To initialize all of the Q factors (state-action pairs) for grid world
# PreConditions: None
# PostConditions: value of all valid state-action pairs have been set to 0
def init_q_factors() -> dict[tuple[int, int, str], int]:
    states = [(row, col) for row in range(len(WORLD)) for col in range(len(WORLD[0]))]
    pairs = {}
    for state in states:
        row, col = state
        actions = get_all_possible_actions(state)
        for action in actions:
            pairs[(row, col, action)] = 0
    
    return pairs

def update_state(current_state: tuple[int, int], action: str) -> tuple[int, int]:
    row, col = current_state
    match action:
        case "UP":
            row -= 1
        # case "DOWN":
# TODO: FINISH THIS
#       ALSO: NOT ALL ACTIONS ARE AVAILABLE TO ALL STATES, FIX IT
    return (0, 0)

# PURPOSE: To compute all possible actions for a given state
# PreConditions: start_state is a valid coordinate in WORLD
def get_all_possible_actions(state: tuple[int, int]) -> list[str]:
    row, col = state
    min_col = 0
    min_row = 0
    max_col = len(WORLD[0]) - 1
    max_row = len(WORLD) - 1
    actions = ACTIONS.copy()
    if row == min_row:
        actions.remove("UP")
    elif row == max_row:
        actions.remove("DOWN")
    if col == min_col:
        actions.remove("LEFT")
    elif col == max_col:
        actions.remove("RIGHT")
    return actions


# PURPOSE: To choose an action based on a current state
# PreConditions: start_state is a valid coordinate in WORLD
# Notes: actions are chosen uniformly
def choose_action(state: tuple[int, int]) -> str:
    actions = get_all_possible_actions(state)
    return random.choice(actions)


# Purpose: To simulate the world in order to find the best policy
# PreConditions: start_state != GOAL_STATE,
# PostConditions: optimal policy has been computed and returned
def simulate(start_state: tuple[int, int], q_factors: dict[tuple[int, int, str], int]) -> list[str]:
    for iteration in range(MAX_ITERATIONS):
        action = choose_action(start_state)
        row, col = update_state(start_state, action)
    return ['']

def main() -> None:
    start_state = get_random_state()
    q_factors = init_q_factors()
    policy = simulate(start_state, q_factors)
    print(start_state)
    print(policy)

    return

if __name__ == "__main__":
    main()
