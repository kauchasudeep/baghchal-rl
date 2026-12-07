from .constants import EMPTY, BOARD_POSITIONS_COUNTS
from collections import defaultdict

board = [EMPTY] * 25

BOARD_EDGES = [
    # horizontal edges connection
    (0,1), (1,2), (2,3), (3,4),
    (5,6), (6,7), (7,8), (8,9),
    (10,11), (11,12), (12,13), (13,14),
    (15,16), (16,17), (17,18), (18,19),
    (20,21), (21,22), (22,23), (23,24),
    # vertical edges connection
    (0,5), (5,10), (10,15), (15,20),
    (1,6), (6,11), (11,16), (16,21),
    (2,7), (7,12), (12,17), (17,22),
    (3,8), (8,13), (13,18), (18,23),
    (4,9), (9,14), (14,19), (19,24),
    # diagonal edges connection
    (0,6), (6,12), (12,18), (18,24),
    (4,8), (8,12), (12,16), (16,20),
    # cross diagonal edges connection
    (2,6), (6,10), (10,16), (16,22),
    (2,8), (8,14), (14,18), (18,22)
]

# build ajacency list for the board
def build_adjacency(edges):
    adjacency = defaultdict(list)

    for a,b in edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    return adjacency

adjacency = build_adjacency(BOARD_EDGES)

BOARD_SIZE = 5
def get_coordinate(position):
    return (position // BOARD_SIZE, position % BOARD_SIZE)

def get_position(row, col):
    return row * BOARD_SIZE + col

# build jump maps for the board
def build_jump_map(adjacency):
    jump_map = {}

    for start in range(BOARD_POSITIONS_COUNTS):
        start_row, start_col = get_coordinate(start)

        for middle in adjacency[start]:
            middle_row, middle_col = get_coordinate(middle)

            dr = middle_row - start_row
            dc = middle_col - start_col

            landing_row = middle_row + dr
            landing_col = middle_col + dc

            if not (
                0 <= landing_row < BOARD_SIZE
                and
                0 <= landing_col < BOARD_SIZE
            ):
                continue

            landing = get_position(landing_row, landing_col)

            if landing not in adjacency[middle]:
                continue

            jump_map[(start, middle)] = landing

    return jump_map            

jump_map = build_jump_map(adjacency)