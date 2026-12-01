from collections import deque

def level_order_traversal(root):
    if root is None:
        return []
    result = []
    queue = deque([root])

    while queue:
        current = queue.popleft()
        result.append(current.val)
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)

    return result