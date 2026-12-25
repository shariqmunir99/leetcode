class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        

        if n >= 4 and presses >= 3:
            return 8

        if n >= 3 and presses == 2: 
            return 7

        if n >= 4 and presses == 1:
            return 4

        if presses == 1:
            return n + presses 
            
        if presses < 1:
            return 1

        if presses >= n:
            return 2 ** n

        # statuses = set()


        # def Toggle(i):
        #     if i == 0:
        #         return 1
        #     else:
        #         return 0

        # def PressButton(state, button):
        #     start = 0
        #     inc = 1

        #     if button == 2:
        #         start = 1
        #         inc = 2
            
        #     if button == 3:
        #         inc = 2
            
        #     if button == 4:
        #         inc = 3
            
        #     newState = state[0::]
        #     for i in range(start, n, inc):
        #         newState[i] = Toggle(state[i])

        #     return newState

        # def recurse(parent, state, presses):
        #     if presses == 0:
        #         statuses.add(tuple(state))
        #         return
                 
        #     recurse(1, PressButton(state, 1), presses - 1)

        #     recurse(2, PressButton(state, 2), presses - 1)
             
        #     recurse(3, PressButton(state, 3), presses - 1)

        #     recurse(4, PressButton(state, 4), presses - 1)

        
        # recurse(-1, [1] * n, presses)

        # print(sorted(statuses))

        # return len(statuses)
