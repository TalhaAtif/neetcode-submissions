class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        snums = set(nums)
        for i in snums:
            curr = i
            if curr-1 not in snums:
                length = 0
                while curr in snums:
                    length+=1
                    curr+=1
                longest = max(longest, length)

        return longest