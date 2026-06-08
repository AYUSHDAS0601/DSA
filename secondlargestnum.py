l1=[10,20,4,45,99]
largest = 0
sec_largest = 0
for i in l1:
    if i > largest:
        sec_largest = largest
        largest = i
    elif i > sec_largest and i!=largest:
        sec_largest = 1


print(sec_largest)

