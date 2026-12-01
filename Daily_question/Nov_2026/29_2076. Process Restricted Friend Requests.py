class Solution:
    def __init__(self):
        self.parent = []
        self.size = []

    def find(self, node):
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])

        return self.parent[node]

    def union(self, u, v):
        pu = self.find(u)
        pv = self.find(v)

        if pu == pv:
            return

        if self.size[pu] < self.size[pv]:
            self.parent[pu] = pv
            self.size[pv] += self.size[pu]

        else:
            self.parent[pv] = pu
            self.size[pu] += self.size[pv]

    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

        self.parent = [i for i in range(n)]
        self.size = [1] * n

        result = []

        for u, v in requests:
            rootU = self.find(u)
            rootV = self.find(v)

            canBeFriends = True

            if rootU != rootV:
                for x, y in restrictions:
                    rootX = self.find(x)
                    rootY = self.find(y)

                    if (
                        (rootX == rootU and rootY == rootV)
                        or
                        (rootX == rootV and rootY == rootU)
                    ):
                        canBeFriends = False
                        break

            if canBeFriends:
                self.union(u, v)

            result.append(canBeFriends)

        return result