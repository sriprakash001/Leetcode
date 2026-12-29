class Solution:
    def countSegments(self, s: str) -> int:
      
        s = s.split(" ")
        count = 0
        for i in s:
            if i != "":
                count += 1
        return count
