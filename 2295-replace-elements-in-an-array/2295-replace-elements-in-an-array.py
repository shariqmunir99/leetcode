class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        maP = {i: j for i,j in operations}
        parsed_map = {}

        # seen_values = {}
        # for key, value in maP.items():
        #     if key in seen_values.keys():
        #         parsed_map[seen_values[key]] = value
        #         seen_values[value] = seen_values.get(key)
        #     else:
        #         parsed_map[key] = value
        #         seen_values[value] = key

        # print(maP)
        # print(parsed_map)

        num_map = {j: i for i, j in enumerate(nums)}
        
        for key, val in operations:
            idx = num_map.get(key, -1)
            if idx != -1:
                num_map[val] = idx
                nums[idx] = val 
            
            
        return nums

