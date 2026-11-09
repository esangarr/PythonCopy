import random

m = 100
n = 100
myDoubleList = [[0 for _ in range(n)] for _ in range(m)]

print(myDoubleList)

for i in range(len(myDoubleList)):
    for j in range(len(myDoubleList[0])):
        myDoubleList[i][j] = random.randint(1,1000)

print(myDoubleList)

print(f"\nNumber of rows:\t\t{len(myDoubleList)}")
print(f"\nNumber of columns:\t{len(myDoubleList[0])}")

print(f"\nNumber of all data:\t{len(myDoubleList) * len(myDoubleList[0])}\n")

    