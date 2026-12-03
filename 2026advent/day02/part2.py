import sys
"""
So for this part rather than simply finding the distance travelled, need to max
out the distance by constantly re-arranging the route. The instructions claim
to always need to choose what is immediately the furthest distance. So shouldn't
have to calc the number of v -> v for example, can just check from r what option
is the furthest away and then go from there.
"""

def main():
    if (len(sys.argv) != 2):
        sys.exit('Usage: python3 part2.py puzzle_input')
    with open(sys.argv[1]) as open_file:
        route = open_file.readlines()

    route = route[0][:-1]
    start = 'r'
    total_dist = 0

    waypoint_counts = {}
    for waypoint in route:
        if waypoint in waypoint_counts:
            waypoint_counts[waypoint] += 1
        else:
            waypoint_counts[waypoint] = 1

    
    pre_potential_nexts = zip(waypoint_counts.keys(), waypoint_counts.values())
    potential_nexts = []
    for potential_next in pre_potential_nexts:
        if potential_next[1] != 0:
            potential_nexts.append(potential_next)

    print(potential_nexts)
    max_distance = 0
    while len(potential_nexts) > 0:
        cur_next = potential_nexts[0]
        for potential_next in potential_nexts:
            cur_dist = distance(start, potential_next[0])
            if  cur_dist > max_distance:
                max_distance = cur_dist
                cur_next = potential_next
        # once you get to here found the next step, so add the distance
        # and then add counts - 1 * len(path) to distance and set start to 
        # this cur_next then pop out the cur_next and continue
        print(f"total_dist before: {total_dist}, max_distance: {max_distance}, cur_next: {cur_next}")
        total_dist += max_distance + (cur_next[1] - 1) * len('roygbv')
        print(f"total_dist after: {total_dist}")
        start = cur_next[0]
        max_distance = 0
        potential_nexts.remove(cur_next)

    print(total_dist)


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

