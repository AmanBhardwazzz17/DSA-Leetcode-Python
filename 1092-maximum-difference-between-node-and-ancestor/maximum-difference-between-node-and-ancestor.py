# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxAncestorDiff(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        ans = 0
        def dfs(node,minimum,maximum):
            nonlocal ans
            minimum = min(minimum,node.val)
            maximum = max(maximum,node.val)
            ans = max(ans,maximum - minimum)
            if node.left:
                dfs(node.left, minimum,maximum)
            if node.right:
                dfs(node.right,minimum,maximum)
        dfs(root,root.val,root.val)
        return ans


        