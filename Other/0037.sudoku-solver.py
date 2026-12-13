class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxs = [[set() for _ in range(3)] for _ in range(3)]
        empty_pos = []
        for i, row in enumerate(board):
            for j, b in enumerate(row):
                if b == '.': empty_pos.append((i, j))
                else:
                    x = int(b)
                    rows[i].add(x)
                    cols[j].add(x)
                    boxs[i // 3][j // 3].add(x)
        get_candidates = lambda i, j: 9 - len(rows[i] | cols[j] | boxs[i // 3][j // 3])
        empty_heap = [(get_candidates(i, j), i, j) for i, j in empty_pos]
        heapify(empty_heap)
        def dfs() -> bool:
            if not empty_heap: return True
            _, i, j = heappop(empty_heap)
            candidates = 0
            for x in range(1, 10):
                if x in rows[i] or x in cols[j] or x in boxs[i // 3][j // 3]: continue
                board[i][j] = digits[x]
                rows[i].add(x)
                cols[j].add(x)
                boxs[i // 3][j // 3].add(x)
                if dfs(): return True
                rows[i].remove(x)
                cols[j].remove(x)
                boxs[i // 3][j // 3].remove(x)
                candidates += 1
            heappush(empty_heap, (candidates, i, j))
            return False
        dfs()

'''
思路： 采用 DFS + 回溯算法，使用集合分别记录每行、每列和每个九宫格中已出现的数字，快速判断数字是否合法。
利用最小堆优先选择候选数字较少的空格进行搜索，减少搜索分支。若填入数字后无法得到合法解，则撤销操作并回溯，直到所有空格填满。

时间复杂度： \(O(9^k\log(k+1))\)，其中 \(k\) 为空格数量，每个空格最多尝试 9 个数字，堆操作需要对数时间。

空间复杂度： \(O(k)\)，主要为递归调用栈和最小堆的开销。

'''
