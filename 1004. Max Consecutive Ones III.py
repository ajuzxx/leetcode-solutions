class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0
        best = k
        result = 0

        for right in range(len(nums)):
            if nums[right] == 0:
                if k == 0 :
                    while nums[left] == 1:
                        left+=1
                    left+=1
                    
                else:
                    k-=1
                    result = max(result,right - left + 1)
            else:
                result = max(result,right - left + 1)
        return result



                    
        