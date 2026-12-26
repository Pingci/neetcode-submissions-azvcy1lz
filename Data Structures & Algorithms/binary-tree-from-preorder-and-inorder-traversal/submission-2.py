# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        indexMap = {}

        for i, num in enumerate(inorder):
            indexMap[num] = i

        i = 0

        def dfs(l, r):
            nonlocal i

            if l > r:
                return None

            root = TreeNode(preorder[i])
            i += 1

            mid = indexMap[root.val]

            root.left = dfs(l, mid - 1)
            root.right = dfs(mid + 1, r)

            return root

        return dfs(0, len(inorder) - 1)        