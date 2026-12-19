
# # 1-Write a program that asks the user for their name and age, then prints a
# sentence like:
# Hello Shradha, you are 21 years old

# Solution

    # name = input("Enter Name : ")
    # age = int(input("Enter Age : "))
    # print("Hello " + name + ", you are " + str(age) + " years old")



# # Take two numbers as input from the user and print their 
# sum, difference, 
# product, and quotient

# Solution

        # a = int(input("Enter A : "))
        # b = int(input("Enter B : "))

        # print("Sum of a+b: " ,a+b)
        # print("Difference of a-b: " ,a-b)
        # print("Product of a*b: " ,a*b)
        # print("Quotient of a / b: " ,a%b)

# Ask the user to enter two integers and one float. Convert them all to floats 
# and print their average

#Solution

        # a = int(input("Enter A : "))
        # b = float(input("Enter B : "))
        # print(f"Average of {a} and {b}: " ,(a+b)/2)



# . The user enters a string containing a number (e.g., ). Convert it to: "45"
# • an integer
# • a float
# • a string again
# Print all three values with their types.. 

#Solution
        # a = input("Enter A : ")
        # print(f"int of {a}: ", int(a))
        # print(f"Type of {a}: ", type(int(a)))
        # print(f"float of {a}: ", float(a))
        # print(f"Type of {a}: ", type(float(a)))
        # print(f"str of {a}: ", str(a))
        # print(f"Type of {a}: ", type(str(a)))




# # Evaluate and print the result of the following expression:
# x = 10 + 3 * 2 ** 2

# Solution

        # print(10 + 3 * 2 ** 2)
        # print("\n first precedence will be ** so 2 ** 2 is 4 \n then 3*4 will be 12 \n then 10+12 will be 22")



# . Write a program to  swap values of two numbers entered by the user.

 #Solution

        # a = int(input("enter value of a: "))
        # b = int(input("enter value of b: "))
        # a = a + b
        # b = a - b
        # a = a - b
        #a, b = b, a   #more cleanway

        # print(f"Value after swap a: {a} and b : {b}")
       

# . Ask the user for a temperature in Celsius (string input). Convert it to float, 
# then calculate and print temperature in Fahrenheit.
# Conversion formula:        FahrenheitTemp = (CelsiusTemp ∗(9/5))+32

#Solution

        # a = float(input("Enter Temperature in celsius: "))
        # print(f"Celcius Temperature of {a} in Fahrenheit is : ",(a * (9/5))+32)

# Take the radius (r ) as user input and print the area 
# Use the formula:   Area =  π *  r2   (value of π = 3.14)

#Solution
        # r=float(input("Enter radius: "))
        # π=3.14
        # print(f" Area of {r} is: {π *  r**2:.3f}")
        # # or
        # import math
        # print(f" Area of {r} is: {math.pi *  r**2:.3f}")



# . Ask the user for:  Principal (P), Rate (R), Time (T). Convert all to float and 
# compute simple interest: 
# SI = (P ∗R ∗T)/100

#Solution

        # P=float(input("Enter printcipal: "))
        # R=float(input("Enter rate : "))
        # T=float(input("Enter time: "))
        # print(f"Simple interest {(P * R *T)/100:.2f}")



# . Take a decimal number as input 45.78
# • integer part - 45
# • fractional part - .78
import math

num = input("Enter a decimal number: ")

# Method 1: String split
integer_part, fractional_part = num.split(".")
print(f"Integer part - {integer_part}")
print(f"Fractional part - .{fractional_part}")

# Method 2: Subtraction
integer_part1 = int(float(num))
fractional_part1 = round(float(num) - integer_part1, 2)
print(f"Integer part - {integer_part1}")
print(f"Fractional part - {str(fractional_part1).lstrip('0')}")

# Method 3: math.modf()
frac, whole = math.modf(float(num))
print(f"Integer part - {int(whole)}")
print(f"Fractional part - {f'{frac:.2f}'.lstrip('0')}")