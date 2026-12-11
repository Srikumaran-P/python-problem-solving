class Solution(object):
    def getConcatenation(self, nums):
        arr=[]
        for i in range(len(nums)):
            arr.append(nums[i])
        
        arr.extend(nums)

        return arr
        
