import heapq
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
        heapq.heapify(heap)
        dummy = cur = ListNode(0)
        while heap:
            _, i, node = heapq.heappop(heap)
            cur.next = node
            cur = cur.next
            if node.next: heapq.heappush(heap, (node.next.val, i, node.next))
        return dummy.next

'''
思路
使用最小堆维护每个链表当前未处理的头节点。每次弹出堆顶最小节点，将其接入结果链表，并将该节点的下一个节点加入堆中，直到堆为空。

注意：堆中使用 (node.val, i, node)，其中 i 用于避免节点值相同时直接比较 ListNode 对象。
复杂度
设 N 为所有链表的节点总数，k 为链表数量。
- 时间复杂度：O(k + N log k)，初始化遍历 k 个链表，每个节点入堆、出堆各一次，堆大小最多为 k（k ≥ 2）。
- 空间复杂度：O(k)，最小堆最多存储 k 个节点。
'''
