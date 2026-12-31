class Solution:
    def canChange(self, start: str, target: str) -> bool:
        n = len(start)
        i = j = 0
        while True:
            while i < n and start[i] == '_':
                i += 1
            while j < n and target[j] == '_':
                j += 1
            if i == n or j == n:
                return i == n and j == n   # 两边棋子数必须一样
            if start[i] != target[j]:
                return False               # 相对顺序不同
            if start[i] == 'L' and i < j:
                return False               # L 不能往右走
            if start[i] == 'R' and i > j:
                return False               # R 不能往左走
            i += 1
            j += 1