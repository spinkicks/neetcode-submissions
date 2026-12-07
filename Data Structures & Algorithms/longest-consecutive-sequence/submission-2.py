class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        ordered = sorted(nums)
        max_length = 1
        curr_length = 1

        for i in range(1, len(ordered)):
            if ordered[i] == ordered[i - 1]:
                continue
            elif ordered[i] == ordered[i - 1] + 1:
                curr_length += 1
                max_length = max(max_length, curr_length)
            else:
                curr_length = 1

        return max_length
        