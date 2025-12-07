import sys

"""
PART 2:
Instead of having to end directly on 0 for it to count towards the password,
we're instead counting the number of times it lands on 0 or passes over 0
"""


def main():
    if (len(sys.argv) != 2):
        sys.exit('Usage: python3 dial.py input_file')

    with open(sys.argv[1]) as open_file:
        lines = open_file.readlines()

    # Linked list is probably over kill now that I think about it, could just 
    # use addition and subtraction and each time the digit in the hundreds changes
    # that should count as passing 0
    num_zeroes = 0

    # starts at 50
    curr_position = 50
    print(curr_position)

    for move in lines:
        direction, amount = move[0], int(move[1:])
        if direction == 'R':
            # rotating right, so adding to the curr_position by amount
            curr_position += amount
            while curr_position > 99:
                curr_position -= 100
                num_zeroes += 1
        else:
            # rotating left, subtracting from curr_position by amount
            started_at_zero = (curr_position == 0)

            curr_position -= amount
            while curr_position < 0:
                curr_position += 100
                num_zeroes += 1

            if curr_position == 0:
                num_zeroes += 1

            if started_at_zero:
                num_zeroes -= 1

    print(num_zeroes)


if __name__ == '__main__':
    main()

"""
import sys

Rotations: 0 -> 99 on the dial inclusive, puzzle is LX or RX for left or right
X times respectively. have to find the number of times the dial hits position 0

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
                if l_list.current.value == 0:
                    num_zeroes += 1
        else:
            # rotate right, go next
            for i in range(amount):
                l_list.go_next()
                if l_list.current.value == 0:
                    num_zeroes += 1
        # check if current position is 0
        print(l_list.current.value)

    print("password is", num_zeroes)


if __name__ == '__main__':
    main()
"""
