# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        # Queue me (node,number) rakhenge.
        q = deque([(root,0)])
        max_width = 0
        while q:
            #Is level ka phela aur aakhrano
            first = q[0][1]
            last = q[-1][1]
            max_width = max(max_width,last - first + 1)
            for _ in range(len(q)):
                node,num = q.popleft()
                if node.left:
                    q.append((node.left,2*num + 1))
                if node.right:
                    q.append((node.right,2*num + 2))
        return max_width

        