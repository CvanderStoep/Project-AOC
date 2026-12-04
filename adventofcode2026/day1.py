from collections import Counter
from math import prod


def read_and_parse_input_file(file_name: str) -> list:
    with open(file_name) as f:
        content = f.read().splitlines()

    content = list(map(int, content))

    return content


def compute_part_one(file_name: str) -> int:
    content = read_and_parse_input_file(file_name)
    counts = Counter(content)
    top_three = [value for value, _ in counts.most_common(3)]

    return prod(top_three)


def compute_part_two(file_name: str) -> int:
    content = read_and_parse_input_file(file_name)
    counts = Counter(content)
    bottom_three = [value for value, _ in counts.most_common()[:-4:-1]]

    return prod(bottom_three)


if __name__ == '__main__':
    print(f"Part I: {compute_part_one('input/input1.txt')}")
    print(f"Part II: {compute_part_two('input/input1.txt')}")
