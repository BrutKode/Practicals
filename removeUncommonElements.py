stt1 = {1, 2, 3, 4}
stt2 = {3, 4, 5, 6}

stt1.difference_update(stt2.intersection(stt1))
print(stt1)
