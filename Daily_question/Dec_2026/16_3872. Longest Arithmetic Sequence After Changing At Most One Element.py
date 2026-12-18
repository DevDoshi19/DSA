from typing import List

## apporch is we first try to calculate the longest arithmetic subarray by extending an existing arithmetic subarray by changing 1 endpoint. Then we try to merge left and right arithmetic subarrays by changing nums[i] for each i in range(1, n - 1).

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 3:
            return n

        result = 3
        length = 2

        # Extend an existing arithmetic subarray by changing 1 endpoint
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                length += 1
            else:
                length = 2
            result = max(result, min(n, length + 1))

        # Merge left and right arithmetic subarrays by changing nums[i]
        # the main thing is that we need to check the gap between nums[i-1] and nums[i+1] is even or not. If it is odd then we can't change nums[i] to make it arithmetic. If it is even then we can change nums[i] to (nums[i-1] + nums[i+1]) // 2 and check the left and right arithmetic subarrays.
        # then we calculate the length of the left and right arithmetic subarrays and add 1 for the changed element. Then we update the result with the maximum length.
        for i in range(1, n - 1):
            gap = nums[i + 1] - nums[i - 1]
            if gap % 2 != 0:
                continue

            d = gap // 2
            if nums[i] == nums[i - 1] + d:
                continue

            left = 1
            for j in range(i - 1, 0, -1):
                if nums[j] - nums[j - 1] != d:
                    break
                left += 1

            right = 1
            for j in range(i + 1, n - 1):
                if nums[j + 1] - nums[j] != d:
                    break
                right += 1

            result = max(result, left + 1 + right)

        return result
