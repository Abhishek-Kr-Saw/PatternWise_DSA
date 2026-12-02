class Solution:

    def digit_square_sum(self,n:int) -> int:
        total = 0
        while n > 0:
            digit = n % 10
            square = digit ** 2
            total += square
            n //= 10
        return total

    def isHappy(self, n: int) -> bool:
        while n != 1 and n != 4:
            n = self.digit_square_sum(n)

        return n == 1