# This program convert integers in a binary sistem of 4 bits with negative numbers.  [-7 , 7]

x = int(input("Please enter the integer: "))

bin = [0, 0, 0, 0]

# Invert values of a binary number
def convertNegative(bin):
	for i in range(0,4):
		if bin[i] == 0:
			bin[i] = 1
		else:
			bin[i] = 0
		i = i + 1
	return(bin)
	

# Convertor to binary in COMPLEMENT 1
def binaryConvertor(x): 
	"""Convert from decimal number to binary in COMPLEMENT 1"""
	div = abs(x) // 2

	bin[3]  = x % 2
	i = 2

	while div != 0:
		bin[i] = div % 2
		div = div // 2
		i = i - 1
		
	if (x < 0):
		convertNegative(bin)


binaryConvertor(x)

print(bin)
