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
    memo = {}

    def count(node):
        if node == "out":
            return 1
        if node not in memo:
            memo[node] = sum(count(nxt) for nxt in graph.get(node, []))
        return memo[node]

    return count("you")


def get_test_data():
    return """
aaa: you hhh
you: bbb ccc
bbb: ddd eee
ccc: ddd eee fff
ddd: ggg
eee: out
fff: out
ggg: out
hhh: ccc fff iii
iii: out
"""
