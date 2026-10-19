import random as rd

i = 0
c1 = 0
c2 = 0
c3 = 0
c4 = 0
c5 = 0
c6 = 0

while i < 1000:
	i += 1
	x = rd.randint(1,6)
	match x:
		case 1:
			c1 += 1

		case 2:
        	        c2 += 1

		case 3:
                        c3 += 1

		case 4:
                        c4 += 1

		case 5:
                        c5 += 1

		case 6:
                        c6 += 1

#	print(f"Index: {i}\tRandom number:{x}\t C1={c1}\t C2={c2}\t C3={c3}\t C4={c4}\t C5={c5}\t C6={c6}")
	print(f"Index: {i}\tRandom number:{x}")


print(f"---------- C1={c1}\tC2={c2}\t C3={c3}\t C4={c4}\t C5={c5}\t C6={c6}-----------")

print("Number 1:"+c1*"*")
print("Number 2:"+c2*"*")
print("Number 3:"+c3*"*")
print("Number 4:"+c4*"*")
print("Number 5:"+c5*"*")
print("Number 6:"+c6*"*")

