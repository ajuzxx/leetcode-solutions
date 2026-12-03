class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        sumi = 0
        best = float('inf')

        for right in range(len(nums)):
            sumi +=nums[right]
  

            while sumi>= target:
                best = min(best,right-left+1)
                sumi -= nums[left]
                left+=1
        if best == float('inf'):
            return 0
        return best


        