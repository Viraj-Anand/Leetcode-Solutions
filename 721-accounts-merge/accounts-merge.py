from typing import List


class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        parent = list(range(len(accounts)))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path halving
                x = parent[x]
            return x

        owner = {}  # email -> first account index that listed it
        for i, acc in enumerate(accounts):
            for email in acc[1:]:
                if email in owner:
                    parent[find(i)] = find(owner[email])
                else:
                    owner[email] = i

        groups = {}
        for email, i in owner.items():
            groups.setdefault(find(i), []).append(email)
        return [[accounts[r][0]] + sorted(emails) for r, emails in groups.items()]
