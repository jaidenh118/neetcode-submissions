class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        results = defaultdict(list)

        for s in strs:
            sortedStrings = ''.join(sorted(s))
            results[sortedStrings].append(s)

        return list(results.values())