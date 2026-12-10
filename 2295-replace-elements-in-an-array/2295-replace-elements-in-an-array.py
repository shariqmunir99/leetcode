class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        

        num_map = {j: i for i, j in enumerate(nums)}
        
        for key, val in operations:
            idx = num_map.get(key, -1)
            if idx != -1:
                num_map[val] = idx
                nums[idx] = val 
            
            
        return nums

