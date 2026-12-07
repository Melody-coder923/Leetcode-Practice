class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0
        seen=set(nums)
        res=1
        count=0
        for num in seen:
            if num-1 not in seen:
                count=1
                while num+1 in seen:
                    count+=1
                    num=num+1
            res=max(res,count)

        return res