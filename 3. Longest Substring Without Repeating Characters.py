class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        
        collect = set()
        best = 0

        for right in range(len(s)):
            if s[right] not in collect:
                collect.add(s[right])
                best = max(best,len(collect))
            else:
                while s[left] != s[right]:
                    collect.remove(s[left])
                    left+=1
                left+=1
        return best





        