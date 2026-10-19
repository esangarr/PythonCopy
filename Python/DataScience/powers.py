
x = int(input("enter a positive integer N: "))

n = 0
p = 0
c = 0

print(f"Number     Square     Cube       Doble\n--------------------------------------")

for i in range(0,x):
    n = n +1
    p = n**2
    c = n**3
    d = n*2

    print(f"{n}           {p}           {c}         {d}")
