class Solution:
    def secondHighest(self, s: str) -> int:
        largest=second_largest=-1
        for c in s:
            if c.isdigit():
                num=int(c)
                if num>largest:
                    second_largest=largest
                    largest=num
                elif second_largest<num<largest:
                    second_largest=num
        return second_largest
                    










        result = sorted(set(s), key=lambda c: (c.isdigit(), c))
        if len(result)>=2 and result[-2].isdigit():
            return (int(result[-2]))
        else:
            return (-1)
