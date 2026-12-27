class Solution:
    def trafficSignal(self, timer: int) -> str:
        
        # match timer:
        #     case 0:
        #         return "Green"
        #     case 30:
        #         return "Orange"
        #     case x if x > 30 and x <= 90:
        #         return "Red"
        #     case _:
        #         return "Invalid"
        
        if timer > 30 and timer <= 90:
            return "Red"
        
        if timer == 0:
            return "Green"
        
        if timer == 30:
            return "Orange"

        return "Invalid"
        