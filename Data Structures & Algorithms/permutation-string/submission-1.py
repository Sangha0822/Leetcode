class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # are the characters unique? I assume not so..
        size = len(s1)
        if len(s2) < size: #there can not be an answer for this edge case
            return False
        
        left = 0
        right = 0
        
        dic = {}
        for char in s1:
            if char in dic:
                dic[char] += 1
            else:
                dic[char] = 1

        result_dic = {}
        while right < len(s2):
            if s2[right] not in result_dic:
                result_dic[s2[right]] = 1
            else:
                result_dic[s2[right]] += 1

            if right - left + 1 > size:
                result_dic[s2[left]] -= 1
                if result_dic[s2[left]] == 0:
                    result_dic.pop(s2[left])
                left += 1
            
            if result_dic == dic:
                return True
            right += 1
        return False
                
                 
