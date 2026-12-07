# Hierholzer's algorithm and eulerian path/circuit

from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        degrees = defaultdict(int)
        for start, end in pairs:
            graph[start].append(end)
            degrees[start] += 1
            degrees[end] -= 1
        start_node = pairs[0][0]
        for i in degrees:
            if degrees[i] == 1:
                start_node = i
                break
        ans = []
        def construct(node):
            while graph[node]:
                next_node = graph[node].pop()
                construct(next_node)
                ans.append((node, next_node))
        construct(start_node)
        return ans[::-1]