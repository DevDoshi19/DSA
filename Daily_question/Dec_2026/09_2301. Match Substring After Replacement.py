class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:

        mp = {}

        for old, new in mappings:
            if old not in mp:
                mp[old] = set()

            mp[old].add(new)

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):

            matched = True

            for j in range(m):

                if s[i + j] == sub[j]:
                    continue

                if s[i + j] not in mp.get(sub[j], set()):
                    matched = False
                    break

            if matched:
                return True

        return False