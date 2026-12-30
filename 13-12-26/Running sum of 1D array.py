class Solution(object):
    def runningSum(self, nums):
        sum=0
        val=[]
        for i in range(len(nums)):
            sum=sum+nums[i]
            val.append(sum)
        return val
         
        
