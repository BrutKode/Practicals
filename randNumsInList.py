import random

lst = []
n = int(input("How many numbers to generate: "))

for i in range(0,n):
	lst.append(random.randint(1,20))
print(lst)
