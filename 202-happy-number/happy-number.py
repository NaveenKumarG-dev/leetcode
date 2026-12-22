class Solution:
    def isHappy(self, n: int) -> bool:
        s_n = str(n)
        total = 0
        seen = set()

        while n != 1 and n not in seen:
            seen.add(n)
            total = 0
            for i in s_n:
                total += int(i) ** 2
            n = total
            s_n = str(n)

        return n == 1