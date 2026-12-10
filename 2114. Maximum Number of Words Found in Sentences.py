class Solution(object):
    def mostWordsFound(self, sentences):
        max_count=0
        for i in sentences:
            words=i.split()
            length=len(words)
            if length>max_count:
                max_count=length
        return max_count
