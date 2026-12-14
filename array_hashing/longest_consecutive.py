from typing import List

class Solution:
    def longest_consecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        longest = 0

        for num in num_set:
            if num - 1 not in num_set:
                length = 1

                while num + length in num_set:
                    length += 1

                longest = max(longest, length)

        return longest
        
sol = Solution()
print(sol.longest_consecutive([0,3,2,5,4,6,1,1]))