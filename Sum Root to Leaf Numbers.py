#Problem 2

# Start the dfs from the root with an initial number of 0.
# Define a recursive dfs function that takes the current node and the accumulated number so far.
# Update the accumulated number: num = num * 10 + cur.val.
# If the current node is a leaf (no children), return the accumulated number.
# Otherwise, recursively process both children and return the sum of their results.

#T: O(n)
#S: O(h) Where n is the number of nodes and h is the height of the given tree.

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        def dfs(curr, acc_num):
            if not curr:
                return 0

            acc_num = 10 * acc_num + curr.val

            if not curr.left and not curr.right:
                return acc_num

            return dfs(curr.left, acc_num) + dfs(curr.right, acc_num)

        return dfs(root, 0)