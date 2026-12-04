stt1 = {"Apple", "Mango", "Banana", "Watermelon"}
stt2 = {"Jack Fruit", "Mango", "Litchi"}

stt2.symmetric_difference(stt2.intersection(stt1))
stt1.symmetric_difference(stt1.intersection(stt2))
print(stt1.symmetric_difference(stt2))
