class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        # Each level is traversed through its own next pointers while the
        # next level is being linked: O(1) extra space.
        level = root
        while level:
            first = tail = None
            cur = level
            while cur:
                for child in (cur.left, cur.right):
                    if child:
                        if tail:
                            tail.next = child
                        else:
                            first = child
                        tail = child
                cur = cur.next
            level = first
        return root
