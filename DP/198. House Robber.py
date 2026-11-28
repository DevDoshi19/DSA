from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]

        # n = len(nums)
        # dp = [0]*n
        # dp[0] = nums[0]
        
        # for i in range(1,n):
        #     if i > 1:
        #         take = nums[i] + dp[i-2]
        #     else:
        #         take = nums[i]

        #     not_take = dp[i-1]
        #     dp[i] = max(take,not_take)

        # return dp[-1]

        prev2 = nums[0]
        prev1 = max(nums[0],nums[1])
        for i in range(2,len(nums)):
            take = nums[i] + prev2
            not_take = prev1

            prev2 = prev1
            prev1 = max(take,not_take)

        return prev1 