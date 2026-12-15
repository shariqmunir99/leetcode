from collections import deque

class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:

        def isTopLeft(i, j, n = len(land), m = len(land[0])):
            return land[i][j] and ((i - 1 < 0 or not land[i-1][j]) and (j - 1 < 0 or not land[i][j-1]))

        
        def isBottomRight(i, j, n = len(land), m = len(land[0])):
            return land[i][j] and ((i + 1 >= n or not land[i+1][j]) and (j + 1 >= m or not land[i][j+1]))

        def isValidStart(k, l, i, j):
            return i >= k and j >= l

        
        # Initialize an empty queue
        ans = []
        temp_ans = deque()
        for i in range(len(land)):
            for j in range(len(land[i])):
                
                if isTopLeft(i, j) and isBottomRight(i,j):
                    ans.append([i, j, i, j])
                    continue
                
                if isTopLeft(i, j):
                    temp_ans.append((i,j))
                    print(f"Top Left Corner: [{i} , {j}] ")

                
                if isBottomRight(i, j):
                    left_end = temp_ans[0]
                    right_end = temp_ans[-1]

                    k, l = right_end[0], right_end[1]  

                    if isValidStart(right_end[0], right_end[1], i ,j):
                        k, l = temp_ans.pop()
                    elif isValidStart(left_end[0], left_end[1], i ,j):
                        k, l = temp_ans.popleft()
                    
                    ans.append([k, l, i, j])
                    print(f"Bottom Right Corner: [{i} , {j}] ")


        return ans