#Take a string as input and print it.
str1 = input("Enter the string: ")
print("the string is: ", str1)

#Combine first name and last name.
firstName = "Joysree"
lastName = "Das"
combine = firstName + " " + lastName
print(combine)

#Find the length of a string.
length1 = len(firstName)
print(length1)
length2 = len(lastName)
print(length2)

#Convert a string into uppercase
str2 = "apna college"
print(str2.upper())

#Convert a string into lowercase.
str3 = "I AM LEARNING PYTHON"
print(str3.lower())

#Capitalize the first letter.
str4 = "i am oishee."
print(str4.capitalize())

#Replace spaces with hyphens.
str5 = "I am learing from apna collge."
print(str5.replace(" ","-"))

#Remove extra spaces from both sides.
str6 = "  I am from dhaka city college  "
print(str6.strip())

#Print the first and last characters.
str7 = "joysree"
print(str7[0])
print(str7[6])

#Reverse a string using slicing.
str9 = "oishee"
print(str9[::-1])

#Count how many times 'a' appears.
str10 = "I am a very awkward student"
print(str10.count("a"))

#Check whether a string starts with Hello.
str11 = "Hello World!"
print(str11.startswith("Hello"))
