
x = int(input("Enter positive Integer: "))
counter = 0
sum = 0

while counter < x:
    counter = counter + 1  
    sum = sum + counter
    print(sum)

sumG = int( x * (x+1) / 2)

print(f"Suma directa: {sum}\nSuma con formula: {sumG}")
