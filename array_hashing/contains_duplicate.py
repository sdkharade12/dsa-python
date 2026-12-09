from typing import List
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashset = set()

        for num in nums:
            if num in hashset:
                return True
            hashset.add(num)
        return False

sol = Solution()

print(sol.hasDuplicate([1, 2, 3, 1]))
print(sol.hasDuplicate([1, 2, 3, 4]))