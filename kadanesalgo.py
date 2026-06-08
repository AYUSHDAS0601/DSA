arr=[2,3,-7,4,7,-4]
sum =0
maxi = float('-inf')
for num in arr:
    sum =+ num

    if sum > maxi:
        maxi = sum

    if sum < 0:
        sum = 0
print(maxi)

