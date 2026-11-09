import random as rd


i = 0
data_list = []

for i in range(1,100+1):
        x = rd.randint(1,100)    
        data_list.append(x)

print(data_list)

k = 0
for i in data_list:
    k += 1
    if i % 2 == 0:
        if i != 2:
            i = 0
        print(f"Index: {k}\tRandom number set: {i}\tEven")
    elif i % 3 == 0:
        if i != 3:
            i = 0
        print(f"Index: {k}\tRandom number set: {i}\tMultiple of 3")