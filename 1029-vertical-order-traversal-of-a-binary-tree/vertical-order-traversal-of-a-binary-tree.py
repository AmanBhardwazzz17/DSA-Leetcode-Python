# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#from collections import deque, defaultdict
class Solution:
    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []
        #col -> list of (row,val)
        cols = defaultdict(list)
        q = deque ([(root,0,0)]) #node,row,col

        while q:
            node,row,col = q.popleft()
            cols[col].append((row,node.val))
            if node.left:
                q.append((node.left,row + 1, col - 1))
            if node.right:
                q.append((node.right,row + 1, col + 1))
        ans = []
        # col ka left se right sort karna hai (-1,0,1,2)
        for col in sorted(cols.keys()):
            # phele row se sort,for value se sort
            cols[col].sort()
            # sirf value chahiye , row nhi
            ans.append([val for row,val in cols[col]])
        return ans