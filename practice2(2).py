#Check whether a number is positive or negative.
num1 = int(input("Enter num1: "))
if(num1 >= 0):
    print("number is positive")
else:
    print("number is negative")


#Find the largest between two numbers.
a  = int(input("Enter a: "))
b = int(input("Enter b: "))
if(a>b):
    print("a is large.")
elif(b>a):
    print("b is large.")
else:
    print("both are equal.")



#Check whether a student passed or failed.
mark = int(input("Enter mark: "))
if(mark>=40):
    print("passed")
else:
    print("failed")


#Calculate grades based on marks.
marks = int(input("Enter marks: "))
if(marks >= 80):
    print("A+")
elif((marks>=70) & (marks<80)):
    print("A")
elif((marks>=60) & (marks<70)):
    print("B")
elif((marks>=50) & (marks<60)):
    print("C")
elif((marks>=40) & (marks<50)):
    print("D")
else:
    print("F")


#Check divisibility by both 5 and 3.
num2 = int(input("Enter num2: "))
if((num2%5 == 0) & (num2%3 == 0)):
    print("divisible by 5 and 3")
else:
    print("not divisible by 5 and 3")


#Check whether a year is a leap year.
year = int(input("Enter year: "))
if((year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)):
    print("leap year")
else:
    print("not leap year.")


#Check divisibility by 2, 3 or both.
number1 = int(input("Enter number: "))
if((number1%2 == 0) & (number1%3 == 0)):
    print("Number is divisible by 2 & 3")
elif(number1%2 == 0):
    print("number is divisible by 2")
elif(number1%3 == 0):
    print("number is divisible by 3")
else:
    print("Not divisible by 2 or 3")


#Check username and password.
username = input("Enter username: ")
password = int(input("Enter password: "))

cu = "joysree"
cp = 2345

if((username == cu) & (password == cp)):
    print("login successfully.")
else:
    print("failed!")






#Create a simple calculator.
firstNumber = float(input("Enter number: "))
operator = input("Enter operator (+,-,*,/): ")
secondNumber = float(input("Enter number: "))

if(operator == "+"):
    print("The addition: ", firstNumber+secondNumber)
elif(operator == "-"):
    print("The substraction: ", firstNumber-secondNumber)
elif(operator == "*"):
    print("The mutiplication: ", firstNumber*secondNumber)
elif(operator == "/"):
    print("The division: ", firstNumber/secondNumber)
else:
    print("invalid operator!")