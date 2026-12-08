class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: list[list[int]]) -> list[list[int]]:
        edges = [e + [i] for i, e in enumerate(edges)]
        edges.sort(key=lambda e: e[2])
        def kruskal(skip = -1, force = -1):
            parent = list(range(n))
            size = [1] * n
            def find(x):
                if parent[x] != x: parent[x] = find(parent[x])
                return parent[x]
            def union(x, y):
                x, y = find(x), find(y)
                if x == y: return False
                if size[x] < size[y]: x, y = y, x
                parent[y] = x
                size[x] += size[y]
                return True
            total, cnt = 0, 0
            if force != -1:
                union(edges[force][0], edges[force][1])
                total += edges[force][2]
                cnt += 1
            for i, (u, v, w, idx) in enumerate(edges):
                if i == skip or i == force: continue
                if union(u, v):
                    total += w
                    cnt += 1
                if cnt == n - 1: break
            return total if cnt == n - 1 else float('inf')
        base = kruskal()
        critical, pseudo = [], []
        for i in range(len(edges)):
            idx = edges[i][3]
            if kruskal(skip = i) > base:
                critical.append(idx)
            elif kruskal(force = i) == base:
                pseudo.append(idx)
        return [critical, pseudo]


'''
我们使用 kruskal 算法可以求出一个图的 MST
求出 MST 后我们枚举每一条边
若删除这条边后无法构建 MST 或生成的 MST 与先前 MST 权值不同，则说明这条边是关键边
否则强制选择该边，看该边能否生成 MST，如果能那么是伪关键边
总时间复杂度为 O(m^2 alpha(n)) 空间复杂度为 O(m+n)
'''
