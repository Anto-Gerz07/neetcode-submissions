class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = ""
        if (len(strs) == 1):
            return strs[0]
        if ("" in strs):
            return ""

        for i in range(len(strs[0])):
            for j in strs[1:]:
                try:
                    if j[i] != strs[0][i]:
                        return res
                except:
                    return res
            res += strs[0][i]
        return res