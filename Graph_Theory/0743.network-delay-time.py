import heapq
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        dist = [1000000] * (n + 1)
        dist[k] = 0
        pq = [(0, k)]
        adj = [[] for _ in range(n + 1)]
        for u, v, w in times: adj[u].append((v, w))
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]: continue
            for v, w in adj[u]:
                if dist[v] > dist[u] + w:
                    dist[v] = dist[u] + w
                    heapq.heappush(pq, (dist[v], v))
        ans = max(dist[1:])
        return ans if ans != 1000000 else -1

'''
使用 dijkstra 算法求出 dist 后取最大值即可
按最大值走一定能抵达任意节点
'''
