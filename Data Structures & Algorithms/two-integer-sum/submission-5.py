class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ele = {}
        for i in range(len(nums)):
            x = target - nums[i]
            if x in ele:
                return [ele[x], i]
            else:
                ele[nums[i]] = i
        return ele