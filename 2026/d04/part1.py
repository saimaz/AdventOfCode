from typing import List


def min_instruction_length(barcode: str) -> int:
    for length in range(1, len(barcode) + 1):
        # Every residue class i % length may hold at most one known color.
        colors = {}
        for i, color in enumerate(barcode):
            if color != '?' and colors.setdefault(i % length, color) != color:
                break
        else:
            return length
    return len(barcode)


def solve(data: List[str]):
    return sum(min_instruction_length(line.strip()) for line in data if line.strip())


def get_test_data():
    return """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""
