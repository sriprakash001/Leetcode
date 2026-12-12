class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = [[]]
        for num in nums:
            temp =[]
            for subset in res:
                new_sub = subset + [num]
                temp.append(new_sub)
            res += temp
        return res