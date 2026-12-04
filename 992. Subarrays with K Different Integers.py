class Solution(object):
    def subarraysWithKDistinct(self, nums, k):
        def at_most(limit):
            if limit < 0:
                return 0

            left = 0
            collect = {}
            counter = 0

            for right in range(len(nums)):
                collect[nums[right]] = collect.get(nums[right],0) + 1

                while len(collect) > limit:
                    collect[nums[left]] -= 1
                    if collect[nums[left]] == 0:
                        del collect[nums[left]] 
                    left +=1
                counter += right - left + 1
            return counter
        return at_most(k) -  at_most(k-1)
        
        