class Solution:
    def maximumDifference(self, nums: list[int]) -> int:
        minimum = nums[0]
        max_diff = -1
        for i in range(1, len(nums)):
            diff = nums[i]-minimum

            if diff > 0 and diff > max_diff:
                max_diff = diff
            if nums[i] < minimum:
                minimum = nums[i]
        return max_diff
