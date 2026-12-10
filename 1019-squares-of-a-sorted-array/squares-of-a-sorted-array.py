class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0]*n
        left,right = 0,n-1
        w = n-1
        while left <= right:
            l_p = abs(nums[left] ** 2)
            r_p = abs(nums[right] ** 2)
            if l_p >= r_p:
                res[w] = l_p
                left += 1
            else:
                res[w] = r_p
                right -= 1
            w-=1
        return res
