class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        resdict = defaultdict(list)
        for word in strs:
            key = [0] * 26
            for ch in word:
                key[ord(ch) - 97] += 1
            resdict[tuple(key)].append(word)
        return [value for value in resdict.values()]