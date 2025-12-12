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