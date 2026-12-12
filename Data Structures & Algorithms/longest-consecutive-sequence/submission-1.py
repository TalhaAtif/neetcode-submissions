class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        snums = set(nums)
        for i in snums:
            if i-1 not in snums:
                length = 1
                while i + length in snums:
                    length+=1
                longest = max(longest, length)

        return longest