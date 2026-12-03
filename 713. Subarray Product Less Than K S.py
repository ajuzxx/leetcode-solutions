class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        left = 0
        product = 1
        counter = 0
        for right in range(len(nums)):
            product *= nums[right]
            if product < k:
                counter += right - left + 1
            else :
                while product >= k and left <= right:
                    product //= nums[left]
                    left+=1
                counter+= right - left + 1
        return counter



        