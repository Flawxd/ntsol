# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if not root:
            return 0
        queue = []
        queue2 = []
        queue.append(root)
        res = 0
        while queue:
            v = queue.pop()
            print(q.val,p.val,v.val)
            if q.val < v.val and p.val < v.val:
                queue2.append(v.left)
            elif q.val > v.val and p.val > v.val:
                queue2.append(v.right)
            else:
                return v
            if not queue:
                while queue2:
                    queue.append(queue2.pop())

        return res

        