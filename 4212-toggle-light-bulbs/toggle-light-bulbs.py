class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        l=[]
        d={}
        for i in bulbs:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for i in d:
            if(d[i]%2!=0):
                l.append(i)
        return (sorted(l))