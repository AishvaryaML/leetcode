class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:

        mp = set()

        for a, b in mappings:
            mp.add((a, b))

        for i in range(len(s) - len(sub) + 1):
            for j in range(len(sub)):
                if sub[j] != s[i+j] and (sub[j], s[i+j]) not in mp:
                    break
            else:
                return True

        return False