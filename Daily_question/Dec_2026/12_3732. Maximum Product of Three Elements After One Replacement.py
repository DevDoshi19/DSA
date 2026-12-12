from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # O(nlogO)
        # new_num = [abs(num) for num in nums]
            
        # new_num.sort()
        # n = len(nums)
        # max1 = new_num[n-1]
        # max2 = new_num[n-2]

        # # if max1 < 0 :
        # #     if max2 < 0 :
        # #         return (max1 * max2 ) * (10**5)
        # #     else:
        # #         return (max1 * max2) * (10**5 * -1) 

        # return (max1 * max2)* (10**5)

        # O(n) -> single pass function 
        first = second = 0 

        for i in range(len(nums)):
            num = abs(nums[i])

            if num > first :
                second = first 
                first = num
            elif num> second :
                second = num
            
        return first * second * 10**5