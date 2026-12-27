class Solution:
    def oddEvenJumps(self, arr: List[int]) -> int:
        n = len(arr)

        def next_jump(order):
            # Visiting indices in `order`, an index i is popped by the first
            # later-visited larger index: its jump target.
            res = [-1] * n
            stack = []
            for i in order:
                while stack and i > stack[-1]:
                    res[stack.pop()] = i
                stack.append(i)
            return res

        by_value = sorted(range(n), key=lambda i: (arr[i], i))
        by_value_desc = sorted(range(n), key=lambda i: (-arr[i], i))
        odd_next = next_jump(by_value)
        even_next = next_jump(by_value_desc)

        # odd[i] / even[i]: can reach the end if the next jump is odd / even.
        odd = [False] * n
        even = [False] * n
        odd[-1] = even[-1] = True
        for i in range(n - 2, -1, -1):
            if odd_next[i] != -1:
                odd[i] = even[odd_next[i]]
            if even_next[i] != -1:
                even[i] = odd[even_next[i]]
        return sum(odd)
