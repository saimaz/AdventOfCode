from typing import List


def parse_graph(data: List[str]):
    graph = {}
    for line in data:
        if ":" in line:
            name, outputs = line.split(":")
            graph[name.strip()] = outputs.split()
    return graph


def solve(data: List[str]):
    graph = parse_graph(data)
    must_visit = {"dac": 1, "fft": 2}
    full_mask = sum(must_visit.values())
    memo = {}

    def count(node, mask):
        if node == "out":
            return 1 if mask == full_mask else 0
        key = (node, mask)
        if key not in memo:
            memo[key] = sum(
                count(nxt, mask | must_visit.get(nxt, 0))
                for nxt in graph.get(node, [])
            )
        return memo[key]

    return count("svr", 0)


def get_test_data():
    return """
svr: aaa bbb
aaa: fft
fft: ccc
bbb: tty
tty: ccc
ccc: ddd eee
ddd: hub
hub: fff
eee: dac
dac: fff
fff: ggg hhh
ggg: out
hhh: out
"""
