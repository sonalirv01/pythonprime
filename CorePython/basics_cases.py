# # Python Fundamentals (Assignment2)
# # Note - To solve some of the assignment Qs we’ll have to learn some additional
# # logic (already mentioned as hints). The purpose of these questions is to help build
# # programming logic so even if we have to take hint for mathematical part of the
# # problem & we write the Python code on our own, it’s alright.
# # Assignment Problems


# Write a program that takes salary as input. Using conditional statements,
# calculate the final tax rate based on these rules:
# 
# • If salary < 30,000 → 5%
# • If salary is 30,000–70,000 → 15%
# • If salary > 70,000 → 25%

        # salary = int(input("Enter Salary: "))

        # if salary < 0 :
        #     print("invalid salary")
        # elif salary < 30000 :
        #     print(f"Tax rate on {salary} id 5%")
        # elif salary <= 70000 :
        #      print(f"Tax rate on {salary} id 15%")
        # else :
        #   print(f"Tax rate on {salary} id 25%")

# Write a function that takes two integers  a and b prints all even
# numbers between them (inclusive).
        # a = int(input("Enter values of a :"))
        # b = int(input("Enter values of a :"))
        # for i in range(a , b+1): 
        #     if (i %2 == 0 ):
        #      print(i)



# Q3. Write a function that prints the digits of a number, n .
# For eg: n = 312 , there are 3 digits in it 3, 1 and 2 & we need to print them.
# [Hint - The right most digit of a number N is N%10.
# And to remove the right most digit from a number, we can do N = N / 10.]
        # def print_digits(n):
        #  while n > 0:
        #         digit = n % 10      # Gets the rightmost digit
        #         print(digit)
        #         n = n // 10   

        # num = int(input("Enter a number :"))
        # print_digits(num)


# Q4. Write a function to return the count the number of digits in a number n .
        # def count_digits(n):
        #         count=0
        #         while n > 0:
        #             n % 10  
        #             count = count + 1    # Gets the rightmost digit
        #             n = n // 10   
        #         return count
        # #or shortway
        # def count_digits_short(n):
        #     return len(str(abs(n)))

        # num = int(input("Enter a number :"))
        # print(count_digits(num))
        # print(count_digits_short(num))

# Q5. Write a function to return the sum of digits of a number, n .

        # def sum_of_digits(num):
        #     sum=0
        #     while num > 0: 
        #         digits = num % 10  
        #         sum = sum+digits    # Gets the rightmost digit
        #         num = num // 10   
        #     return sum
        # num = int(input("Enter a number :"))
        # print(sum_of_digits(num))

# . Write a program to print all numbers from 1 to 100 that are divisible by both 3 and 5.

        # for i in range(1,100):
        #     if(i%3==0 and i%5==0 ):
        #         print(i) 
        

# . Design a program to continuously input a number from user & print if it is
# positive or negative until the user enters “Quit”.

        # while True:
        #     num = input("enter a number :")
        #     if num.strip().lower() == "quit":
        #         print("Exiting program.")
        #         break
            
        #     # 2. Convert to float and check positive/negative
        #     try :
        #         num = float(num)
        #         if num > 0:
        #             print("Positive")
        #         elif num < 0:
        #             print("Negative")
        #         else:
        #             print("Zero")

        #     except ValueError:
        #         print("Invalid input. Please enter a valid number or 'Quit'.")

# Q7 n
# . Let’s create a Simple that performs arithmetic operations. Create
# a function that performs addition, subtraction,
# multiplication, or division based on the parameter.
# Q8 Calculator
# calculator(a, b, operation)
# operation
# [ operation parameter can have values ‘+’ , ‘-’ , '*’ & ‘/’ .

        # 5



# . Write a function using a loop that returns if is a prime number True 
# otherwise False,
# Hint is_prime(n) True n
# [Hint -
# 1. We only check prime for 2 or numbers greater than 2. is the smallest
# prime number.
# 2
# 2. A number, , will always get divided by atleast one number in
# range [2, n-1].
# non-Prime n
# Eg - For number we’ll check in range (2, 8) & it’ll get divided by 3. So is
# non-prime & we’ll return false for it.
# 9 9
# For number we’ll check in range (2, 6) & it won’t get divided by any. So
# is prime & we’ll return true for it. ]
# 7 7
# 
        # import math
        # def is_prime():
                    
        #             while True :
        #                 num = input("Enter a number (or 'Quit' to stop): ")
        #                 if num.lower() == "quit":
        #                     break
        #                 try:
        #                     num = int(num)
        #                 except ValueError:
        #                     print("Please enter a valid whole number.")
        #                     continue

        #                 if num <= 1:
        #                     print("Not a prime number")
        #                 elif num == 2:
        #                     print("A prime number")
        #                 elif num % 2 == 0:
        #                     print("Not a prime number")
        #                 else:
        #                     for i in range(3, math.isqrt(num) + 1, 2):
        #                         if num % i == 0:
        #                             print("Not a prime number")
        #                             break
        #                     else:
        #                         print("A prime number")
        # # //is_prime()

        # ##or 
        # def is_prime2(n):
        #     if n < 2:
        #         return False

        #     for i in range(2, n):
        #         if n % i == 0:
        #             return False

        #     return True
        # n=int(input("enter a number  : "))
        # print(is_prime2(n))




# .Let’s create a “ ”. Given a secret number (already
# decided by you), write a program that asks the user to guess it and prints:
# Q10 Number Guessing Game
# •
# "Too high" if the guess is above the number
# •
# "Too low" if the guess is below
# •
# "Correct!" if the guess matches
def guess_number():
    num= 30
    while True:
        guess= input("Input your number : or quit to exit  ")
        if guess.lower()=="quit":
                break
        try:
            guess=int(guess)
        except ValueError:
            print("Enter a whole number")
            continue
        if guess < num :
                print("Too Low")
        elif guess > num:
                print("Too High")
        else:
                print("Correct")
    
guess_number()

  
