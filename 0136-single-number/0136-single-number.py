class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        xor=0

        for i in range(len(nums)):
            xor=xor^nums[i]
        return xor    
        