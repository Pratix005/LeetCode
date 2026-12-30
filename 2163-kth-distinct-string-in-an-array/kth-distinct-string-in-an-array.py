class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        temp = []
        for i in arr:
            if arr.count(i) == 1:
                temp.append(i)
            if len(temp) >= k:
                return temp[k-1]

        return ""
            