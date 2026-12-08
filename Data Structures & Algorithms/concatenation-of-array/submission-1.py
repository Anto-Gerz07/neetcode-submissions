class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        ans = list()
        for i in 2*nums:
            ans.append(i)
        
        return ans