# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        n, cur = 0, head
        while cur:
            n += 1
            cur = cur.next
        dummy = ListNode(0, head)
        step = 1
        while step < n:
            cur = dummy.next
            tail = dummy
            while cur:
                left = cur
                right = self.split(left, step)
                cur = self.split(right, step)
                tail = self.merge(left, right, tail)
            step *= 2
        return dummy.next

    def split(self, head, n):
        if not head: return None
        for _ in range(n - 1):
            if not head.next: break
            head = head.next
        second = head.next
        head.next = None
        return second

    def merge(self, left, right, tail):
        while left and right:
            if left.val <= right.val:
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next
            tail = tail.next
        tail.next = left or right
        while tail.next: tail = tail.next
        return tail

'''
思路： 采用自底向上的归并排序。先统计链表长度，从 step = 1 开始，每次将相邻两个长度为 step 的子链表切分并合并，再接回原链表。每轮结束后将 step 翻倍，直到整个链表有序。

时间复杂度： O(n log n)，共 log n 轮，每轮遍历链表 O(n)。

空间复杂度： O(1)，采用迭代实现，仅使用常数个辅助指针，无递归栈开销。
'''
