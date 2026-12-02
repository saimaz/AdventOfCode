from typing import List


def is_repeated(n: int) -> bool:
    s = str(n)
    L = len(s)
    for k in range(1, L // 2 + 1):
        if L % k == 0 and s == s[:k] * (L // k):
            return True
    return False


def solve(data: List[str]):
    ranges = []
    for part in ",".join(data).replace("\n", "").split(","):
        part = part.strip()
        if not part:
            continue
        lo, hi = part.split("-")
        ranges.append((int(lo), int(hi)))

    total = 0
    for lo, hi in ranges:
        found = set()
        for L in range(len(str(lo)), len(str(hi)) + 1):
            for k in range(1, L // 2 + 1):
                if L % k != 0:
                    continue
                reps = L // k
                for chunk in range(10 ** (k - 1), 10 ** k):
                    s = str(chunk) * reps
                    n = int(s)
                    if lo <= n <= hi:
                        found.add(n)
        total += sum(found)

    return total


def get_test_data():
    return """
11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124
"""
