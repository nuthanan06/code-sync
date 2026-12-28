from collections import deque

class Codec:
    def serialize(self, root):
        if not root:
            return "N"

        vals = []
        seen = deque([root])

        while seen:
            node = seen.popleft()
            if node == "N":
                vals.append("N")
            else:
                vals.append(str(node.val))
                seen.append(node.left or "N")
                seen.append(node.right or "N")

        return ",".join(vals)

    def deserialize(self, data):
        vals = data.split(",")
        if vals[0] == "N":
            return None

        root = TreeNode(int(vals[0]))
        queue = deque([root])
        i = 1

        while queue:
            node = queue.popleft()

            if vals[i] != "N":
                node.left = TreeNode(int(vals[i]))
                queue.append(node.left)

            if vals[i + 1] != "N":
                node.right = TreeNode(int(vals[i + 1]))
                queue.append(node.right)

            i += 2

        return root