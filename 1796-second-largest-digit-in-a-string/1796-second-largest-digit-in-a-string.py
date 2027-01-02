class Solution:
    def secondHighest(self, s: str) -> int:
        result = sorted(set(s), key=lambda c: (c.isdigit(), c))
        if len(result)>=2 and result[-2].isdigit():
            return (int(result[-2]))
        else:
            return (-1)
