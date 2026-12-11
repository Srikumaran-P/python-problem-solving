class Solution(object):
    def isAnagram(self, s, t):
        if len(s)!=len(t):
            return False
        for i in s:
            s_count=s.count(i)
            t_count=t.count(i)
            if s_count!=t_count:
                return False
        
        
        else:
            return True
        

        
