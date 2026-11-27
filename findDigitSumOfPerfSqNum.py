import math
result = []
for num in range(1, 201):
	root = int(math.sqrt(num))
	if root*root == num:
		digit_sum = sum(int(d) for d in str(num))
		if digit_sum < 10:
			result.append(num)
print(result)
