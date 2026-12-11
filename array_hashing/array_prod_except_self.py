from typing import List

def product_except_self(nums: List[int]) -> List[int]:
    # res= []

    # for i in range(len(nums)):
    #     prod = 1
    #     for j in range(len(nums)):
    #         if i == j:
    #             continue
    #         prod = prod * nums[j]
    #     res.append(prod)

    # return res

    res = [1] * len(nums)

    prefix = 1
    for i in range(len(nums)):
        res[i] = prefix
        prefix *= nums[i]

    suffix = 1
    for i in range(len(nums) - 1, -1, -1):
        res[i] *= suffix
        suffix *= nums[i]

    return res

print(product_except_self([1, 2, 4, 6]))