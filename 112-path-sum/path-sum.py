# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        # 1. Agar tree hi khali hai
        if not root:
            return False
        # 2. Agar leaf hai, to check karo bacha hua target iske barabar hai kya?
        if not root.left and not root.right:
            return targetSum == root.val
        # 3. Nahi to left aur right me bacha hua target dhoondo
        bacha = targetSum - root.val
        return self.hasPathSum(root.left,bacha) or self.hasPathSum(root.right,bacha)
        