"""
CS3C, Assignment #4, lazy-delete binary tree
Stephanie Wang

This program implements a lazy delete binary search tree that works as the normal BST but
not physically delete nodes right away, it marks them deleted first.
It keeps the usual public methods and adds the deleted flag on each node in order to mark the nodes as removed.
The tree tracks two sizes which are visible data and data for all physical nodes. The printed output
not only shows the original tree layout but adds "(D)" next to the deleted nodes. All the nodes that are marked as
deleted will be physically removed with the method of collect_garbage.
"""


from bst import *


class LazyBinaryTreeNode(BinaryTreeNode):
    """
    This class defines a node used in the lazy delete version of the binary search tree.
    It adds a boolean deleted flag to the original version of BinaryTreeNode to check
    whether a node has been removed.
    The left and right child references stay the same, and property methods are used to
    get and set both data and deleted value.
    """


    def __init__(self, data, left_child=None, right_child=None, deleted: bool=False):
        self.data = data
        self.left_child = left_child
        self.right_child = right_child
        self._deleted = bool(deleted)   # adds deleted for true/false

    @property
    def data(self):
        return self._data

    @data.setter
    def data(self, data):
        self._data = data

    @property
    def deleted(self):
        return self._deleted

    @deleted.setter
    def deleted(self, deleted):
        self._deleted = bool(deleted)   # true/false

    def __str__(self):
        if self.deleted:
            return f"{self.data}(D)"    # for visually checking if a node has been marked deleted
        else:
            return str(self.data)

    def __repr__(self):
        return f"data={self.data}, lc={id(self.left_child)}," \
              f" rc={id(self.right_child)}, d = {self._deleted}"


class LazyBinarySearchTree(BinarySearchTree):
    """
    This class defines the lazy delete version of a binary search tree.
    It supports all public methods supported by BinarySearchTree. Instead
    of actually removing the node, it marks it as deleted and keeps
    in two sizes which are non-deleted nodes and size_physical for all nodes.
    When using find related methods, the deleted nodes will be ignored.
    The function collect_garbage can be used to physically remove all nodes that
    were marked as deleted.
    """


    TreeNode = LazyBinaryTreeNode

    def __init__(self, d=None):
        self._root = None
        self._size = 0
        self._size_physical = 0
        if d is not None:
            for i in d:
                self.insert(i)  # to build the tree by inserting each i

    @property
    def size_physical(self):
        return self._size_physical

    def insert(self, data):
        self._root = self._insert(self._root, data)

    def _insert(self, subtree_root, data):
        if subtree_root is None:
            self._size += 1
            self._size_physical += 1
            return self.TreeNode(data)

        if data == subtree_root.data:
            if subtree_root.deleted:
                subtree_root.deleted = False    # add back the marked nodes to the size
                self._size += 1
                return subtree_root
            raise BinarySearchTree.DuplicateDataError(f"data={data} already exists in tree")
        elif data < subtree_root.data:
            subtree_root.left_child = self._insert(subtree_root.left_child, data)
        else:
            subtree_root.right_child = self._insert(subtree_root.right_child, data)
        return subtree_root

    def remove(self, data):
        remove_point = self._find(data, self._root)
        if remove_point is None or remove_point.deleted:
            raise BinarySearchTree.NotFoundError
        remove_point.deleted = True # set the node's deleted attribute to be true
        self._size -= 1 # decrement the size

    def find(self, data):
        if self._root is None:
            raise BinarySearchTree.NotFoundError
        node = self._find(data, self._root)
        if node is None or node.deleted:
            raise BinarySearchTree.NotFoundError
        return node.data

    def _find(self, data, subtree_root):
        if subtree_root is None:
            return None
        if data == subtree_root.data:
            return subtree_root
        if data < subtree_root.data:
            return self._find(data, subtree_root.left_child)
        else:
            return self._find(data, subtree_root.right_child)

    def find_min(self):
        return self._find_min(self._root)

    def _find_min(self, subtree_root):
        if subtree_root is None:
            raise BinarySearchTree.EmptyTreeError

        try:
            return self._find_min(subtree_root.left_child)
        except BinarySearchTree.EmptyTreeError:
            if not subtree_root.deleted:
                return subtree_root.data
        return self._find_min(subtree_root.right_child)

    def find_max(self):
        return self._find_max(self._root)

    def _find_max(self, subtree_root):
        if subtree_root is None:
            raise BinarySearchTree.EmptyTreeError

        try:
            return self._find_max(subtree_root.right_child)
        except BinarySearchTree.EmptyTreeError:
            if not subtree_root.deleted:
                return subtree_root.data
        return self._find_max(subtree_root.left_child)

    def __str__(self):
        return f"size={self._size}\n" + self._str(self._root, 0)

    def __repr__(self):
        return f"repr: size={self._size}, size_physical={self._size_physical}\n" + self._str(self._root, 0)

    def __iter__(self, physical=False):
        return self._iter(self._root, physical)

    def _iter(self, subtree_root, physical):
        if subtree_root is None:    # if subtree is empty nothing happened
            return
        yield from self._iter(subtree_root.left_child, physical)    # left, nodes, right

        if physical or not subtree_root.deleted:    # only yield the node that is not deleted
            yield subtree_root.data
        yield from self._iter(subtree_root.right_child, physical)

    def collect_garbage(self):
        while True:
            removed_node = False
            for data in self.__iter__(physical=True):   # all nodes
                node = self._find(data, self._root)
                if node is not None and node.deleted:   # find the garbage to collect
                    BinarySearchTree.remove(self, data)
                    self._size += 1 # causing ValueError len >= 0
                    self._size_physical -= 1
                    removed_node = True
                    break   # remove node then traverse tree
            if not removed_node:
                return