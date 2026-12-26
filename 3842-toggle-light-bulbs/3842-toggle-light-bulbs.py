class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        yo = [0] * 101
        for bulb in bulbs:
            if not yo[bulb]:
                yo[bulb] = 1
            else:
                yo[bulb] = 0
        
        bulbs = []
        for idx, val in enumerate(yo):
            if val > 0:
                bulbs.append(idx)
        
        return bulbs