def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    print(f"Factorial of {n} is {result}")

def integer_quotients(n):
    while n > 0:
        n = n // 2
        print(f"Integer quotient of {n * 2} divided by 2 is {n}")

def division_remainders(n):
    while n > 0:
        print(f"Remainder of {n} divided by 2 is {n % 2}")
        n = n // 2

factorial(5)
integer_quotients(25)
division_remainders(13)