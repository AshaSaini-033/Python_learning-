num1 = int(input("enter first"))
num2= int(input("enter second"))
# sum = int(num1)+int(num2)
# print(sum)
choice = input("enetr openation: + - *")
if(choice == '+'):
    sum = num1 + num2
    print(sum)
elif(choice=='-'):
    diff = num1-num2
    print(diff)
else:
    print("not valid")
