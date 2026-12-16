class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        dic = Counter(nums)
        majority =[]
        formula = len(nums)//3
        res = []
        for val,count in dic.items():
            if count > formula:
                res.append(val)
        return res
