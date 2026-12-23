import pygame
from .tile import Tile
from puzzle.puzzle import Puzzle 
from solvers.solvers import bfs_solver, a_star_solver, greedy_solver
from collections import deque
from pathlib import Path

ICON_PATH = Path(__file__).parent / "Icon.png"
MOVE_DELAY = 300 #ms

def get_path(puzzle):
    solution_node, _ = a_star_solver(puzzle)
    node = solution_node
    solution_path = []
    while node.parent is not None:
        solution_path.insert(0, node.action)
        node = node.parent
    return solution_path

def tile_position(index):
    row, col = divmod(index, 3)
    x = screen.get_rect().centerx - 200 + col * 150
    y = screen.get_rect().centery - 200 + row * 150
    return x, y

def try_move(tile, puzzle):
    state = puzzle.state()
    index = state.index(tile.text)
    blank = state.index(0)

    for move in puzzle.actions(state):
        if (blank + puzzle.MOVES[move] == index):
            puzzle.puzzle = puzzle.result(state, move)
            tile.slide_to(tile_position(blank))
            return

def apply_move(move):
    state = puzzle.state()
    blank = state.index(0)
    value = state[blank + puzzle.MOVES[move]]
    for tile in tiles:
        if tile.text == value:
            tile.slide_to(tile_position(blank))
    puzzle.puzzle = puzzle.result(state, move)

pygame.init()

pygame.display.set_caption("8-Puzzle Solver")
icon = pygame.image.load(ICON_PATH)
pygame.display.set_icon(icon)

screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE)
clock = pygame.time.Clock()
running = True
puzzle = Puzzle()
moves = deque()
last_move_time = 0

font = pygame.font.SysFont("arial", 36)
tiles = pygame.sprite.Group()
for i, v in enumerate(puzzle.state()):
    if v == 0:
        continue
    x, y = tile_position(i)
    tiles.add(Tile(x, y, 100, v, font))

solution_path = get_path(puzzle)

solution_button_surface = pygame.Surface((100,50))
solution_button_surface.fill((60,60,60))
solution_button_rect = solution_button_surface.get_rect(center=((screen.get_rect().centerx), screen.get_rect().centery + 300))

solution_text = font.render("Solve", True, (255, 255, 255))
solution_text_rect = solution_text.get_rect(center=solution_button_rect.center)

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for tile in tiles:
                if tile.rect.collidepoint(event.pos):
                    try_move(tile, puzzle)
            if solution_button_rect.collidepoint(event.pos):
                moves = deque(get_path(puzzle))
        elif event.type == pygame.WINDOWRESIZED:
            state = puzzle.state()
            for tile in tiles:
                tile.rect.topleft = tile_position(state.index(tile.text))
                tile.target = None
            solution_button_rect.center = ((screen.get_rect().centerx), screen.get_rect().centery + 300)

    now = pygame.time.get_ticks()
    if moves and now - last_move_time >= MOVE_DELAY:
        apply_move(moves.popleft())
        last_move_time = now

    screen.fill("white")

    tiles.draw(screen)
    tiles.update()

    screen.blit(solution_button_surface, solution_button_rect)
    screen.blit(solution_text, solution_text_rect)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()