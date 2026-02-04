"""
AVL tree starter code
Copyright 2019 Zibin Yang

CS3C, Assignment #5, AVL Tree
Stephanie Wang

This program adds AVL to the BST code from bst.py. The class AvlTreeNode stores the height for each nodes,
and after every insert or delete the tree checks for imbalance and fixes it using the proper rotations.
The purpose of this program is to keep the tree height balance and small while still following BST rules.

"""


from bst import *


class AvlTreeNode(BinaryTreeNode):
    """
    This class extends the normal BinaryTreeNode by giving each node a height value, which starts
    at height 0 and the empty tree height will be -1.
    """


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.height = 0

    @property
    def height(self):
        return self._height

    @height.setter
    def height(self, height):
        self._height = height

    def __repr__(self):
        return super().__repr__() + f", height={self.height}"

    @property
    def child_heights(self):
        # If there's a child, even if it's just one node, its height is 0.  so
        # if there's no child, the height should be -1.
        left_height = self.left_child.height if self.left_child else -1
        right_height = self.right_child.height if self.right_child else -1
        return left_height, right_height

    def adjust_height(self):
        self.height = 1 + max(self.child_heights)


class AvlTree(BinarySearchTree):
    """
    This class builds on the BST by adding the AVL implementation and logic. After
    inserting or removing the node, it updates the height of the subtree and checks if
    the tree is balanced or heavy on one side. Based on the result, it performs the
    rotations to balance out the tree.
    """


    # Override TreeNode, which is used in BinarySearchTree._insert() to create
    # a new node
    TreeNode = AvlTreeNode

    # Height of the tree, which is the height of root if it's not empty
    @property
    def height(self):
        if self._root:
            return self._root.height
        else:
            return -1

    def _insert(self, subtree_root, data):
        subtree_root = super()._insert(subtree_root, data)
        subtree_root.adjust_height()
        subtree_root = self._rotate(subtree_root)
        return subtree_root

    def _rotate_right(self, subtree_root):
        lc = subtree_root.left_child
        subtree_root.left_child = lc.right_child
        lc.right_child = subtree_root
        subtree_root.adjust_height()
        lc.adjust_height()
        return lc

    def _rotate_left(self, subtree_root):
        rc = subtree_root.right_child
        subtree_root.right_child = rc.left_child
        rc.left_child = subtree_root
        subtree_root.adjust_height()
        rc.adjust_height()
        return rc

    def _rotate(self, subtree_root):
        left_height, right_height = subtree_root.child_heights
        diff = left_height - right_height

        if diff > 1:    # left heavy
            lc = subtree_root.left_child
            lc_l, lc_r = lc.child_heights
            if lc_l >= lc_r:
                return self._rotate_right(subtree_root)
            else:
                subtree_root.left_child = self._rotate_left(lc)
                return self._rotate_right(subtree_root)

        if diff < -1:   # right heavy
            rc = subtree_root.right_child
            rc_l, rc_r = rc.child_heights
            if rc_r >= rc_l:    # right heavy, rotate back to the left
                return self._rotate_left(subtree_root)
            else:
                subtree_root.right_child = self._rotate_right(rc)
                return self._rotate_left(subtree_root)
        return subtree_root

    def _remove(self, subtree_root, data):
        subtree_root = super()._remove(subtree_root, data)

        if subtree_root is None:
            return None

        subtree_root.adjust_height()
        return self._rotate(subtree_root)


