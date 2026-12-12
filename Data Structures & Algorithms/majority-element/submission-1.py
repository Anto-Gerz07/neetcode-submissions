class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = 0
        ele = nums[0]
        for i in nums:
            if (i == ele):
                count += 1
            elif (i != ele):
                count -= 1
                if (count == 0):
                    ele = i
                    count = 1

        return ele