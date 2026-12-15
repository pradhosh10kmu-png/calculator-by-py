a=float(input("Enter a number: "))
b=float(input("Enter another number: "))
c=input("Enter an operation (+, -, *, /): ")
result=0
if c=='+':
    result=a+b
elif c=='-':
    result=a-b
elif c=='*':
    result=a*b
elif c=='/':
    result=a/b
else:
    print("Invalid operation")
print("The result is:", result)