class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        cnt = 0
        max = 0
        for i in range(0, len(nums)):
            if nums[i] == 1:
                cnt = cnt + 1
            elif nums[i] == 0:
                cnt = 0
            if cnt > max:
                max = cnt
        return max
        