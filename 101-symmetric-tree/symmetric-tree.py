# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        # Root ke left aur right ko compare karenge
        def check(left,right):
            # 1. Dono None hai -> Symmetric hai
            if left == None and right == None:
                return True
            # 2. Ek None hai, dusra nahi -> Symmetric nahi hai
            if left == None or right == None:
                return False
            # 3. Value alag hai -> Symmetric nahi hai
            if left.val != right.val:
                return False
            # 4. Mirror check - ulta compare
            return check(left.left,right.right) and check(left.right,right.left)
        # Pehli call - Root ke Left subtree vs Right subtree ko mirror check ke liye bhejo
        return check(root.left,root.right)