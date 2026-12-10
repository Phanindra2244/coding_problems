class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        ns=sum(nums)
        ds=len(nums)
        n=0
        c=0
        l=[]
        for i in nums:
            n+=i
            c=c+1
            ns=ns-i
            ds=ds-1
            if c!=0 and ds!=0:
                ans=abs(floor(n/c)-floor(ns/ds))
            else:
                if c==0:
                    ans=abs(floor(ns/ds))
                else:
                    ans=abs(floor(n/c))
            l.append(floor(ans))
        fa=l.index(min(l))
        return fa