class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num = set(nums)
        longn = 0

        for i in num:
            if i-1 not in num:
                temp = 1
                while i+temp in num:
                    temp += 1
                longn = max(longn, temp)

        return longn
