def display_time_cycle():
	h = 00
	while h<24:
		m = 0
		while m <60:
			s = 0
			while s<60:
				print(f"{h:02}:{m:02}:{s:02}")
				s += 1
			m += 1
		h += 1

def mult_table():
	i= 0
	k = 2
	for i in range(1,7+1):
		for k in range(1,7+1):
			k = k*i
			print(f"{k}",end='\t')
		print()


mult_table()
#display_time_cycle()
