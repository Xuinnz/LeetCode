class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = 0
        max2 = 0
        for i in nums:
            if max1 < abs(i):
                max2 = max1
                max1 = abs(i)
            elif max2 < abs(i):
                max2 = abs(i)
        return max1 * max2 * 10**5
            
