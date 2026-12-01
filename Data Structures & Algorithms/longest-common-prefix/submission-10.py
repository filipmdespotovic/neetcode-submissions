class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        sol = ""
        ind = 0
        if len(strs) == 0:
            return sol

        while True:
            if ind >= len(strs[0]):              
                return sol
            c = strs[0][ind]
            for s in strs:
                if ind >= len(s) or c != s[ind]: 
                    return sol
            sol += c                            
            ind += 1