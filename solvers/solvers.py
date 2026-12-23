from collections import deque
from solvers.node import Node
from math import floor
import heapq

def bfs_solver(puzzle):
    node = Node(puzzle.state(), None, puzzle.actions(puzzle.state()), 0)
    frontier = deque()
    frontier.append(node)
    reached = {puzzle.state():node}
    num_expanded = 1

    while frontier:
        node = frontier.popleft()
        if node.state == puzzle.goal:
            return node, num_expanded
        num_expanded += 1
        for child in expand(puzzle, node):
            s = child.state
            if s not in reached or child.path_cost < reached[s].path_cost:
                reached[s] = child
                frontier.append(child)
    return "failed"

def a_star_solver(puzzle):
    node = Node(puzzle.state(), None, puzzle.actions(puzzle.state()), 0)
    frontier = []
    heapq.heappush(frontier, (node.path_cost + manhattan_distance(node.state), 0, node))
    push_count = 1
    reached = {puzzle.state():node}
    num_expanded = 1

    while frontier:
        node = heapq.heappop(frontier)[2]
        if node.state == puzzle.goal:      
            return node, num_expanded
        num_expanded += 1
        for child in expand(puzzle, node):
            s = child.state
            if s not in reached or child.path_cost < reached[s].path_cost:
                reached[s] = child
                heapq.heappush(frontier, (child.path_cost + manhattan_distance(child.state), push_count, child))
                push_count += 1
    return "failed"

def greedy_solver(puzzle):
    node = Node(puzzle.state(), None, puzzle.actions(puzzle.state()), 0)
    frontier = []
    heapq.heappush(frontier, (manhattan_distance(node.state), 0, node))
    push_count = 1
    reached = {puzzle.state():node}
    num_expanded = 1

    while frontier:
        node = heapq.heappop(frontier)[2]
        if node.state == puzzle.goal:
            return node, num_expanded
        num_expanded += 1
        for child in expand(puzzle, node):
            s = child.state
            if s not in reached or child.path_cost < reached[s].path_cost:
                reached[s] = child
                heapq.heappush(frontier, (manhattan_distance(child.state), push_count, child))
                push_count += 1
    return "failed"



def expand(puzzle, node):
    children = []
    s = node.state
    for action in puzzle.actions(s):
        s_result = puzzle.result(s, action)
        cost = node.path_cost + puzzle.action_cost(s, action, s_result)
        children.append(Node(s_result, node, action, cost))
    return children

def manhattan_distance(state):
    m_dist_total = 0
    for tile_index in range(0, 9):
        current_index = state.index(tile_index)
        current_index = (floor(current_index/3),current_index%3)
        correct_index = (tile_index - 1) % 9
        correct_index = (floor(correct_index/3),correct_index%3)

        m_dist_total += abs(correct_index[0] - current_index[0]) + abs(correct_index[1] - current_index[1])
    return m_dist_total
