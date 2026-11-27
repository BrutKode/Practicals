numbers = [12, 1, 13, 3, 31]
largest = numbers[0]
for n in numbers:
	if n > largest:
		largest = n
print("Largest Number:", largest)
print("New method:", max(numbers))
print("Another:", sorted(numbers)[-1])
print("Second Largest:", sorted(numbers)[-2])
