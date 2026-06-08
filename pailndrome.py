str=input("Enter string:")
l = 0
r = len(str)-1
is_palindrome =True

while l < r:
    if str[l] != str[r]:
        is_palindrome = False
        break
    l+=1
    r-=1()
if is_palindrome:
    print("Is palindrome")
else:
    print("Not paindrome")