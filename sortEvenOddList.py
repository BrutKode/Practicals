nums = [10, 11, 23, 22, 15]
eve = []
odd = []
for n in nums:
	if n%2 == 0:
		eve.append(n)
	else:
		odd.append(n)
print(f"Even nums are {eve} and odd numbers are {odd}")
