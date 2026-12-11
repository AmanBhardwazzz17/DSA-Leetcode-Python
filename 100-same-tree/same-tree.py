# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        # 1. Dono khali hai to same hai
        if not p and not q:
            return True
        # 2. Ek khali hai, ek nahi - structure alag hai
        if not p or not q:
            return False
        # 3. Value alag hai
        if p.val != q.val:
            return False
        # 4. Dono Side Check karo 
        return self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)
        