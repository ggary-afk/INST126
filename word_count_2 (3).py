##############################################################################
# ASSIGNMENT GRADING DETAILS
##############################################################################
# PATTERNS

#######################################
# Patterns not yet completed

# PATT 2.3: correctly concatenated strings (without f-strings)
# PATT 5.6: used `if:` to avoid an error that might happen based on user input
# PATT 5.8: used `raise` to create an error to manage user behavior

#######################################
# Patterns completed in this assignment

# PATT 3.1: used an object method (e.g., string method) appropriately
# PATT 3.2: imported (and used) a Standard Library module
# PATT 4.1: correctly used `open()` inside a `with ... as:` block
# PATT 4.2: used `input()` to get user input
# PATT 4.3: read in values from a file
# PATT 4.4: wrote values to a file
# PATT 5.1: correctly used `if:` block to control program behavior
# PATT 5.2: correctly used `else:` block to control program behavior
# PATT 5.3: correctly used `elif:` block to control program behavior
# PATT 5.4: correctly used basic boolean comparison operator
# PATT 5.5: correctly used boolean function (e.g., `isinstance`, `isfile`, `exists`)
# PATT 5.7: error handling using `try: except:` blocks

#######################################
# Patterns previously completed

# PATT 1.1: correctly assigned a value to a variable
# PATT 1.2: used good, consistent, descriptive variable-naming style
# PATT 2.1: correctly supplied an argument to a function (unnamed)
# PATT 2.2: correctly supplied an argument to a function (named)
# PATT 8.1: used comments to explain/outline the steps in the code

##############################################################################
# ANTIPATTERNS

#######################################
# Antipatterns still uncleared


#######################################
# Antipatterns cleared in this assignment


#######################################
# Antipatterns new in this assignment

# ANTI 5.1: used print...exit in place of proper raise <Exception>

##############################################################################
# COMMENTS

##############################################################################
# STUDENT CODE BEGINS BELOW

#Import the os
import os
import sys
#Show the user where they are
print("current working directory:", os.getcwd())
print("Directory Contents:", os.listdir())

#Ask user what they want their path to be
file_path = input("Enter your path to the file you want to search:\n")

#Ask the user what word or phrase they want to count
search_item = input("enter what you want counted:\n")

#Ask the user if they want the search to be case sensitive
case_item = input("do you want your search to be case sensitive? type either yes or no:\n")

# Check for existant path 
if not os.path.exists(file_path):
    print("Thats not a valid file path")

#Check if they chose to enter more than two words
if search_item.count(' ') > 1:
    print("Error the search is limited to either one or two words please run the program again with this in mind")
    sys.exit()

#Try to catch the filenotfound error
try:
    with open(file_path, "r") as file_connected: 
        contents = file_connected.read()
except FileNotFoundError:
    print("\nError that file was not found")
    file_path = input("please enter a correct file path\n")
    try:
        with open(file_path, "r") as file_connected:
            contents = file_connected.read()
    except FileNotFoundError:
        print("Sorry that file still wasn't found")
        sys.exit()

#Decide how to count 
if case_item.lower() == "no":
    word_count = contents.lower().count(search_item.lower())
elif case_item.lower() == "yes":
    word_count = contents.count(search_item)
else:
    print("this is an invalid choice for your case resorting to default")
    word_count = contents.count(search_item)

#Show the results
result_message = f"The word '{search_item}' was found {word_count} times in this file: {file_path}"
print(result_message)

#Print out the message to file # also write out the message to another file
with open("wordcount_results.txt", mode = "a") as outside_file:
    outside_file.write(result_message)
