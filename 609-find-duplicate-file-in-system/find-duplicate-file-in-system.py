from collections import defaultdict
from typing import List


class Solution:
    def findDuplicate(self, paths: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for entry in paths:
            directory, *files = entry.split(" ")
            for f in files:
                name, content = f[:-1].split("(", 1)
                groups[content].append(directory + "/" + name)
        return [g for g in groups.values() if len(g) > 1]
