import math

N = int(input("Enter upper limit N: "))
count = 0

print(f"\nPythagorean triplets up to {N}:")

for a in range(1, N):
    for b in range(a + 1, N):
        c = math.sqrt(a**2 + b**2)
        
        if c.is_integer() and c <= N:
            print(f"({a}, {b}, {int(c)})")
            count += 1

print(f"\nTotal triplets found: {count}")