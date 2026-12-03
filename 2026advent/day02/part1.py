import sys

def main():
    if (len(sys.argv) != 2):
        sys.exit('Usage: python3 part1.py puzzle_input')
    with open(sys.argv[1]) as open_file:
        route = open_file.readlines()

    route = route[0][:-1]
    start = 'r'
    total_dist = 0
    for waypoint_idx, waypoint in enumerate(route):
        total_dist += distance(start, waypoint)
        start = waypoint

    print(total_dist)
    return total_dist

def distance(start, end):
    path = 'roygbv'
    starting_idx = path.index(start)
    ending_idx = path.index(end)
    if starting_idx < ending_idx:
        return ending_idx - starting_idx
    elif starting_idx == ending_idx:
        return len(path)
    else:
        return ending_idx + len(path) - starting_idx



if __name__ == '__main__':
    main()

