class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={}
        for i,n in enumerate(nums):
            d[n]=i
        for a,b in operations:
            k=d[a]
            nums[k]=b
            d[b]=k
            del (d[a])
        return nums