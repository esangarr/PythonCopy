
def fac(num):
    if num < 0:
        print("---- Invalid number ----")
        return
    fact = 1
    for i in range(1, num+1):
        fact = fact * i
        print(fact)

x = int(input("Enter a positive number to get the factorial: "))
fac(x)