# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        ans = 0
        def dfs(root):
            nonlocal ans
            if root == None: return
            if root.left == None and root.right == None:
                ans += root.val
                return
            if root.left:
                root.left.val += root.val * 10
                dfs(root.left)
            if root.right:
                root.right.val += root.val * 10
                dfs(root.right)
        dfs(root)
        return ans

'''
我们可以把累加动作都放在叶子节点
做 dfs
'''
