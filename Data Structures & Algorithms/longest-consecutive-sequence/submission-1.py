class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        ordered = sorted(nums)
        max_length = 1
        length = len(nums)
        if length == 0:
            return 0
        curr_length = 1
        for i in range(length):
            if i == 0:
                continue
            if (ordered[i] == (ordered[i-1] + 1)):
                curr_length += 1
            elif ordered[i] == ordered[i-1]:
                continue
            else:
                curr_length = 1
            if curr_length > max_length:
                max_length = curr_length
        return max_length
        