# Time Complexity : O(m + n)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Start from the last index of postorder to find the root of the tree and store the inorder index value pair in a hashmap for quick lookup.
#          2. For each value from the post order, look up the index for that node in the inorder and everything to the left of it is the left subtree and right is right subtree for that node.
#          3. Recurse for each node in the postorder to form the left and right subtree of each node. Recurse right first since post order store left,right, root.


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        self.idx = len(postorder) - 1
        self.inMap = {val:i for i, val in enumerate(inorder)}

        def dfs(start, end):
            if start > end:
                return
            
            rootVal = postorder[self.idx]
            self.idx -= 1
            rootIdx = self.inMap[rootVal]

            root = TreeNode(rootVal)

            root.right = dfs(rootIdx + 1, end)
            root.left = dfs(start, rootIdx - 1)

            return root
        
        return dfs(0, len(inorder) - 1)