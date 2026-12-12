# Time Complexity : O(n^2)  #creating 2n new arrays for n nodes
# Space Complexity : o(n^2) 
# Did this code successfully run on Leetcode :Yes 

#Intution
#We maintain a running sum for each node level. 
#When we hit the leaf nodes. We will add the current running sum to the result.

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        self.res=0      #res should be global to find total
        self.helper(root,0)
        return self.res

    def helper(self, root, cursum):     #cursum should be local to every node/level
        #base
        if root==None:
            return
        if root.left==None and root.right==None:    #we hit the leaf, update res
            self.res+=cursum*10+root.val
            return

        #logic
        cursum=cursum*10+root.val
        self.helper(root.left,cursum)
        self.helper(root.right,cursum)
        #imaginary pop end of logic

