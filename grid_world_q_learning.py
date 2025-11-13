#!/usr/bin/python3

import random

WORLD = [
    [0, -5, -5, -5, 5],
    [0, 0, -5, 0, 0],
    [-6, 0, -9, 0, -5],
    [-7, 0, -3, 0, 0],
    [-4, 0, 0, -5, 0],
    [-7, -8, 0, 0, 0],
]

# WORLD = [[-1, -1, -1, 10],
#          [-1, -1, -1, -1],
#          [-1, -5, -1, -1],
#          [-1, -1, -1, -1]]

ACTIONS = ["UP", "DOWN", "LEFT", "RIGHT"]
MAX_ITERATIONS = 4000


# Purpose: Returns a random state(coordinate) in WORLD 
# PreConditions: None
# PostConditions: A random state in WORLD has been generated and returned
def get_random_state() -> tuple[int, int]:
    row = random.randint(0, len(WORLD)-1)
    col = random.randint(0, len(WORLD[0])-1)
    return (row, col)


# Purpose: To initialize all of the Q factors (state-action pairs) for grid world
# PreConditions: None
# PostConditions: value of all valid state-action pairs have been set to 0
def init_q_factors() -> dict[tuple[int, int, str], float]:
    states = [(row, col) for row in range(len(WORLD)) for col in range(len(WORLD[0]))]
    pairs = {}
    for state in states:
        row, col = state
        actions = get_all_possible_actions(state)
        for action in actions:
            pairs[(row, col, action)] = 0

    return pairs


# PURPOSE: To compute all possible actions for a given state
# PreConditions: start_state is a valid coordinate in WORLD
# PostConditions: all possible actions for state have been computed and returned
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
# PostConditions: a random action for state has been chosen uniformly and returned
def choose_action(state: tuple[int, int]) -> str:
    actions = get_all_possible_actions(state)
    return random.choice(actions)


# PURPOSE: To update the state based on the action
# PreConditions: Current state must be a valid state in WORLD
#                Action must be a valid action in that state
# PostConditions: The new state has been computed and returned based off of state and action
def update_state(current_state: tuple[int, int], action: str) -> tuple[int, int]:
    row, col = current_state
    match action:
        case "UP":
            row -= 1
        case "DOWN":
            row += 1
        case "LEFT":
            col -= 1
        case "RIGHT":
            col += 1

    assert row >= 0 and row <= len(WORLD) - 1, "Row out of bounds after action taken."
    assert col >= 0 and col <= len(WORLD[0]) - 1, "Col out of bounds after action taken."
    return (row, col)


# Purpose: To return the current best action in state state
# PreConditions: state must be a valid coordinate in WORLD,
#                q_factors must contain all valid state action pairs in WORLD
# PostConditions: a current best action is state has been found and returned
# Notes: A tie in q-values results in a random choice between the keys with 
#           identical values
def best_action(
    q_factors: dict[tuple[int, int, str], float], state: tuple[int, int]
) -> tuple[int, int, str]:
    state_factors = {}
    for key in q_factors.keys():
        # check if key is a state-action pair for state
        if (state[0] == key[0]) and (state[1] == key[1]):
            state_factors[key] = q_factors[key]

    max_value = max(state_factors.values())
    best_actions = [k for k, v in state_factors.items() if v == max_value]
    return random.choice(best_actions)


# Purpose: To simulate the world in order to find the q-values for each q-factor
# PreConditions: start_state is a valid coordinate in WORLD
#                q_factors contains all valid state-action pairs
# PostConditions: q-values have been computed and returned
def simulate(
    start_state: tuple[int, int],
    q_factors: dict[tuple[int, int, str], float],
    discount_rate: float,
) -> dict[tuple[int, int, str], float]:
    row, col = start_state
    for iteration in range(MAX_ITERATIONS):
        learning_rate = 10000 / (30000 + iteration)
        action = choose_action((row, col))
        next_row, next_col = update_state((row, col), action)
        reward = WORLD[next_row][next_col]
        best_action_next_state = best_action(q_factors, (next_row, next_col))
        max_reward_next_state = q_factors[best_action_next_state]
        
        # Update q-values with Robbins-Monroe
        q_factors[(row, col, action)] = (
            (1 - learning_rate) * (q_factors[(row, col, action)])
        ) + (learning_rate * (reward + (discount_rate * (max_reward_next_state))))
        if WORLD[next_row][next_col] > 0:
            row, col = get_random_state()
        else:
            row, col = next_row, next_col

    return q_factors

# Purpose: Computes the optimal policy based on a given q_factors
# PreConditions: None
# PostConditions: Optimal Policy has been computed and returned 
def compute_policy(q_factors: dict[tuple[int, int, str], float]) -> list[tuple[int, int, str]]:
    policy = []
    states = [(row, col) for row in range(len(WORLD)) for col in range(len(WORLD[0]))]
    for state in states:
        policy.append(best_action(q_factors, state))
    return policy

def main() -> None:
    initial_q_factors = init_q_factors()
    start_state = get_random_state()
    discount_rate = 0.95
    final_q_factors = simulate(start_state, initial_q_factors, discount_rate)
    policy = compute_policy(final_q_factors)
    # print(final_q_factors)
    print(policy)

    return


if __name__ == "__main__":
    main()
