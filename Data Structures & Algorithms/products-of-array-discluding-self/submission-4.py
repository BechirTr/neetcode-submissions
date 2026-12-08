class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        zero_count = nums.count(0)
        if zero_count > 1:
            return [0] * len(nums)
            
        p = 1
        res_1 = [1] * len(nums)
        for i in range(1,len(nums)):
            p *= nums[i-1]
            res_1[i] = p
    
        res_2 = [1] * len(nums)
        for j in range(len(nums)-2, -1, -1):
            res_2[j] = res_2[j+1] * nums[j+1]
     
        res = []
        for i in range(len(nums)):
            res.append(res_1[i]*res_2[i])
        return res
        
            
            
