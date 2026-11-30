class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)

        result = max(piles)
        while left <= right:
            mid = (left + right) // 2
            cnt = 0
            for i in range(len(piles)):
                pile = piles[i]
                cnt += pile // mid
                if pile % mid != 0:
                    cnt += 1
            if cnt <= h:
                if result > mid:
                    result = mid
                right = mid-1
            else:
                left = mid + 1
        return result
