import sys

"""
PART 1:
Range of range of numbers, separated by commas, invalid IDs are numbers that 
start and end with the same numbers, ie 123123 is invalid, 1010 is invalid,
444 valid
"""


def main():
    if (len(sys.argv) != 2):
        sys.exit('Usage: python3 dial.py input_file')

    with open(sys.argv[1]) as open_file:
        lines = open_file.readlines()

    ranges = lines[0].split(',')

    sum_invalid_ids = 0

    for range_ in ranges:
        start, end = range_.split('-')
        start, end = int(start), int(end)
        for i in range(start, end + 1):
            if len(str(i)) % 2 == 0:
                # if you get here, then it can be split into two sections of equal len
                str_i = str(i)
                half1, half2 = str_i[:len(str_i)//2], str_i[len(str_i)//2:]
                if half1 == half2:
                    sum_invalid_ids += i

    print(sum_invalid_ids)
    return sum_invalid_ids


if __name__ == '__main__':
    main()
