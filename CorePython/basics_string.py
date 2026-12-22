        # input_text=input("input text to check palindrome racecar: ")
        # if input_text == "".join(reversed(input_text)) :
        #     print(f"{input_text} is palindrome")
        # else :
        #     print("not a palindrome")
            
        # if input_text == input_text[::-1] :
        #      print(f"{input_text} is palindrome")
        # else :
        #     print("not a palindrome")

        # reversed_text=''
        # for char in input_text:
        #     reversed_text=char+reversed_text
        # if input_text == reversed_text :
        #       print(f"{input_text} is palindrome")
        # else :
        #     print("not a palindrome")
 

 # to check average of  given list of intergers
        # list_of_nums = [2,3,5,6,8]
        # if list_of_nums :
        #     sum=0
        #     for i in list_of_nums :
        #         sum= sum+i

        #     print(sum/len(list_of_nums))
        # else :
        #     print("list is empty")


#Input two lists of integers from the user. Merge them into one list and sort the 
        # list1=list(map(int, input("Enter values of 1st list seperated by space: ").split()))
        # list2=list(map(int, input("Enter values of 2nd list seperated by space: ").split()))
        # merged_list=sorted(list1+list2)
        # print("sorted merged list",merged_list)
    #or
    # list_1=[int(x) for x in input("Enter values of 1st list seperated by space: ").split()]
    # list_2=[int(x) for x in input("Enter values of 2nd list seperated by space: ").split()]
        # merged_sorted = sorted([*list_1, *list_2])
        # print("Merged and sorted:", merged_sorted)
    #or
        # list_1.extend(list_2)
        # sorted_list=list_1.sort()
        # print("sorted list",list_1)

    #or using range and bubble sort
        # merged = list_1 + list_2
        # n = len(merged)
        # for i in range(n):
        #     for j in range(0, n - i - 1):
        #         if merged[j] > merged[j + 1]:
        #             merged[j], merged[j + 1] = merged[j + 1], merged[j]

        # print("Merged and sorted:", merged)

    #  or using function and range    
        # def get_list(name):
        #     n = int(input(f"How many numbers in {name}? "))
        #     nums = []
        #     for i in range(n):
        #         nums.append(int(input(f"Enter number {i + 1}: ")))
        #     return nums

        # list1 = get_list("List 1")
        # list2 = get_list("List 2")

        # print("Merged and sorted:", sorted(list1 + list2))


# Given a tuple of integers, create : tuple of all even and all odd number
    # tpl=(2,3,4,7,8,5,9)
    # even_tpl=[]
    # odd_tpl=[]

    #     # for i in tpl:
    #     #     if i%2==0:
    #     #         even_tpl.append(i)
    #     #     elif i%2!=0:
    #     #         odd_tpl.append(i)

    #     #or
    # even_tpl = tuple(num for num in tpl if num % 2 == 0)
    # odd_tpl = tuple(num for num in tpl if num % 2 != 0)
    # print("even tuple: ",even_tpl)
    # print("odd tuple: ",odd_tpl)

# Create a dictionary where:
# • Keys = student names
# • Values = marks (integer)
# Write a menu-based program where user presses a key (’A’, ‘B’, ‘C’, ‘D’)
# depending on the operation they want to perform on the dictionary:
# 1. A - Add a student
# 2. B - Update marks
# 3. C - Search for a student
# 4. D - Display all students and marks
        # student_dct={}
        # while True:
        #     print("\n--- Student Marks Menu ---")
        #     print("A - Add a student")
        #     print("B - Update marks")
        #     print("C - Search for a student")
        #     print("D - Display all students and marks")
        #     print("E - Exit")
        #     choice = input("Enter your choice (A/B/C/D/E): ").strip().upper()
        #     if choice == "A":
        #         name = input("Enter student name: ").strip()
        #         #  before adding the student check if name already exists
        #         if name in student_dct:
        #                 print(f"{name} already exists! Use option 'B' to update marks.")
        #         else:
        #             marks = int(input("Enter marks (integer): "))
        #             student_dct[name] = marks
        #             print(f"Added {name} with {marks} marks.")
        #     elif choice == "B":
        #         name = input("Enter student name to update: ").strip()
        #         #  before updating the student check if name exists otherwise create first
        #         if name in student_dct:
        #             marks = int(input("Enter marks (integer): "))
        #             student_dct[name] = marks
        #             print(f"Added {name} with {marks} marks.")
        #         else:
                
        #              print(f"{name} doesn't exists! Use option 'A' to add student first.")
        #     elif choice == "C":
        #         name = input("Enter student name to search")
        #         if name in student_dct :
        #             print(f"Added {name} with {marks} marks.")
        #         else :
        #          print(f"Student {name} not found in the dictionary")
        #     elif choice == "D":
        #         if not student_dct:
        #                 print("No student records found.")
        #         else:
        #             print("\n--- All Students & Marks ---")
        #             for name, marks in student_dct.items():
        #                 print(f"{name}: {marks}")

        #     elif choice == 'E':
        #         print("Exiting program!")
        #         break
        #     else:
        #         print("Invalid choice. Please press A, B, C, D, or E.")
# Given a list of words:
# words = ["apple", "banana", "kiwi", "cherry", "mango"]
# Create a dictionary that maps each word to its length.
# Example:
# {"apple": 5, "banana": 6, "kiwi": 4, ...}
    # words = ["apple", "banana", "kiwi", "cherry", "mango"]

    # word_lengths = {word: len(word) for word in words}
    # print(word_lengths)
#or 
        # words = ["apple", "banana", "kiwi", "cherry", "mango"]
        # word_lengths = {}

        # for word in words:
        #     word_lengths[word] = len(word)

        # print(word_lengths)

# Write a program that takes a string from the user and prints the number of
# spaces in the string
        # text=input("Enter text: ");
        # # print("number of spaces are : ",text.count(" "))
        # count=0
        # for char in text :
        #     if char == " ":
        #         count=count+1
                    
        # print("number of spaces in text :", count)

# Write a program to check whether two lists share no common elements.
# list1=[int(x) for x in input("Enter values of 1st list seperated by space: ").split()]
# list2=[int(x) for x in input("Enter values of 2nd list seperated by space: ").split()]

    # if set(list1).isdisjoint(list2):
    #     print("The lists have no common elements.")
    # else:
    #     print("The lists share at least one common element.")
#or using loop
    # common=0;
    # for item in list1 :
    #     if item in list2 :
    #           common=common+1
        
    # if common > 0:
    #      print(f"List  have {common} common values")
    # else:
    #      print("List dont have common values")

#or 
# common_elements = set(list1) & set(list2)

# if not common_elements:
#     print("Lists don't have common values")
# else:
#     print(f"Lists have {len(common_elements)} common values: {common_elements}")


#  Given a list, print all elements that appear more than once in the list.
    # list1=[int(x) for x in input("Enter values of 1st list seperated by space: ").split()]
    # seen=set()
    # duplicates=set()
    # for item in list1 :
    #     if item in seen:
    #         duplicates.add(item)
    #     else :
    #         seen.add(item)
    # print("Duplicates are :",duplicates)

# Ask the user for a string and print:
# • All unique characters
# • The count of unique characters
          
    # input_text=input("Enter a string : ")
    # counts={}
    # for char in input_text :
    #     if char != " ":  # Skips spaces
    #         counts[char] = counts.get(char,0)+1
    # for char, count in counts.items():
    #     print(f"{char}: {count}")

   


