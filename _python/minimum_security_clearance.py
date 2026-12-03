"""Minimum Security Clearance Level for Graph Traversal

Find the smallest clearance level permitting travel from source to destination.
Input: n nodes numbered 0..n-1; directed edges (from_node, to_node, clearance).
A traveler with level C may use edges whose required clearance is <= C.
Output: the minimum nonnegative clearance, or None if no route exists.
Assumptions: source == destination requires clearance 0. Parallel edges and
cycles are allowed; endpoints are valid. Constraints: 1 <= n <= 10_000,
0 <= edges <= 100_000; clearance levels are nonnegative integers.
Examples:
    n=3, edges=[(0, 1, 4), (1, 2, 2), (0, 2, 7)], source=0, destination=2 -> 4.
    n=2, edges=[], source=0, destination=1 -> None.
Optional extension: each edge also carries a nonnegative travel cost. Among
routes permitted by the minimum necessary clearance, return minimum total cost
along with that clearance. No extension implementation is required.
"""

from __future__ import annotations
import heapq
from collections import defaultdict


def minimum_clearance(n: int, edges: list[tuple[int, int, int]], source: int,
                      destination: int) -> int | None:
    if (source == destination):
        return 0
    # initialize node to edges table for ease of lookup
    my_edges = defaultdict(list)
    for src, dst, cost in edges:
        my_edges[src].append((dst, cost))

    # initialize heap and perform dikjstra's
    clearance_heap = []
    min_clear = [float("inf")] * n

    heapq.heappush(clearance_heap, (0, source))
    while len(clearance_heap) > 0:
        current_cost, smallest = heapq.heappop(clearance_heap)

        if smallest == destination: 
            return current_cost

        if (current_cost >= min_clear[smallest]):
            # skip/filter larger cost
            continue
        else:
            min_clear[smallest] = current_cost
            

        for dst, cost in my_edges[smallest]:
            # don't bother with replacing, larger costs will get filtered out
            heapq.heappush(clearance_heap, (max(current_cost, cost), dst))
        

    return None if min_clear[destination] == float("inf") else min_clear[destination]


print(minimum_clearance(3, [(0, 1, 4), (1, 2, 2), (0, 2, 7)], 0, 2))
print(minimum_clearance(2, [], 0, 1))
print(minimum_clearance(2, [], 0, 0))

# TODO: Clarifying questions
# is the graph valid? are all edges referencing real nodes?

# TODO: Approach / invariant
# this feels like a BFS type problem, if we didn't have to worry about clearance levels we would just use BFS to find the shortest path.
# in this case though our constraint isn't the shortest path, it's to find minimum clearance. we could prehaps use a modified form of dijkstra's algorithm.
# instead of defining a min heap based on distance as we do in dijkstra we can define a min heap based on clearance
# we expand the boundary of our exploration by always taking the node with the lowest clearance, expanding, and potentially "relaxing" the min clearance of nodes visited

# TODO: Complexity
# O((E+V)lgV)

# TODO: Edge cases
# if the graph is single node then 0
# graph has no edges or valid path from source to destination
# graph edges are all zero clearance
