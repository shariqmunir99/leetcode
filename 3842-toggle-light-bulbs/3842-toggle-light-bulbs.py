class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        yo = [False] * 101
        for bulb in bulbs:
            yo[bulb] = not yo[bulb]
        
        bulbs = []
        for idx, val in enumerate(yo):
            if val:
                bulbs.append(idx)
        
        return bulbs