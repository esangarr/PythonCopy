
people = int(input("Enter the number of people: "))
ages = []

for i in range(1,people+1):
    age = int(input(f"Enter age from people {i}: "))
    ages.append(age)

max_age = 0
min_age = 0
for i in range(0,len(ages)+1):
    try:
        if ages[i] > ages[i+1]:
            max_age = ages[i]
        if ages[i] < ages[i+1]:
            min_age = ages[i]
    except IndexError:
        break

print(f"The maximum age is: {max_age}")
print(f"The minimun age is: {min_age}")

print(f"All ages: {ages}")