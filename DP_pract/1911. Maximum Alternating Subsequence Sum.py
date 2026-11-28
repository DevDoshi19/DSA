"""
The alternating sum of a 0-indexed array is defined as the sum of the elements at even indices minus the sum of the elements at odd indices.

For example, the alternating sum of [4,2,5,3] is (4 + 5) - (2 + 3) = 4.
Given an array nums, return the maximum alternating sum of any subsequence of nums (after reindexing the elements of the subsequence).

A subsequence of an array is a new array generated from the original array by deleting some elements (possibly none) without changing the remaining elements' relative order. For example, [2,7,4] is a subsequence of [4,2,3,7,2,1,4] (the underlined elements), while [2,4,2] is not.

Example 1:

Input: nums = [4,2,5,3]
Output: 7
Explanation: It is optimal to choose the subsequence [4,2,5] with alternating sum (4 + 5) - 2 = 7.
Example 2:

Input: nums = [5,6,7,8]
Output: 8
Explanation: It is optimal to choose the subsequence [8] with alternating sum 8.
Example 3:

Input: nums = [6,2,1,2,4,5]
Output: 10
Explanation: It is optimal to choose the subsequence [6,1,5] with alternating sum (6 + 5) - 1 = 10.
 

Constraints:

1 <= nums.length <= 105
1 <= nums[i] <= 105
"""

from typing import List

class Solution:
    def solve(self,index,nums,memo,flag):
        if index >= len(nums):
            return 0 

        skip = self.solve(index+1,nums,memo,flag)
        if memo[index][flag] != -1 :
            return memo[index][flag]

        val = nums[index]
        if not flag:
            val = -val

        take = self.solve(index+1,nums,memo,not flag) + val 

        memo[index][flag] =  max(skip,take)
        return memo[index][flag]

    def maxAlternatingSum(self, nums: List[int]) -> int:
        n = len(nums)
        memo = [[-1] * 2 for _ in range(n)]
        return self.solve(0,nums,memo,True)

# dp : what this telling is , 1 means the odd one and 0 means even one 
# so when we take , and if len is even so we need to take i-1 of odd , casue the length whould be even , but when we skip , the length would be same as even so we will take even 

class Solution2:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        n =  len(nums)
        dp = [[0]*2 for _ in range(n+1)]

        for i in range(1,n+1):
            # take and skip of max (when it's even so we need to - and if odd then + )
            dp[i][0] = max(dp[i-1][1] - nums[i-1],dp[i-1][0]) # if even 
            dp[i][1] = max(dp[i-1][0] + nums[i-1],dp[i-1][1]) # if odd


        return max(dp[n][0],dp[n][1])

# space optimization 
class Solution3:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        n =  len(nums)
        prev0 = 0
        prev1 = 0 

        for i in range(1,n+1):
            
            prev0 = max(prev1 - nums[i-1],prev0) # if even 
            prev1 = max(prev0 + nums[i-1],prev1) # if odd


        return max(prev0,prev1)