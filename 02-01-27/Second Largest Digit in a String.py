class Solution(object):
    def secondHighest(self, s):
        arr=[int(x) for x in s if x.isdigit() ]

        real=set(arr)
        ori=list(real)
        ori.sort()
        
        if len(real)>1:
            return ori[-2]
        else:
            return -1
