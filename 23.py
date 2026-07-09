a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

num1 = a
num2 = b

while b != 0:
    a, b = b, a % b

gcd = a
lcm = (num1 * num2) // gcd

print("LCM =", lcm)