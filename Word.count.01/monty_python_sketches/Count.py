# first we need to import the OS
import os

# then we have to let users see their working directory and list it
print("contents of current working directory:\n", os.getcwd())
print(os.listdir())

# which file would the user like to use 
name_file = input("Please enter the name of the file of the word you would like to see counted")

# which word would the user like to be listed
selected_word = input("Please enter the word you would like counted")

# open the file and read it 
with open(name_file) as file_output:
    file_contents = file_output.read()

# count the amount of times the word appears
word_count = (file_contents.count(selected_word))

# write out a message for the user
message = "The word "+ selected_word + " was found " + str(word_count) + " times in this file " + name_file
print(message)

# also write out the message to another file
with open("wordcount_results.txt", mode = "w") as outside_file:
    outside_file.write(message)