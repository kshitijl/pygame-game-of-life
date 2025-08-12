# /// script
# dependencies = [
#   "pygame"
# ]
# ///
import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((600, 600))
clock = pygame.time.Clock()
running = True


gridsizex, gridsizey = 50, 50

grid_a = [[False] * gridsizex for _ in range(gridsizey)]
grid_b = [[False] * gridsizex for _ in range(gridsizey)]

current_grid = grid_a
other_grid = grid_b


def initialize_grid() -> None:
    global current_grid
    for xx in range(gridsizex):
        for yy in range(gridsizey):
            if (xx + yy) % 2 == 0:
                alive = True
            else:
                alive = False
            current_grid[yy][xx] = alive


def is_legal_coordinate(xx: int, yy: int) -> bool:
    if xx < 0 or yy < 0 or xx >= gridsizex or yy >= gridsizey:
        return False
    return True


def num_neighbors(xx: int, yy: int) -> int:
    global current_grid
    answer = 0
    for ii in range(-1, 2):
        for jj in range(-1, 2):
            neighbor_x = xx + ii
            neighbor_y = yy + jj

            if ii == 0 and jj == 0:
                continue

            if (
                is_legal_coordinate(neighbor_x, neighbor_y)
                and current_grid[neighbor_y][neighbor_x]
            ):
                answer += 1
    return answer


def next_state_for_cell(xx: int, yy: int) -> bool:
    global current_grid
    nn = num_neighbors(xx, yy)
    assert nn >= 0
    assert nn <= 9

    cell_is_live = current_grid[yy][xx]

    if cell_is_live:
        if nn < 2:
            return False
        elif nn == 2 or nn == 3:
            return True
        elif nn > 3:
            return False
    else:
        if nn == 3:
            return True
        else:
            return False

    assert False


def step() -> None:
    global current_grid, other_grid
    for xx in range(gridsizex):
        for yy in range(gridsizey):
            other_grid[yy][xx] = next_state_for_cell(xx, yy)

    current_grid, other_grid = other_grid, current_grid


square_size = 25


is_paused = False


def draw_grid(screen: pygame.Surface):
    global current_grid, is_paused
    screen.fill("white")
    for yy in range(gridsizey):
        for xx in range(gridsizex):
            if current_grid[yy][xx]:
                if is_paused:
                    color = "red"
                else:
                    color = "green"
            else:
                color = "white"

            pygame.draw.rect(
                screen,
                color,
                (xx * square_size, yy * square_size, square_size, square_size),
            )


initialize_grid()

changed = []
draw_grid(screen)
# flip() the display to put your work on screen
pygame.display.flip()
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                is_paused = not is_paused
        if event.type == pygame.MOUSEBUTTONUP:
            changed = []

    if pygame.mouse.get_pressed()[0]:
        pos = pygame.mouse.get_pos()
        xx = int(pos[0] / square_size)
        yy = pos[1] // square_size
        if is_legal_coordinate(xx, yy) and ((xx, yy) not in changed):
            current_grid[yy][xx] = not current_grid[yy][xx]
            changed.append((xx, yy))
    if not is_paused:
        step()

    draw_grid(screen)

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(30)  # limits FPS to 60

pygame.quit()
