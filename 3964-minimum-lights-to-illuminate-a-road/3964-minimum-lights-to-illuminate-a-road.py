class Solution:
    def minLights(self, lights: list[int]) -> int:
        
        outstanding = 0
        maxx = - 1 
        minn = - 1
        plots = []
        n = len(lights)
        for i, light in enumerate(lights): 
            if light > 0:
                if light >= i:
                    plots = []
                if outstanding:
                    outstanding = max(0, outstanding - light)
                    if outstanding:
                        print("Unconvered land:" , i + 1, outstanding) 
                        plots.append(outstanding)
                        # New plot of un-illuminated area 
                        outstanding = 0
                maxx = max(maxx - 1, min(n - 1, light))
                continue
           
            if maxx > 0: 
                print("Max Used: ", i + 1)
                maxx -= 1
            else:           
                outstanding += 1
            
        print(plots)
        if outstanding:
            plots.append(outstanding)

        count = 0
        for plot in plots:
            count += (plot // 3) + 1 if plot % 3 != 0 else plot // 3

        return count 
        