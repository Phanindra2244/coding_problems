class Solution:
    def secondHighest(self, s: str) -> int:
        l=[]
        for j in s:
            if j not in "abcdefghijklmnopqrstuvwxyz":
                l.append(j)
        l=list(map(int,l))
        k=set(l)
        l=list(k)
        max_v=0
        c=0
        if(len(l)<1):
            return -1
        while(c<1):
            max_v=max(l)
            l.remove(max_v)
            c=c+1
        if(len(l)>=1):
            return(max(l))
        else:
            return(-1)