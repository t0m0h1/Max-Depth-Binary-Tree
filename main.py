# Maximum depth (nodes) of the tree
# full implementation of a binary tree with a function to calculate its maximum depth



# Class to represent a node in the binary tree
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class Tree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if not self.root:
            self.root = Node(value)
        else:
            self._insert_rec(self.root, value)

    def _insert_rec(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = Node(value)
            else:
                self._insert_rec(node.left, value)
        else:
            if node.right is None:
                node.right = Node(value)
            else:
                self._insert_rec(node.right, value)




def max_depth(tree, node):
    left, right = node.left, node.right

    if tree = None:
        return 0
    
    else:
        depth = 1 + max(max_depth(left), max_depth(right))
        return depth
    
    

if __name__ == "__main__":
    # Create a binary tree and insert nodes
    tree = Tree()
    values = [10, 5, 15, 3, 7, 12, 18]
    for value in values:
        tree.insert(value)

    # Calculate the maximum depth of the tree
    depth = max_depth(tree, tree.root)
    print(f"The maximum depth of the binary tree is: {depth}")