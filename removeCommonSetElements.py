stt1 = {"Mango", "Chikoo", "Banana", "Apple"}
stt2 = {"Jack Fruit", "Banana", "Watermelon", "Apple"}

stt1.difference_update(stt1.intersection(stt2))
print(stt1)
