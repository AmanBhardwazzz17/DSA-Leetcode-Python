# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        # 1. Base Case - Pattern 1 ka pehla rule
        if not root:
            return None
        # 2. Apna Kaam - Swap kar do
        root.left,root.right = root.right,root.left
        # 3. Recursion - Left aur Right pe same kaam
        self.invertTree(root.left)
        self.invertTree(root.right)
        # 4. Return
        return root
        