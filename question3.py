class Node:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def min_service_centers(root):
    cameras = 0

    def dfs(node):
        nonlocal cameras

        # State 2: covered
        if not node:
            return 2

        left = dfs(node.left)
        right = dfs(node.right)

        # If any child needs a camera
        if left == 0 or right == 0:
            cameras += 1
            return 1  # has camera

        # If any child has a camera
        if left == 1 or right == 1:
            return 2  # covered

        # Needs camera
        return 0

    if dfs(root) == 0:
        cameras += 1

    return cameras


# -------- TEST TREE --------
root = Node(0)
root.left = Node(0)
root.right = Node(0)
root.right.right = Node(0)

print("Minimum service centers required:", min_service_centers(root))
