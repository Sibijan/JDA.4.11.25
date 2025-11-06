num = int(input("Enter a number: "))
sum = 0
while num>0:
    digit = num%10
    sum += digit**2
    num//=10
print("Sum of squares of digit: ",sum)
