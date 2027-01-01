class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        idx_map = {}
        for i, num in enumerate(nums):
            # check if num diff already in map
            d = target - num
            if d in idx_map:
                return [idx_map[d], i]
            idx_map[num] = i
        return None