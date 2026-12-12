class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        sCounts = {}

        tCounts = {}

        for c in s.lower():
            if c.isalpha():
                sCounts[c] = sCounts.get(c, 0) + 1
        
        for d in t.lower():
            if d.isalpha():
                tCounts[d] = tCounts.get(d, 0) + 1

        return sCounts == tCounts