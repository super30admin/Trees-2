"""
Given two integer arrays inorder and postorder where inorder is the inorder traversal of a binary tree and postorder is the postorder traversal of the same tree, construct and return the binary tree.

Input: inorder = [9,3,15,20,7], postorder = [9,15,7,20,3]
Output: [3,9,20,null,null,15,7]
Example 2:

Input: inorder = [-1], postorder = [-1]
Output: [-1]

Time Complexity: O(n)
Space Complexity: O(n)
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        self.postorderidx = len(postorder) - 1
        self.hashmap = {}
        for i in range(len(inorder)):
            self.hashmap[inorder[i]] = i

        def helper(postorder, start, end):
            if start > end:
                return None
            rootval = postorder[self.postorderidx]
            rootidx = self.hashmap[rootval]
            self.postorderidx -= 1
            node = TreeNode(rootval)
            node.right = helper(postorder, rootidx + 1, end)
            node.left = helper(postorder, start, rootidx - 1)
            return node
        return helper(postorder, 0, len(inorder) - 1)
