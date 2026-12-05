class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        cnt = 0
        result = 0
        left = 0
        right = 0
       
        seen = set()
       
       
        while right < len(s):
            if s[right] not in seen:
                seen.add(s[right])
                cnt += 1
                right += 1
                result = max(result, cnt)
            else:
                seen.remove(s[left])
                left += 1
                cnt -= 1
        return result

        