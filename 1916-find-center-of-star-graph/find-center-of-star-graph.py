class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        count = {}

        for i in edges:
            for j in i:
                count[j] = count.get(j, 0) + 1

        for key, value in count.items():
            if value == len(edges):
                return key