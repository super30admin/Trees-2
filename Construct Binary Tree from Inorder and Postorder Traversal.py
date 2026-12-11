#Problem 1

# Create the root node using the last element of postorder.
# Find the index mid of the root value in inorder.
# Recursively build the left subtree using inorder[0:mid] and postorder[0:mid].
# Recursively build the right subtree using inorder[mid+1:] and postorder[mid:-1].
# Return the root node.

#T: O(n^2)
#S: O(n)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        if not inorder:
            return None

        root = TreeNode(postorder[-1])
        mid = inorder.index(postorder[-1])

        root.left = self.buildTree(inorder[:mid], postorder[:mid])
        root.right = self.buildTree(inorder[mid+1:], postorder[mid:-1])

        return root