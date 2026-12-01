def search_bst(root, target):
    if root is None:
        return False
    if root.val == target:
        return True
    if target < root.val:
        return search_bst(root.left, target)
    return search_bst(root.right, target)