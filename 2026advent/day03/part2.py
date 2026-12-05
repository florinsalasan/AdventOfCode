import sys

def main():
    if (len(sys.argv) != 2):
        sys.exit('Usage: python3 part1.py puzzle_input')
    with open(sys.argv[1]) as open_file:
        forest = open_file.readlines()

    """
    My elegant solution to part1 is now useless :(
    well I suppose it can be used to find the normal squares, just need to come
    up with a way to count the rotated ones now
    Squares can now appear on an angle, so have to think of a better way to
    check for the 4 corners. In any case will scan down and to the right only
    to avoid dupes
    Create all pairs, find the diff on x and y between a pair, then flip the 
    diff to check if the other two points exist as trees I think that should
    work, just keep the logic of to the right and down
    """
    # gen two dicts of trees, one that has cols as keys and the other has rows
    trees_by_row = {}
    trees_by_col = {}
    tree_coords = []


    square_count = 0
    
    for row_idx, row in enumerate(forest):
        for col_idx, col in enumerate(row):
            if forest[row_idx][col_idx] == '#':
                if row_idx in trees_by_row.keys():
                    trees_by_row[row_idx].append(col_idx)
                else:
                    trees_by_row[row_idx] = [col_idx]
                if col_idx in trees_by_col.keys():
                    trees_by_col[col_idx].append(row_idx)
                else:
                    trees_by_col[col_idx] = [row_idx]
                tree_coords.append((row_idx, col_idx))

    print(tree_coords)
    # now that we have all of the trees found, start pairing up and looking for
    # the other 2 points after
    for tree_idx, first_tree in enumerate(tree_coords):
        for tree2_idx, second_tree in enumerate(tree_coords[tree_idx + 1:]):
            print(f"first_tree: {first_tree}, second_tree: {second_tree}")
            x_diff = first_tree[0] - second_tree[0]
            y_diff = first_tree[1] - second_tree[1]
            print(f"diffs: x: {x_diff}, y: {y_diff}")
            # apply diffs to opposite coords and see if both new points exist
            pot_tree3 = (first_tree[0] - y_diff, first_tree[1] + x_diff)
            pot_tree4 = (second_tree[0] - y_diff, second_tree[1] + x_diff)
            print(pot_tree3, pot_tree4)
            if pot_tree3 in tree_coords and pot_tree4 in tree_coords:
                square_count += 1

    print(square_count/2)
    return square_count/2

if __name__ == '__main__':
    main()
