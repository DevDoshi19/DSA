from collections import deque


class Solution:

    def toposort(self, adj, indegree):
        queue = deque()

        for i in range(len(adj)):
            if indegree[i] == 0:
                queue.append(i)

        result = []

        while queue:
            u = queue.popleft()
            result.append(u)

            for adjNode in adj[u]:
                indegree[adjNode] -= 1

                if indegree[adjNode] == 0:
                    queue.append(adjNode)

        return result if len(result) == len(adj) else []

    def sortItems(self, n, m, group, beforeItems):

        # Step 1: Assign separate groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Step 2: Create graphs
        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n

        group_graph = [[] for _ in range(m)]
        group_indegree = [0] * m

        # Avoid duplicate group edges
        group_edges = set()

        # Step 3: Build graphs
        for i in range(n):
            for prev in beforeItems[i]:

                item_graph[prev].append(i)
                item_indegree[i] += 1

                prevGroup = group[prev]
                currGroup = group[i]

                if prevGroup != currGroup:
                    if (prevGroup, currGroup) not in group_edges:
                        group_edges.add((prevGroup, currGroup))
                        group_graph[prevGroup].append(currGroup)
                        group_indegree[currGroup] += 1

        # Step 4: Topological sort
        itemOrder = self.toposort(item_graph, item_indegree)
        groupOrder = self.toposort(group_graph, group_indegree)

        if not itemOrder or not groupOrder:
            return []

        # Step 5: Group items according to item topological order
        groupToItemOrder = {i: [] for i in range(m)}

        for item in itemOrder:
            groupToItemOrder[group[item]].append(item)

        # Step 6: Construct final result using group order
        result = []

        for g in groupOrder:
            result.extend(groupToItemOrder[g])

        return result if len(result) == n else []