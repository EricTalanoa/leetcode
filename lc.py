"""Local helpers for running and debugging LeetCode solutions.

Usage at the bottom of a solution file (after `# @lc code=end`):

    if __name__ == "__main__":
        from lc import build_list, to_pylist, build_tree, to_level_list, check
        ...
"""

from collections import deque
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"ListNode({to_pylist(self)})"


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({to_level_list(self)})"


# ---------- Linked lists ----------

def build_list(values: List[int]) -> Optional[ListNode]:
    """[1, 2, 3] -> 1 -> 2 -> 3"""
    dummy = tail = ListNode()
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_pylist(head: Optional[ListNode]) -> List[int]:
    """1 -> 2 -> 3 -> [1, 2, 3]"""
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


# ---------- Binary trees (LeetCode level-order format) ----------

def build_tree(values: List[Optional[int]]) -> Optional[TreeNode]:
    """[3, 9, 20, None, None, 15, 7] -> tree, same format LeetCode uses."""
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


def to_level_list(root: Optional[TreeNode]) -> List[Optional[int]]:
    """Tree -> [3, 9, 20, None, None, 15, 7] (trailing Nones trimmed)."""
    out, q = [], deque([root])
    while q:
        node = q.popleft()
        if node:
            out.append(node.val)
            q.append(node.left)
            q.append(node.right)
        else:
            out.append(None)
    while out and out[-1] is None:
        out.pop()
    return out


# ---------- Quick test runner ----------

def check(got, expected, label: str = "") -> None:
    """Print PASS/FAIL for one case."""
    status = "PASS" if got == expected else "FAIL"
    tag = f" [{label}]" if label else ""
    print(f"{status}{tag}: got {got!r}, expected {expected!r}")
