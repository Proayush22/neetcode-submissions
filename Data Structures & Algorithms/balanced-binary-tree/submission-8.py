# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        #global variable balanced, tells if the tree is balanced
        balanced = [True]

        # want to create a dfs function that goes through the height of the tree to check if it is balanced at each node
        def dfs(root):
            if not root:
                return 0

            right_height = dfs(root.right)
            if balanced[0] == False:
                return 0
            left_height = dfs(root.left)

            if abs(right_height - left_height) > 1 :
                balanced[0] = False
                return 0
            
            #return height of the current node int he dfs
            return 1 + max(right_height, left_height)

        dfs(root)
        return balanced[0]

            