from typing import List

class Solution:
    def two_sum(self, nums: List[int], target: int) -> List[int]:
        # Brute Force: TC = O(n^2), SC = O(n) 
        # indices = []
    
        # for i in range(len(nums)):
        #     for j in range(i + 1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             indices.append(i)
        #             indices.append(j)
        #     return indices
    
        hashmap = {}
    
        for i, num in enumerate(nums):
            complement = target - num
    
            if complement in hashmap:
                return [hashmap[complement], i]
    
            hashmap[num] = i
        return []    

sol = Solution()
print(sol.two_sum([3, 4, 5, 6], 9))
print(sol.two_sum([3, 4, 5, 6], 10))