class Solution_RECURSION:
    def lengthOfLIS(self, nums: list[int]) -> int:
        # recursive approach : 
        n = len(nums)
        def solve(index,prev):
            if index >= n :
                return 0 

            if prev == -1 or nums[index] > nums[prev] : 
                take = 1 + solve(index+1,index)
            else:
                take = 0 
            skip = solve(index+1,prev)
            return max(take,skip)

        return solve(0,-1)
    
class Solution_MEMO:
    def lengthOfLIS(self, nums: list[int]) -> int:
        # adding memo :
        n = len(nums)
        dp = [[-1]*(n+1) for _ in range(n)]
        def solve(index,prev):
            if index >= n :
                return 0 

            if dp[index][prev+1] != -1:
                return dp[index][prev]

            if prev == -1 or nums[index] > nums[prev] : 
                take = 1 + solve(index+1,index)
            else:
                take = 0 
            skip = solve(index+1,prev)
            dp[index][prev] =  max(take,skip)
            return dp[index][prev]

        return solve(0,-1)

class Solution_WITH_DP:
    def lengthOfLIS(self, nums: list[int]) -> int:
        # dp 
        n = len(nums)
        dp = [[0]*(n+1) for _ in range(n+1)]

        for index in range(n - 1, -1, -1):
            for prev in range(index - 1, -2, -1):

                skip = dp[index + 1][prev + 1]

                take = 0
                if prev == -1 or nums[index] > nums[prev]:
                    take = 1 + dp[index + 1][index + 1]

                dp[index][prev + 1] = max(take, skip)

        return dp[0][0]

class Solution_DP_WITH_SPACE:
    def lengthOfLIS(self, nums: list[int]) -> int:
        #dp with space optimization 
        n = len(nums)
        last = [0]*(n+1)

        for index in range(n - 1, -1, -1):
            curr = [0]*(n+1)
            for prev in range(index - 1, -2, -1):

                skip = last[prev + 1]

                take = 0
                if prev == -1 or nums[index] > nums[prev]:
                    take = 1 + last[index + 1]

                curr[prev + 1] = max(take, skip)

            last = curr.copy()

        return last[0]

class Solution_DP_BOTTOMUP:
    def lengthOfLIS(self, nums: list[int]) -> int:
# bottom up dp 
        n = len(nums)
        maxLIS = 1
        dp = [1]* n 
        for i in range(n):
            for j in range(i):
                if nums[i]>nums[j]:
                    dp[i] = max(dp[j]+1,dp[i])
                    maxLIS = max(maxLIS,dp[i])
                
        return maxLIS