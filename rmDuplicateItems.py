lst = [1, 2, 3, 3, 2, 3, "A", "True", "A", "True", "A", 5, 5, 3, 5, 1, 5]

print(f"Unmodified list: {lst}")
i = 0
while i < len(lst):
	if lst.count(lst[i]) > 1: 
		lst.pop(i)
	if (lst[i] in lst) and lst.count(lst[i]) == 1:
		i+=1

print(f"Modified list: {lst}")
