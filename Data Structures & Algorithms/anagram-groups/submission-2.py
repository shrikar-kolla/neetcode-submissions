class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        result = defaultdict(list)

        for s in strs:
            freq = [0] * 26
            for c in s:
                index = ord(c) - ord('a')
                freq[index] += 1
            
            key = tuple(freq)

            result[key].append(s)
        

        return list(result.values())
                
                
        