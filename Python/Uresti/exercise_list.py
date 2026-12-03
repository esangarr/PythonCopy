import random as rd

numberList = [rd.randint(-10 ,10) for _ in range(1, 10+1)]

print(numberList)

def get_evenIndexList(l):
    for i in range(0, len(l)):
        if i%2 == 0:
            print(f"Index {i}  Element {l[i]}")

def get_evenNumbers(l):
    evenNumbers = []
    for n in l:
        if n%2 == 0:
            print(f"Even Element {n}")

def same_sign_neighbors(l):
    for i in range(0, len(l)-1):
        if (l[i] > 0 and l[i+1] > 0) or (l[i] < 0 and l[i+1] < 0):
            print(f"{l[i]} {l[i+1]}")
            break

def larger_element(l):
    larger = 0
    index = 0
    for i in range(0, len(l)):
        if l[i] > larger:
            larger = l[i]
            index = i

    print(f"Ther largest element is {larger} Index first appearnce {index}")

def min_max_swap(l):
    if len(l) == 0:
        return
    
    larger = l[0]
    larger_index = 0
    minimum = l[0]
    minimum_index = 0
    
    for i in range(1, len(l)):
        if l[i] > larger:
            larger = l[i]
            larger_index = i
        if l[i] < minimum:
            minimum = l[i]
            minimum_index = i
            
    temp = l[larger_index]
    l[larger_index] = l[minimum_index]
    l[minimum_index] = temp
    
    print(l)


get_evenIndexList(numberList)
get_evenNumbers(numberList)
same_sign_neighbors(numberList)
larger_element(numberList)
min_max_swap(numberList)