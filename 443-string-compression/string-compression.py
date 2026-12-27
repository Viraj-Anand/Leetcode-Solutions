from typing import List


class Solution:
    def compress(self, chars: List[str]) -> int:
        # Two pointers: read scans runs, write emits char + count digits in place. O(n) time, O(1) space.
        write = 0
        read = 0
        n = len(chars)
        while read < n:
            ch = chars[read]
            start = read
            while read < n and chars[read] == ch:
                read += 1
            chars[write] = ch
            write += 1
            run = read - start
            if run > 1:
                for d in str(run):
                    chars[write] = d
                    write += 1
        return write
