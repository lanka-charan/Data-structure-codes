year = 2024
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")


n = 5
i = 1
while i <= n:
    print(i * "*")
    i += 1


num = 12345
total = 0
temp = num
while temp > 0:
    total += temp % 10
    temp //= 10
print(f"Sum of digits of {num}: {total}")



num = 12345
total = 0
temp = num
while temp > 0:
    total += temp % 10
    temp //= 10
print(f"Sum of digits of {num}: {total}")
n = 7
for i in range(1, 11):
    print(f"{n} x {i} = {n*i}")

num = 153
temp = num
sum_digits = 0
while temp > 0:
    digit = temp % 10
    sum_digits += digit ** 3
    temp //= 10
print(f"{num} is {'Armstrong' if sum_digits == num else 'not Armstrong'} number")
rows = 4
for i in range(1, rows + 1):
    for j in range(i):
        print("*", end="")
    print()


def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(f"5! = {factorial(5)}")
print(f"0! = {factorial(0)}")