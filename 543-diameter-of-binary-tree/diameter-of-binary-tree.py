# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.ans = 0
        def dfs(node):
            if not node:
                return 0
            # 1. Dono side ki height lao
            left = dfs(node.left)
            right = dfs(node.right)
            # 2. Is node se guzarne wala rasta
            self.ans = max(self.ans, left + right)
            return 1 + max(left,right)
        # 3. Upar ko height bhej do       
        dfs (root)
        return self.ans

        