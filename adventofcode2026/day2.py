from collections import Counter
from itertools import cycle, islice


def rainbow():
    """Endless stream of the characters r, o, y, g, b, v, repeating forever."""
    return cycle('roygbv')


def read_and_parse_input_file(file_name: str) -> list:
    with open(file_name) as f:
        content = f.read().splitlines()

    # content = list(map(int, content))

    return content


def travel_distance(program: str) -> int:
    stream = enumerate(rainbow(), start=1)  # (position, colour), position starts at 1
    position, _ = next(stream)  # we start standing on position 1 ('r'); searches begin after it

    for ch in program:
        # move forward through the rainbow until we hit this letter
        for position, colour in stream:
            if colour == ch:
                break

    return position - 1  # total distance travelled, minus 1 because we start at position 1


def travel_distance_fast(program: str) -> int:
    """Closed form of travel_distance: distance = last colour index + 6 * number of wraps.

    Colours r, o, y, g, b, v are numbered 0..5 and we start on r (0). Each step moves
    forward by the index difference, plus a full lap of 6 whenever the next letter is
    not further along the rainbow than the current one (equal letters included).
    """
    a = [0] + ['roygbv'.index(ch) for ch in program]
    wraps = sum(nxt <= cur for cur, nxt in zip(a, a[1:]))
    return a[-1] + 6 * wraps


def compute_part_one(file_name: str) -> int:
    content = read_and_parse_input_file(file_name)
    return travel_distance(''.join(content))


def step_size(current: str, target: str) -> int:
    """How far the robot moves from colour `current` to the next `target` (1..6; same colour = 6)."""
    return ('roygbv'.index(target) - 'roygbv'.index(current) - 1) % 6 + 1


def rearrange_furthest_first(program: str) -> str:
    """Reorder the program greedily: always take the remaining letter that gives the furthest step.

    The furthest step is always the colour you are standing on (a full lap of 6), so each
    letter is used up completely before moving on to the letter with the next-furthest step.
    """
    remaining = Counter(program)
    current = 'r'  # we start standing on position 1, which is 'r'
    order = []

    while remaining:
        current = max(remaining, key=lambda ch: step_size(current, ch))
        order.append(current)
        remaining[current] -= 1
        if remaining[current] == 0:
            del remaining[current]

    return ''.join(order)


def compute_part_two(file_name: str) -> int:
    content = read_and_parse_input_file(file_name)
    return travel_distance_fast(rearrange_furthest_first(''.join(content)))


if __name__ == '__main__':
    print(f"Part I: {compute_part_one('input/input2.txt')}")
    print(f"Part II: {compute_part_two('input/input2.txt')}")


# python -m unittest discover -v -s test -t .