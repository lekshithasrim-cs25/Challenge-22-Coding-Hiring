num = 10
if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# 2. Largest of Two Numbers
a = 20
b = 15
print("Largest:", max(a, b))

# 3. Sum of Numbers
total = 0
for i in range(1, 6):
    total += i
print("Sum:", total)

# 4. Multiplication Table
num = 5
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

# 5. Factorial
num = 5
fact = 1
for i in range(1, num + 1):
    fact *= i
print("Factorial:", fact)
