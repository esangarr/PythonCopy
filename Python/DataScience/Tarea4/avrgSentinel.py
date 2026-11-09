cal = int(input("Please enter the cal 1 : "))
counter = 1
cals = []

while cal >= 0:
    cals.append(cal)
    counter += 1
    cal = int(input(f"Please enter the cal {counter} : "))

sum = 0
avg = 0
for cal in cals:
    sum = sum + cal
    avg = sum / len(cals)

print(f"The average is {avg}")