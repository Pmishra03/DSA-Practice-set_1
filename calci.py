num1 = input("First number: ")
num2 = input("second number: ")
oper = input("Enter the operator")

if oper=='+':
    print(float(num1)+ float(num2))
elif  oper=='-':
    print (float(num1)-float(num2) )
elif   oper == '*':
    print(float(num1)*float(num2))
elif oper == '/':
    print (float(num1)/float(num2))
else :
    print ("Invalid Operator!")


