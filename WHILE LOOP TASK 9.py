num = int(input("Enter a Number: "))
while num>0:
    digit = num % 10
    print(digit)
    num//=10
