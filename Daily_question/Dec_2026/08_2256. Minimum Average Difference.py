class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 1 :
            return 0 
        # prefix = [0] * (n+1) 
        # suffix = [0] * (n+1) 
        # for i in range(1,n+1):
        #     prefix[i] = prefix[i-1]+nums[i-1]
            
        # for i in range(n-1,-1,-1):
        #     suffix[i] = suffix[i+1] + nums[i]
            
        # index = None
        # diff = float("inf")

        # for i in range(1,n+1):
        #     left_div = prefix[i]//i
        #     if i == n :
        #         right_div = 0 
        #     else:
        #         right_div = suffix[i]//(n-i)
        #     abs_diff = abs(left_div - right_div)
        #     if abs_diff < diff :
        #         index = i - 1
        #         diff = abs_diff

        # return index

        total_sum = sum(nums)
        
        left_sum = 0
        min_diff = float("inf")
        best_index = 0
        
        for i, num in enumerate(nums):
            left_sum += num
            left_avg = left_sum // (i + 1)
            
            if i == n - 1:
                right_avg = 0
            else:
                right_sum = total_sum - left_sum
                right_avg = right_sum // (n - 1 - i)
            
            abs_diff = abs(left_avg - right_avg)
            
            if abs_diff < min_diff:
                min_diff = abs_diff
                best_index = i
                
        return best_index