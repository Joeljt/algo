"""按层序构造二叉树。vals 里的 None 表示该位置没有结点。"""


def build_tree(node_cls, vals: list):
    if not vals or vals[0] is None:
        return None
    root = node_cls(vals[0])
    queue = [root]
    i = 1
    while i < len(vals):
        node = queue.pop(0)
        if vals[i] is not None:
            node.left = node_cls(vals[i])
            queue.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = node_cls(vals[i])
            queue.append(node.right)
        i += 1
    return root
