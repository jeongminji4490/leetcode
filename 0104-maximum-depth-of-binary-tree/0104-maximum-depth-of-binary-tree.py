# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import math

from collections import deque

# DFS
class Solution:
	def maxDepth(self, root: TreeNode | None) -> int:
		if root is None:
			return 0
			
		left_depth = self.maxDepth(root.left)
		right_depth = self.maxDepth(root.right)
		
		return max(left_depth, right_depth) + 1

# BFS
# class Solution:
# 	def maxDepth(self, root: TreeNode | None) -> int:
# 		if root is None:
# 			return 0
			
# 		queue = deque([root])
# 		depth = 0
		
# 		while queue:
# 			depth += 1
			
# 			for _ in range(len(queue)):
# 				curr = queue.popleft()
				
# 				if curr.left:
# 					queue.append(curr.left)
# 				if curr.right:
# 					queue.append(curr.right)
					
# 		return depth
        
            

        