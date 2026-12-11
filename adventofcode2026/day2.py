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


def compute_part_one(file_name: str) -> int:
    content = read_and_parse_input_file(file_name)
    return travel_distance(''.join(content))


def compute_part_two(file_name: str) -> int | str:
    content = read_and_parse_input_file(file_name)
    return 'not yet implemented'


if __name__ == '__main__':
    print(f"Part I: {compute_part_one('input/input2.txt')}")
    print(f"Part II: {compute_part_two('input/input2.txt')}")
