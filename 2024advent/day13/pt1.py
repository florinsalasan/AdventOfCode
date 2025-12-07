import sys

lines = []
if (len(sys.argv) != 2):
    sys.exit('Usage: python3 pt1.py puzzle_input.txt')
with open(sys.argv[1]) as open_file:
    for line in open_file:
        lines.append(list(line.strip()))
