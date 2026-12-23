from puzzle.puzzle import Puzzle
from solvers.solvers import bfs_solver, a_star_solver, greedy_solver
import math
import random
from time import perf_counter

def main():
    puzzle = Puzzle()
    # print(puzzle.state())

    time_start = perf_counter()
    a_star_solution, a_star_expanded = a_star_solver(puzzle)
    a_star_end = perf_counter()
    a_star_end = f"{a_star_end - time_start:.3f}"

    time_start = perf_counter()
    bfs_solution, bfs_expanded = bfs_solver(puzzle)
    bfs_end = perf_counter()
    bfs_end = f"{bfs_end - time_start:.3f}"

    time_start = perf_counter()
    greedy_solution, greedy_expanded = greedy_solver(puzzle)
    greedy_end = perf_counter()
    greedy_end = f"{greedy_end - time_start:.3f}"

    node = a_star_solution
    action_path = []
    total_cost = node.path_cost
    while node.parent is not None:
        parent_node = node.parent
        action_path.append(node.action)
        node = node.parent
    action_path = action_path[::-1]
    print("A* Total cost: ", total_cost)
    print("A* time: ", a_star_end)
    print("A* expanded: ", a_star_expanded)
    print("A* Action path: ", action_path)
    print("")

    node = bfs_solution
    action_path = []
    total_cost = node.path_cost
    while node.parent is not None:
        parent_node = node.parent
        action_path.append(node.action)

        node = node.parent
    action_path = action_path[::-1]
    print("BFS Total cost: ", total_cost)
    print("BFS time: ", bfs_end)
    print("BFS expanded: ", bfs_expanded)
    print("BFS Action path: ", action_path)
    print("")

    node = greedy_solution
    action_path = []
    total_cost = node.path_cost
    while node.parent is not None:
        parent_node = node.parent
        action_path.append(node.action)

        node = node.parent
    action_path = action_path[::-1]
    print("Greedy Total cost: ", total_cost)
    print("Greedy time: ", greedy_end)
    print("Greedy expanded: ", greedy_expanded)
    print("Greedy Action path: ", action_path)
    print("")


if __name__ == "__main__":
    main()