class Solution:

    def encode(self, strs: List[str]) -> str:
        s1 = ""
        for s in strs:
            s1 = s1 + str(len(s)) + "x" + s
        return s1
        
    def decode(self, s: str) -> List[str]:
        s2 = []
        while s != "":
            num = ""
            for c in s:
                if c != "x":
                    num += c
                else:
                    break
            l = len(num) + 1
            if num != "":
                num = int(num)
            else:
                num = 0
            s2.append(s[l:l + num])
            s = s[l+num:]
        return s2
