base = int(input("Enter base: "))
exponent = int(input("Enter exponent: "))
result = 1
count = 0
while count < exponent:
    result *= base
    count += 1
print("the power of a  number is:",result)
