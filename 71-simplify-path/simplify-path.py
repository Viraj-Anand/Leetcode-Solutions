class Solution:
    def simplifyPath(self, path: str) -> str:
        # Stack of directory names; "." and empty parts are ignored, ".." pops. O(n).
        stack = []
        for part in path.split("/"):
            if part == "..":
                if stack:
                    stack.pop()
            elif part and part != ".":
                stack.append(part)
        return "/" + "/".join(stack)
