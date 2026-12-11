def read_and_parse_input_file(file_name: str) -> list:
    with open(file_name) as f:
        content = f.read().splitlines()

    # content = list(map(int, content))

    return content


def compute_part_one(file_name: str) -> int | str:
    content = read_and_parse_input_file(file_name)
    print(content)

    return 'not yet implemented'


def compute_part_two(file_name: str) -> int | str:
    content = read_and_parse_input_file(file_name)
    return 'not yet implemented'


if __name__ == '__main__':
    print(f"Part I: {compute_part_one('input/input12.txt')}")
    print(f"Part II: {compute_part_two('input/input12.txt')}")
