from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        met = {}
        for i, num in enumerate(nums):
            if target - num not in met:
                met[num] = i
            else:
                return [met[target-num], i]


if __name__ == '__main__':
    s = Solution()
    print(s.twoSum([2, 7, 11, 15], 9))
    print(s.twoSum([3, 2, 4], 6))
    print(s.twoSum([3, 3], 6))
