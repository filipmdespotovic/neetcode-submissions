class Solution:
    def get_key(self, s: str) -> str:
        array = [i-i for i in range(0, 26)]
        for c in s:
            array[ord(c) - ord('a')] += 1
        return str(array)

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sol = []
        dictionary = {}
        for s in strs:
            key = self.get_key(s)
            if key not in dictionary:
                dictionary[key] = [s]
            else:
                dictionary[key].append(s)

        newList = []
        for v in dictionary.values():
            newList.append(v)

        return newList