import random as rd

i = 0
data_list = []

while i < 100:
        i += 1
        x = rd.randint(1,1000)    
        data_list.append(x)

print(data_list)
data_list.sort()
print(data_list)


