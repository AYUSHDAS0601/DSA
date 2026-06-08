a = input("Enter a word:")
b = input("Enter anagram:")
arr1=list(a)
arr2 =list(b)
freq1={}
freq2= {}
for i in arr1:
    if i in freq1:
        freq1[i] += 1
    else:
        freq1[i] = 1
for x in arr2:
    if x in freq2:
        freq2[x] += 1
    else:
        freq2[x] = 1
if freq1 == freq2:
    print("valid anagram")
else:
    print("invalid anagram")