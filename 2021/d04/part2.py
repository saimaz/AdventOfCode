from typing import Dict, List, Set, Tuple


def parse_boards(data: List[str]) -> List[List[List[int]]]:
    boards = []
    for block in "\n".join(data[1:]).split("\n\n"):
        rows = [list(map(int, line.split())) for line in block.splitlines() if line.strip()]
        if rows:
            boards.append(rows)
    return boards


def board_positions(board: List[List[int]]) -> Dict[int, Tuple[int, int]]:
    return {
        number: (row, col)
        for row, line in enumerate(board)
        for col, number in enumerate(line)
    }


def is_complete(board: List[List[int]], marked: Set[Tuple[int, int]], row: int, col: int) -> bool:
    return all((row, c) in marked for c in range(len(board[0]))) or all(
        (r, col) in marked for r in range(len(board))
    )


def unmarked_sum(board: List[List[int]], marked: Set[Tuple[int, int]]) -> int:
    return sum(
        number
        for row, line in enumerate(board)
        for col, number in enumerate(line)
        if (row, col) not in marked
    )


def solve(data: List[str]):
    draws = [int(number) for number in data[0].split(",")]
    boards = parse_boards(data)
    positions = [board_positions(board) for board in boards]
    marked = [set() for _ in boards]
    won = set()

    for number in draws:
        for index, board in enumerate(boards):
            if index in won:
                continue
            position = positions[index].get(number)
            if position is None:
                continue
            row, col = position
            marked[index].add(position)
            if is_complete(board, marked[index], row, col):
                won.add(index)
                if len(won) == len(boards):
                    return unmarked_sum(board, marked[index]) * number


def get_test_data():
    return """
7,4,9,5,11,17,23,2,0,14,21,24,10,16,13,6,15,25,12,22,18,20,8,19,3,26,1

22 13 17 11  0
 8  2 23  4 24
21  9 14 16  7
 6 10  3 18  5
 1 12 20 15 19

 3 15  0  2 22
 9 18 13 17  5
19  8  7 25 23
20 11 10 24  4
14 21 16 12  6

14 21 17 24  4
10 16 15  9 19
18  8 23 26 20
22 11 13  6  5
 2  0 12  3  7
"""
