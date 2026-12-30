class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        seen = []
        non_distinct = []
        for s in arr:
            if s not in seen:
                seen.append(s)
            else:
                non_distinct.append(s)
        
        ans = ""
        final = []
        for i,s in enumerate(seen):
            if s not in non_distinct:
                final.append(s)

        if k <= len(final):
            ans = final[k - 1]
        

        return ans