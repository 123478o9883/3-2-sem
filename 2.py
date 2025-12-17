numbers = [10, 5, 8, 3, 12]

numbers.sort()
n = len(numbers)

if n % 2 == 1:
    median = numbers[n // 2]
else:
    median = (numbers[n // 2 - 1] + numbers[n // 2]) / 2

print("Numbers:", numbers)
print("Median:", median)
