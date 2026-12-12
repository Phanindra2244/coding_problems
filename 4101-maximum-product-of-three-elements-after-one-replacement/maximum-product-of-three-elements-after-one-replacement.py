class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        pn=[]
        for i in nums:
            if i<0:
                pn.append(i*(-1))
            else:
                pn.append(i)
        tn=pn.copy()
        tn.sort()
        max_lis=[]
        while(len(max_lis)<2):
            max_lis.append(tn.pop())
        a=max_lis[0]
        b=max_lis[1]
        p=a*b*(10**5)
        return (p)
