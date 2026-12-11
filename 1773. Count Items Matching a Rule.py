class Solution(object):
    def countMatches(self, items, ruleKey, ruleValue):
        count=0
        for i in items:
            if ruleKey =="type":
                index=0
            elif ruleKey=="color":
                index=1
            elif ruleKey=="name":
                index=2
            if i[index]==ruleValue:
                count+=1
        return count

        
