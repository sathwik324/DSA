class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        n = len(nums)  
        p = 0 
        q = 0 
        for i in range(0,n) : 
            if nums[i] > 0 :
                p = p + 1 
            elif nums[i] < 0 :
                q = q + 1 
        if p > q :
            return p 
        else :
            return q    
                    