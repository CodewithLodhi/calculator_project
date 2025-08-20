print(
    "1.Multiply\n",
    "2.subtract\n",
    "3.add\n",
    "4.divide"

)
n1=int(input("enter the first number:"))
n2=int(input("enter the second number:"))
operation=input("choose your operation you should do:").lower()
if operation=="1":
    multiply=n1*n2
    print(f"the multiplication of two numbers is={multiply}")
elif operation=="2":
    subtract=n1-n2
    print(f"the subtraction of two numbers is ={subtract}") 
elif operation=="3":
    add=n1+n2
    print(f"the addition of two numbers is={add}")
elif operation=="4":
    
    if n2==0:
        print("this number is not divide by zero", ZeroDivisionError)
    else:
        print(f"the division of two numbers is ={n1/n2}")    
else:
    print(f"you should choose a wrong operation !")
    print(f"please choose  operation i will give you:\n1.Multiply\n2.Divide\n3.add\n4.subtraction")    




