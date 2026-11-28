from typing import List


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        freq = [0] * (n + 1)
        for factor, price in items:
            freq[factor] += 1

        free_count = [0] * (n + 1)
        for f in range(1, n + 1):
            for multiple in range(f, n + 1, f):
                free_count[f] += freq[multiple]

            free_count[f] -= 1

        min_price = min(price for factor, price in items)

        if min_price > budget:
            return 0

        items.sort(key=lambda x: x[1])

        ans = 0
        remaining = budget

        for factor, price in items:

            if price >= 2 * min_price:
                break

            capacity = free_count[factor]

            copies = min(capacity, remaining // price)

            ans += copies * 2
            remaining -= copies * price

        ans += remaining // min_price

        return ans