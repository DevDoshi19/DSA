class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        i = 0 
        count = 0
        while i < n :
            if hamsters[i] == "H" :
                if i+1< n and hamsters[i+1] == "." :
                    i+=3 
                    count += 1
                
                elif i-1 >= 0 and hamsters[i-1] == "." :
                    i+=1 
                    count +=1
                else:
                    return -1

            else:
                i+=1 
            
        return count
            
        