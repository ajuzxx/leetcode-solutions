class Solution:
    def sortColors(self, nums: list[int]) -> None:
        counts = {}
        for num in nums:
            counts[num] = counts.get(num,0)+1
        idx = 0
        for i in (0,1,2):
            for j in range(counts.get(i,0)):
                nums[idx] =i 
                idx+=1
            

        