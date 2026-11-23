"""Shared helpers for the LeetCode solution tests.

The solution files are named with hyphens (e.g. ``two-sum/two-sum.py``), so they
are loaded by path. LeetCode supplies ``TreeNode``, ``ListNode`` and ``Node`` at
judge time; here they are injected into each module before it executes.
"""

import importlib.util
from collections import deque
from pathlib import Path
from typing import List, Optional

ROOT = Path(__file__).resolve().parents[1]


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def load_solution(rel_path, *init_args, class_name="Solution"):
    """Load ``ROOT/rel_path`` and return an instance of ``class_name``.

    Positional ``init_args`` are passed to the constructor, e.g.
    ``load_solution(path, nums, class_name="NumArray")``.

    LeetCode injects ``TreeNode``, ``ListNode``, ``Node`` and the ``typing``
    names used in annotations (``List``, ``Optional``); all of them are injected
    here so the solution files need no imports and run unchanged.
    """
    path = ROOT / rel_path
    name = "solution_" + path.parent.name.replace("-", "_")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    module.TreeNode = TreeNode
    module.ListNode = ListNode
    module.Node = Node
    module.List = List
    module.Optional = Optional
    spec.loader.exec_module(module)
    return getattr(module, class_name)(*init_args)


# ---------- trees (LeetCode level-order format, None = missing child) ----------

def build_tree(values):
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    q = deque([root])
    i = 1
    while q and i < len(values):
        node = q.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            q.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            q.append(node.right)
        i += 1
    return root


def tree_to_list(root):
    """Serialize in LeetCode level-order format with trailing Nones trimmed."""
    if root is None:
        return []
    out = []
    q = deque([root])
    while q:
        node = q.popleft()
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        q.append(node.left)
        q.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def chain_tree(values, side="left"):
    """A one-sided chain of nodes with the given values."""
    root = None
    for v in reversed(values):
        root = TreeNode(v, left=root) if side == "left" else TreeNode(v, right=root)
    return root


def preorder(root):
    out, stack = [], [root]
    while stack:
        node = stack.pop()
        if node is None:
            continue
        out.append(node.val)
        stack.append(node.right)
        stack.append(node.left)
    return out


def inorder(root):
    out, stack, cur = [], [], root
    while stack or cur is not None:
        while cur is not None:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        out.append(cur.val)
        cur = cur.right
    return out


# ---------- linked lists ----------

def build_list(values):
    dummy = ListNode()
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def list_to_values(head):
    out = []
    while head is not None:
        out.append(head.val)
        head = head.next
    return out


def list_nodes(head):
    out = []
    while head is not None:
        out.append(head)
        head = head.next
    return out


def make_cycle(head, pos):
    """Link the tail to the node at index ``pos`` (-1 means no cycle)."""
    if pos == -1:
        return head
    nodes = list_nodes(head)
    nodes[-1].next = nodes[pos]
    return head


# ---------- graphs (LeetCode adjacency-list format, 1-indexed values) ----------

def build_graph(adj):
    if not adj:
        return None
    nodes = [Node(i + 1) for i in range(len(adj))]
    for i, nbrs in enumerate(adj):
        nodes[i].neighbors = [nodes[j - 1] for j in nbrs]
    return nodes[0]


def graph_to_adj(node):
    """Return the adjacency list of the component reachable from ``node``."""
    if node is None:
        return []
    seen = {node.val: node}
    q = deque([node])
    while q:
        cur = q.popleft()
        for nb in cur.neighbors:
            if nb.val not in seen:
                seen[nb.val] = nb
                q.append(nb)
    return [sorted(n.val for n in seen[v].neighbors) for v in sorted(seen)]
