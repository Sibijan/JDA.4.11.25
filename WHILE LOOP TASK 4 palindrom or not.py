n2 = int(input("Enter a number: "))
temp = n2
rev = 0
while n2>0:
    digit = n2%10
    rev = rev * 10 + digit
    n2//=10
if temp == rev:
    print(temp,"is a palindrome number")
else:
    print(temp, "is not a palindrome number")
