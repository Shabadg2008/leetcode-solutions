class Solution:
    def twoSum(self, nums: list[int], target: int):
        value = []
        for i, num in enumerate(nums):
            ans = target - num
            if ans in value:
                return value.index(ans), i
            else:
                value.append(num)

            
