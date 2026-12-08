class Solution:
    def tribonacci(self, n: int) -> int:
        numbers = []
        for number in range(n+1):
            if number == 0: numbers.append(0)
            elif number <=2: numbers.append(1)
            else: numbers.append(numbers[number-1] + numbers[number-2] + numbers[number-3])

        return numbers[n]


        