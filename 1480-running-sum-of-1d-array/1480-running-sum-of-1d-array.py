class Solution:
    def runningSum(self,arr):
        prefix = []
        total = 0

        for num in arr:
            total += num
            prefix.append(total)

        return prefix

obj = Solution()
arr = [1,2,3,4]
prefix = obj.runningSum(arr)
print(prefix)