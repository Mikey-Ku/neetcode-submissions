class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l = 0
        r = 1
        shortest = float('inf')
        best = ""

        table = {}
        for val in t:
            if val not in table:
                table[val] = 0
            table[val] += 1

        for r in range(len(s)):
            if s[r] in table:
                table[s[r]] -= 1
                if all(val <= 0 for val in table.values()):
                    while all(val <= 0 for val in table.values()):
                        if r-l < shortest:
                            shortest = r-l
                            best = s[l:r+1]
                            
                        if s[l] in table:
                            table[s[l]] += 1
                        l += 1
        return best