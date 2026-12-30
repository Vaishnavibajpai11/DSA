class Solution:
    def twoSum(self, arr: list[int], target: int) -> list[int]:
        seen = {}
        
        for i in range(len(arr)):
            complement = target - arr[i]
            
            if complement in seen:
                return [seen[complement], i]
                
            seen[arr[i]] = i
            
        return -1