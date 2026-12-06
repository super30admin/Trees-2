class Solution:
    def sumNumbers(self, root):
        # I start from the root and build the number as I move down the tree.
        # At each node, I multiply the current number by 10 and add the node's value.
        # When I reach a leaf node, I add that number to the total sum.

        def dfs(node, current_sum):
            if not node:
                return 0

            current_sum = current_sum * 10 + node.val

            if not node.left and not node.right:
                return current_sum

            return (dfs(node.left, current_sum) +
                    dfs(node.right, current_sum))

        return dfs(root, 0)


# Time Complexity: O(n) - We visit each node once.
# Space Complexity: O(h) - The recursive call stack depends on the height of the tree.