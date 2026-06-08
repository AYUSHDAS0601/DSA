arr =[1,2,3,4,5]
k = int(input("Enter k:"))
k = k% len(arr)
rotated = arr[-k:] + arr[:-k]
print(rotated)