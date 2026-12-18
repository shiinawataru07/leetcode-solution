class Solution:
    def solveQueries(self, nums: List[int], queries: List[int]) -> List[int]:
        n = len(nums)
        dist = [n] * n
        last = dict()
        for i in range(2 * n):
            num = nums[i % n]
            if num in last:
                j = last[num]
                d = i - j
                dist[i % n] = min(dist[i % n], d)
                dist[j % n] = min(dist[j % n], d)
            last[num] = i
        return [dist[i] if dist[i] < n else -1 for i in queries]


'''
思路： 使用哈希表 last 记录每个元素最近一次出现的下标。通过取模遍历两次数组，处理循环数组首尾相接的情况。每次遇到相同元素时，计算两个下标之间的距离，并同时更新两者的最小距离。最后根据 queries 返回对应结果，若最小距离仍为 n，则返回 -1。

时间复杂度： \(O(n+q)\)，其中 \(n\) 为数组长度，\(q\) 为查询次数。

空间复杂度： \(O(n)\)，用于存储哈希表和最小距离数组，不计返回结果。
'''
