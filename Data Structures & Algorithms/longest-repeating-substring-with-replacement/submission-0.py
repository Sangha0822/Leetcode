class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        right = 0

        dic = {}
        result = 0
        most_frequent = 0
        while right < len(s):
            letter = s[right]
            if letter not in dic:
                dic[letter] = 1
            else:
                dic[letter] += 1
            most_frequent = max(most_frequent, dic[letter])
            
            if (right - left + 1) - most_frequent > k:
                dic[s[left]] -= 1
                left += 1
            result = max(result, right - left + 1)
            right += 1
        return result
