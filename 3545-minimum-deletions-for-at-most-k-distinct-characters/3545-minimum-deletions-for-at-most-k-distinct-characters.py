class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        seen = [0] * 26
        
        for c in s:
            seen[ord(c) - 97] += 1
        
        seen.sort(reverse=True)
        
        return sum(seen[k:])

        



        
        