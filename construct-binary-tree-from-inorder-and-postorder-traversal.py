# Time Complexity : O(n^2)  #creating 2n new arrays for n nodes
# Space Complexity : o(n) 
# Did this code successfully run on Leetcode :Yes 

#Intution
#Postorder's last element will be the root. 
#By finding that in the in-order, we can know where and how to partition. 
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        if not postorder or not inorder:
            return None
        root_val=postorder[-1]
        root=TreeNode(root_val)
        mid=inorder.index(root_val)                                                          #n -calls

        root.left = self.buildTree(inorder[:mid],postorder[:mid])                            #n -calls
        root.right = self.buildTree(inorder[mid+1:],postorder[mid:len(postorder)-1])         #n -calls

        return root