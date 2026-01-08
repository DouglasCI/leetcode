from imports import *


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        hashmap = {}

        for i in range(n):
            currentNum = nums[i]
            complement = target - currentNum

            if complement in hashmap:
                return [i, hashmap[complement]]
            if currentNum not in hashmap:
                hashmap[currentNum] = i

        return []
