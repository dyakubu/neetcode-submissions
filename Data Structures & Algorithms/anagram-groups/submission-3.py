class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)
        for word in strs:
            counter = self.freq(word)
            anagrams[counter].append(word)
        return [list(v) for v in anagrams.values()]


    def freq(self, word):
        counts = [0] * 26
        for char in word:
            counts[ord(char)-ord('a')] += 1
        return tuple(counts)
        