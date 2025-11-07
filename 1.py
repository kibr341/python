#1. Create a dictionary of five countries and their capitals. Write a function that takes a country name as input and returns
# its capital.


capitals = {"usa":"washington d.c",
            "india":"new delhi",
            "china":" beijing",
            "eritrea":"asmara",
          "ethiopia":"adisababa"}
print(capitals.get("usa"))
#2. Make a dictionary of student names and their scores. Write a function to find the student with the highest score.
# Dictionary containing student names and their scores
students = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78,
    "Diana": 95,
    "Ethan": 88
}

# Find the student with the highest score
highest_student = max(students, key=students.get)
highest_score = students[highest_student]

# Display the result
print(f"The highest scoring student is {highest_student} with a score of {highest_score}.")
#3. Create a nested dictionary of three employees, each with keys for name, age, and salary. Write a function to give each employee a
# 10% raise and print the updated dictionary.
# Create nested dictionary of employees
employees = {
    'emp1': {'Name': 'za', 'Age': 19, 'Salary': 69},
    'emp2': {'Name': 'zk', 'Age': 26, 'Salary': 80},
    'emp3': {'Name': 'zm', 'Age': 49, 'Salary': 89}
}
# Function to give each employee a 10% raise
def give_raise(emp_dict):
    for emp in emp_dict.values():
        emp['Salary'] = round(emp['Salary'] * 1.10, 2)
# Apply the raise
give_raise(employees)

# Print updated dictionary
print("Updated Employee Dictionary:")
for key, value in employees.items():
    print(key, ":", value)

#4. Write a Python program to add a key to a dictionary
#Sample Output
#dictionary = {"Name" : "Ram" , "Age" : 23}
#add_key = {"City" : "Salem"}
#dictionary = {'Name' : 'Ram', 'Age' : 23, 'City' : 'Salem'}
# Original dictionary
dictionary = {"Name": "Ram", "Age": 23}

# New key-value pair to add
add_key = {"City": "Salem"}

# Add the new key to the dictionary
dictionary.update(add_key)

# Print the updated dictionary
print("Updated dictionary:", dictionary)
#5. Write a Python program to concatenate following dictionaries to create a new one.
#Sample Output
#Dictionary 1 = {"Name" : "Ram" , "Age" : 23}
#Dictionary 2 = {"City" : "Salem", "Gender" : "Male"}
#Concatenate Dictionaries = {'Name' : 'Ram', 'Age' : 23, 'City' : 'Salem', 'Gender': 'Male'}
# Given dictionaries
dict1 = {"Name": "Ram", "Age": 23}
dict2 = {"City": "Salem", "Gender": "Male"}

# Concatenate (merge) both dictionaries
concatenated_dict = dict1.copy()   # Make a copy of dict1
concatenated_dict.update(dict2)    # Add items from dict2

# Print the result
print("Concatenate Dictionaries =", concatenated_dict)
#6. Write a Python program to check whether a given key already exists in a dictionary.
#Sample Output
#{'Name' : 'Ram', 'Age' : 23,}
#Key = Name
#Key is Available in the Dictionary
# Given dictionary
dictionary = {'Name': 'Ram', 'Age': 23}

# Key to check
key = 'Name'

# Check if key exists
if key in dictionary:
    print("Key is Available in the Dictionary")
else:
    print("Key is Not Available in the Dictionary")
#7. Write a Python program to iterate over dictionaries using for loops.
#Sample Output
#{"Name" : "Ram" , "Age" : 23 , "City" : "Salem", "Gender" : "Male"}
#Name : Ram
#Age : 23
#City : Salem
#Gender : Male
# Given dictionary
dictionary = {"Name": "Ram", "Age": 23, "City": "Salem", "Gender": "Male"}

# Iterate using for loop
for key, value in dictionary.items():
    print(f"{key} : {value}")
