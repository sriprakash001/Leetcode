class Solution:
    def countSegments(self, s: str) -> int:
        if s == "":
            return 0
        s = s.split(" ")
        count = 0
        for i in s:
            if i != "":
                count += 1
        return count
