from typing import List


def parse_parameters(data: List[str]):
    parameters = {}
    for line in data:
        label, value = line.split(":", 1)
        parameters[label.strip()] = value.strip()
    return parameters["Seed"], int(parameters["Password start"]), int(parameters["Password length"])


def extend(seed: str, minimum_length: int) -> str:
    text = seed
    step = 1
    while len(text) < minimum_length:
        text += text[step - 1:2 * step - 1][::-1]
        step += 1
    return text


def solve(data: List[str]):
    seed, start, length = parse_parameters(data)
    text = extend(seed, start + length - 1)
    return text[start - 1:start + length - 1]


def get_test_data():
    return """
Seed: abcde
Password start: 60
Password length: 8
"""
