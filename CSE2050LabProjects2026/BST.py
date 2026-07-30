#Alondra Martinez
#Collaborators: Isabella Thomas
#Lab 9

class BSTNode:
    def __init__(self, data, parent=None):
        self.data = data
        self.parent = parent
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, data):
        # if tree is empty, then new root
        if self.root is None:
            self.root = BSTNode(data)
        else:
            self._add_child(data, self.root)

    def _add_child(self, data, p_node):
        if data == p_node.data:
            return  # no duplicates

        # go left
        if data < p_node.data:
            if p_node.left:
                self._add_child(data, p_node.left)
            else:
                p_node.left = BSTNode(data, p_node)

        # go right
        else:
            if p_node.right:
                self._add_child(data, p_node.right)
            else:
                p_node.right = BSTNode(data, p_node)

    def get_max(self):
        if self.root is None:
            return None
        return self._get_right_child(self.root).data

    def _get_right_child(self, node):
        if node.right is None:
            return node
        return self._get_right_child(node.right)

    def get_min(self):
        if self.root is None:
            return None
        return self._get_left_child(self.root).data

    def _get_left_child(self, node):
        if node.left is None:
            return node
        return self._get_left_child(node.left)

    def traverse_in_order(self, node, traversed_data):
        if node is None:
            return

        # left, root, right
        self.traverse_in_order(node.left, traversed_data)
        traversed_data.append(node.data)
        self.traverse_in_order(node.right, traversed_data)

    def delete(self, data):
        if self.root:
            self.root = self._remove_node(data, self.root)

    def _remove_node(self, data, node):
        if node is None:
            return node

        # search for node
        if data < node.data:
            node.left = self._remove_node(data, node.left)

        elif data > node.data:
            node.right = self._remove_node(data, node.right)

        else:
            # case 1: no children (leaf)
            if node.left is None and node.right is None:
                return None

            # case 2: one child
            if node.left is None:
                return node.right

            if node.right is None:
                return node.left

            # case 3: two children
            predecessor = self._get_predecessor(node.left)
            node.data = predecessor.data
            node.left = self._remove_node(predecessor.data, node.left)

        return node

    def _get_predecessor(self, node):
        # rightmost node in left subtree
        if node.right:
            return self._get_predecessor(node.right)
        return node


if __name__ == "__main__":
    BST = BinarySearchTree()

    # nuggets lineup # NUGGETS MENTIONED # 5280 # MILE HIGH CITY
    # jokic 15
    # murray 27
    # gordon 50

    random_data = [15, 27, 50, 8, 1, 20, 30]

    for data in random_data:
        BST.insert(data)

    print("Testing Max...")
    assert BST.get_max() == 50
    print("PASSED!")

    print()
    print("Testing Min...")
    assert BST.get_min() == 1
    print("PASSED!")

    print()
    print("Testing In-order Traversal...")
    traversed_data = []
    BST.traverse_in_order(BST.root, traversed_data)
    assert traversed_data == [1, 8, 15, 20, 27, 30, 50]
    print("PASSED!")

    print()
    print("Testing Deletion of root node with two child...")
    BST.delete(15)

    traversed_data = []
    BST.traverse_in_order(BST.root, traversed_data)
    assert traversed_data == [1, 8, 20, 27, 30, 50]
    print("PASSED!")

    print()
    print("Checking new root after deletion...")
    assert BST.root.data in [8, 20]  # depending on the predecessor choice
    print("VERIFIED!")