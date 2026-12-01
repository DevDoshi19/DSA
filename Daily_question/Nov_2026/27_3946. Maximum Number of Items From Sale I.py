from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        value = [1] * n

        for i in range(n):
            for j in range(n):
                if i != j and items[j][0] % items[i][0] == 0:
                    value[i] += 1

        k = min(range(n), key=lambda i: items[i][1])
        min_price = items[k][1]

        if min_price > budget:
            return 0

        dp = [-1] * (budget + 1)
        dp[0] = 0

        for i in range(n):
            if i == k:
                continue

            price = items[i][1]

            for c in range(budget, price - 1, -1):
                if dp[c - price] != -1:
                    dp[c] = max(
                        dp[c],
                        dp[c - price] + value[i]
                    )

        ans = 0

        for c in range(budget - min_price + 1):
            if dp[c] == -1:
                continue

            remaining = budget - c - min_price

            total = (
                dp[c]
                + value[k]
                + remaining // min_price
            )

            ans = max(ans, total)

        for c in range(budget - min_price + 1, budget + 1):
            ans = max(ans, dp[c])

        return ans