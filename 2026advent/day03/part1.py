import sys

def main():
    if (len(sys.argv) != 2):
        sys.exit('Usage: python3 part1.py puzzle_input')
    with open(sys.argv[1]) as open_file:
        forest = open_file.readlines()

    """
    Once the forest is scanned in, we want to go row by row and create all of 
    the possible pairs of corners from there have to check above and below by 
    the distance between them to confirm if a tree exists there as well or not
    if all 4 points contain a tree increase the number of squares by one
    do this for all rows, can exit early for some checks, ie no point in trying
    to check 3 squares below if on the last row. To avoid double counting, only 
    count pairs left to right and try to match downwards only. so for 
    #..#.#.##.
    pairs would be (0,3), (0,5), (0,7), (0,8), (3,5), (3,7), (3,8), (5,7), 
    (5,8), (7,8)
    and if the last row for example hasn't paired with any row above, it won't 
    by trying to match upwards at the end either
    once all the pairs are created per row, put them into a dictionary, check if 
    pair exists at the distance between rows
    """

    square_count = 0

    forest_rows = {}
    for row_idx, forest_row in enumerate(forest):
        forest_rows[row_idx] = gen_pairs(forest_row)

    for i in range(len(forest)):
        for possible_pair in forest_rows[i]:
            # check dist between points rows down for the same pair
            try:
                if possible_pair in forest_rows[i + possible_pair[2]]:
                    square_count += 1
            except:
                continue

    return square_count

def gen_pairs(forest_row):
    pairs = []
    idxs = []
    for char_idx, char in enumerate(forest_row):
        if char == '#':
            idxs.append(char_idx)
    # now that they've been collected, pair em up
    for idx_idx, tree_idx in enumerate(idxs):
        for inner_tree_idx in idxs[idx_idx + 1:]:
            pairs.append((tree_idx, inner_tree_idx, inner_tree_idx - tree_idx))

    return pairs


if __name__ == '__main__':
    #print(gen_pairs("#..#.#.##."))
    print(main())
