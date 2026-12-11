class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        replacePntr = 0
        for i in range(len(nums)):
            if nums[i] != val:
                temp = nums[i]
                nums[i] = nums[replacePntr]
                nums[replacePntr] = temp
                replacePntr += 1

        return replacePntr