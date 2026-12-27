class Solution:
    def lengthLongestPath(self, input: str) -> int:
        # lengths[d] = length of the path (with trailing '/') to the directory at depth d
        lengths = {0: 0}
        best = 0
        for line in input.split("\n"):
            name = line.lstrip("\t")
            depth = len(line) - len(name)
            if "." in name:
                best = max(best, lengths[depth] + len(name))
            else:
                lengths[depth + 1] = lengths[depth] + len(name) + 1
        return best
