class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        n = len(pairs)
        pairs.sort(key=lambda x:x[0])
        dp= [1] * n 

        for i in range(1,n):
            a1,b1 = pairs[i]
            for j in range(i):
                a2,b2 = pairs[j] 
                if b2 < a1 :
                    dp[i] = max(dp[i],dp[j]+1)

        return dp[n-1]

        # this is simple lis version where we track, how much till i index we got the < value for j , at start we know that every pair has it's own max length which is 1, then we find if for i index , how many j is < and then added in to dp[i]