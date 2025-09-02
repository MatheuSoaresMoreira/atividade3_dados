from graphviz import Digraph
import random

class Node:
    def __init__(self, valor):
        self.valor = valor
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self, valor):
        def _insert(node, valor):
            if not node:
                return Node(valor)
            if valor < node.valor:
                node.left = _insert(node.left, valor)
            else:
                node.right = _insert(node.right, valor)
            return node
        self.root = _insert(self.root, valor)

    def inorder(self):
        def _inorder(node):
            if not node:
                return []
            return _inorder(node.left) + [node.valor] + _inorder(node.right)
        return _inorder(self.root)

    def preorder(self):
        def _preorder(node):
            if not node:
                return []
            return [node.valor] + _preorder(nod_
