class Solution:
    def isValidBST(self, root: TreeNode | Node) -> bool:

        def validate(curr, min_val, max_val):
            if curr is None:
                return True

            if not (min_val < curr.val < max_val):
                return False

            return (
                validate(curr.left, min_val, curr.val)
                and validate(curr.right, curr.val, max_val)
            )

        return validate(root, float("-inf"), float("inf"))