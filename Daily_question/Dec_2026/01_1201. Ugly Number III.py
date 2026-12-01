import math
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # i = 1
        # count = 0
        # prev_num = i  
        # while count < n :
        #     if (i % a) == 0 or (i % b) == 0 or (i % c) == 0 :  
        #         count += 1
        #         prev_num = i 
            
        #     i+=1

        # return prev_num

        ab = math.lcm(a,b) 
        bc = math.lcm(b,c) 
        ac = math.lcm(a,c) 
        abc = math.lcm(a,b,c)
        
        def countUglyNumber(num,a,b,c):
            count = num//a + num//b + num//c - num//ab - num//bc - num//ac + num // abc 

            return count

        low = 1
        high = n * min(a,b,c) 
        result = high 
        while low <= high :
            mid = low+ (high-low) // 2 
            if (countUglyNumber(mid,a,b,c)) >= n :
                result = mid
                high = mid -1 
            else :
                low = mid +1 

        return result
        # binary search on answer 
        # cause we are finding the nth ugly number, we can find the range of ugly number by taking the min of a,b,c and multiply it with n, cause we know that nth ugly number will be less than or equal to n * min(a,b,c)
        # here we need to check the n number , like as we know we need to find count of ungly number till n . so for that we are search like 1 ,2,3,4,5,... n , so that why we are applying binary search on answer, and we are checking the count of ugly number till mid, if it is greater than or equal to n then we will move to left side of mid, else we will move to right side of mid.