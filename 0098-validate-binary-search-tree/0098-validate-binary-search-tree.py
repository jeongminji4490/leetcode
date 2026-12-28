# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
	def isValidBST(self, root: TreeNode | Node) -> bool:
		if root is None:
			return True
			
		queue = deque([(root, float("-inf"), float("inf"))])
		
		while queue:
			curr, min_val, max_val = queue.popleft()
			
			if not (min_val < curr.val < max_val):
				return False
				
			if curr.left is not None:
				queue.append((curr.left, min_val, curr.val))
			if curr.right is not None:
				queue.append((curr.right, curr.val, max_val))
				
		return True
