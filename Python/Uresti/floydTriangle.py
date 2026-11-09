
def generateFloydTriangle(n):
    count = 1
    for row in range(1,n+1):
        for _ in range(row):
            print(f"{count:02} ", end="")
            count += 1
        print()

def sumatory(n):
    for i in range(1, n+1):
        sum = 0
        for j in range(1,i+1):
            sum += j 
            if j == i:
                print(f"{j}", end='=')
                print(sum)
            else:
                print(f"{j}", end='+')
 
        
#generateFloydTriangle(10)
sumatory(5)