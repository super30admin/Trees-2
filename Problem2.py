# Time Complexity : O(m + n)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Initiate a global totalSum variable to keep track of total pathSum.
#          2. For each node, check if its a leaf node, if it is, add the node val to the currSum and add it to the total.
#          3. When its not a leaf node, recurse on its left and right subtree and add the current node value to the currSum



# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        self.totalSum = 0
        
        def pathSum(node, currSum):
            if not node:
                return

            if not node.left and not node.right:
                self.totalSum += (currSum * 10 + node.val)
                return
            
            pathSum(node.left, currSum * 10 + node.val)
            pathSum(node.right, currSum * 10 + node.val)
        pathSum(root,0)
        return self.totalSum

            

            
