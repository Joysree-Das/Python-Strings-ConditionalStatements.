#strings in python
str1 = "My name is Joysree Das."
str2 = 'My age is 23.'
str3 = """Learning from apna college."""
print(str1,str2,str3)

str4 = "My name is joysree. \nMy age is 23."
print(str4)

#Basic operations of strings


#concatenaton
str5 = "Joysree"
str6 = "Das"
str7 = "Oishee"
concatenation = str5 + " " + str6 + " " + str7
print("The name is: ", concatenation)


#Length
len1 = len(str5)
print("the len1: ", len1)
len2 = len(str6)
print("the len2: ", len2)
len3 = len(str7)
print("the len3: ", len3)
length = len(concatenation)
print("The length of concatenation: ", length)


#indexing
str8 = "apna-college"
ch1 = str8[0]
print("The char is: ", ch1)
ch2 = str8[3]
print("The char is: ", ch2)
ch3 = str8[5]
print("The char is: ", ch3)
ch4 = str8[4]
print("The char is: ", ch4)
#string indexing dosen't support item assignment that means we can't insert any item into an index


#slicing
str9 = "Joysree Das Oishee"
slice1 = str9[8:11]
print(slice1)
slice2 = str9[0:7]  #similer as str9[:7]
print(slice2)
slice3 = str9[12:len(str9)]  #similer as str9[12:]
print(slice3)

#ngative slicing
#nagative slicing starts with -1 from the last character of the sentence

str10 = "apple"
slice10 = str10[-3:-1]
print(slice10)

#functions in stings
str11 = "i am learning python"
print(str11.endswith("hon"))    #return True is string ends with the substring
print(str11.endswith("app"))


print(str11.capitalize())  #capitalize the first character of the string
print(str11)  #it doesn't change in the actual or original string


print(str11.replace("o","a"))   #replace a character with another character
print(str11.replace("python","javascript"))

print(str11.find("o"))
print(str11.find("q"))

print(str11.count("a"))

#practice questions


#write a program that takes input the user name and print its length
name = input("Enter name: ")
len5 = len(name)
print("The length of the name: ",len5)


#write a program that finds the occurences of $ in a string
string = "I am studying $$$ python from apna $$ college"
print(string.count("$"))


#conditional statements in python
#if condition
num = int(input("Enter num: "))
if(num == 12):
    print("I am joysree.")


#if else condition
num1 = int(input("Enter num1: "))
if(num1 == 20):
    print("I am oishee.")
else:
    print("I am ghost.")


#if elif and else condition
age = int(input("Enter age: "))
if(age >= 18):
    print("can vote.")
elif((age >= 16) & (age <18)):
    print("can make id.")
else:
    print("can't vote.")
    print("can't make id.")

#the difference between if and elif is that the if statement cheks the condition everytime the elif statement checks the statement only when the first statement is false

#nesting in conditional statement
age1 = 90
if(age1 >= 18):
    if(age1 >= 80):
        print("can't drive.")
    else:
        print("can vote.")
else:
    print("can't vote.")


#write a program to check if a number entered by a user is even or odd
number = int(input("Enter number: "))
if(number%2 == 0):
    print("The number is even.")
else:
    print("The number is odd")


#write a program to find the greatest of three number entered by a user
num4 = int(input("Enter num4: "))
num5 = int(input("Enter num5: "))
num6 = int(input("Enter num6: "))

if((num4 > num5) & (num4 > num6)):
    print("Num4 is greater.")
elif((num5 > num4) & (num5 > num6)):
    print("Num5 is greater.")
else:
    print("Num6 is greater.")