class Solution:
    def isValidSerialization(self, preorder: str) -> bool:
        slots = 1
        for tok in preorder.split(","):
            if slots == 0:  # the tree was already complete
                return False
            slots += 1 if tok != "#" else -1  # node: -1 +2, null: -1
        return slots == 0
