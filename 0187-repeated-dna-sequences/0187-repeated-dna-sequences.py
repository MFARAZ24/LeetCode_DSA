class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        z = []
        if len(s) > 10:
            e = {}
            for i in range(len(s) - 10 + 1):
                a = s[i : i + 10]
                if e.get(a, 0) == 1:
                    z.append(a)
                e[a] = e.get(a, 0) + 1
        return z