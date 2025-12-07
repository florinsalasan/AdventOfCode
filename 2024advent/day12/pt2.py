import sys
from collections import deque

lines = []
if (len(sys.argv) != 2):
    sys.exit('Usage: python3 pt1.py puzzle_input.txt')
with open(sys.argv[1]) as open_file:
    for line in open_file:
        lines.append(list(line.strip()))

WIDTH = len(lines[0])
HEIGHT = len(lines)

DIRECTIONS = [(0, -1), (1, 0), (0, 1), (-1, 0)]  # North, East, South, West


def in_bounds(coords):
    x, y = coords
    return (x >= 0 and x < WIDTH and y >= 0 and y < HEIGHT)


def get_plant_type(coords):
    # Coords are passed in as x, y
    return lines[coords[1]][coords[0]]


def sum_tuples(t1, t2):
    return (t1[0] + t2[0], t1[1] + t2[1])


def get_neighbours(coords):
    potentials = []
    for direction in DIRECTIONS:
        potentials.append(sum_tuples(coords, direction))
    return [neighbour for neighbour in potentials if in_bounds(neighbour)]


def get_plant_neighbours(coords):
    all_neighbours = get_neighbours(coords)
    return [neighbour for neighbour in all_neighbours if
            get_plant_type(neighbour) == get_plant_type(coords)]


# use breadth-first search to find the regions of the crops
def get_region(coords):
    visited = set()
    region = set()
    queue = deque([coords])
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            region.add(node)
            neighbours = get_plant_neighbours(node)
            unvisited_neighbours = [neighbour for neighbour in
                                    neighbours if neighbour not in visited]
            queue.extend(unvisited_neighbours)

    return region


def get_sides(region):
    # Um gl with this one I guess
    for (x, y) in region:
        plant_sides = 


def get_price(region):
    return len(region) * get_sides(region)


# script the finding of regions and then summing the prices of them all
regions = []
visited = set()
for y, row in enumerate(lines):
    for x, value in enumerate(row):
        coord = (x, y)
        if coord not in visited:
            region = get_region(coord)
            # set union to add in region coords into visited
            visited |= region
            regions.append(region)

# sanity check
for region in regions:
    print(region)


total_price = 0
for region in regions:
    total_price += get_price(region)
    print(total_price)

print("total_price: ", total_price)
