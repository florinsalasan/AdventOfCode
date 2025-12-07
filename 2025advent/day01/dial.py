import sys

"""
PART 1:
Rotations: 0 -> 99 on the dial inclusive, puzzle is LX or RX for left or right
X times respectively. have to find the number of times the dial hits position 0
after a given rotation
"""


class ll_node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None

    def __repr__(self):
        return f"Cur: {self.value}, next: {self.next.value}, prev: {self.prev.value}"


class ll:
    def __init__(self):
        self.current = None

    def go_prev(self):
        self.current = self.current.prev

    def go_next(self):
        self.current = self.current.next


def main():
    if (len(sys.argv) != 2):
        sys.exit('Usage: python3 dial.py input_file')

    with open(sys.argv[1]) as open_file:
        lines = open_file.readlines()

    num_zeroes = 0
    l_list = ll()

    cur_node = ll_node(0)
    zero_node = cur_node
    l_list.current = cur_node
    for i in range(1, 100):
        next_node = ll_node(i)
        next_node.prev = cur_node
        cur_node.next = next_node
        cur_node = next_node

    cur_node.next = zero_node
    zero_node.prev = cur_node

    # set the start position to 50 per the instructions
    while l_list.current.value != 50:
        l_list.go_next()
    print("l_list current value as we go to start at 50:",
          l_list.current.value)

    for move in lines:
        direction, amount = move[0], int(move[1:])
        if direction == 'L':
            # rotate left, go prev
            for i in range(amount):
                l_list.go_prev()
        else:
            # rotate right, go next
            for i in range(amount):
                l_list.go_next()
        # check if current position is 0prev
        print(l_list.current.value)
        if l_list.current.value == 0:
            num_zeroes += 1

    print("password is", num_zeroes)


if __name__ == '__main__':
    main()
