# Import the OS
import os
import sys
import countlib

# create results list
results_list = []

try:
    print("Your current working directory:",os.getcwd())
    print("and your current directory contents:",os.listdir())

    # Check if user provided the file path
    if len(sys.argv) > 1: 
        Possible_path = sys.argv[1]
        if os.path.isfile(Possible_path):
            file_path = Possible_path
            path_is_working = True
        else:
            print("File is not found please type it below")
            path_is_working = False         
    else:
        path_is_working = False

    # Ask the user what they want to count
    user_words = input("What words would you like to see counted?: \n")
    user_words_search = [word.strip() for word in user_words.split(',')]

    # Make sure the user does not enter too many words
    if len(user_words_search) > 10:
        raise ValueError("Error this is too many words to count, please only count ten words or less")

    #Ask the user if they want their search to be case sensetive 
    case_choice = input("Would you like your search to be case sensetive?(yes or no): \n")

    #keep asking user to enter a valid path
    while not path_is_working:
        file_path = input("Enter the path to the file you want to search: \n")
        if os.path.isfile(file_path): 
            path_is_working = True
            print(f"Great, looking through the file now{file_path}\n")
        else:
            print("That is not a valid path, try again")    

    #Open the user's chosen path and read out its contents
    with open(file_path, "r") as connected_file:
         contents = connected_file.read()

         print("results:")
         for search_word in user_words_search:
            word_count = countlib.count_one_word(contents,search_word,case_choice)

            result_message = "The word " + search_word + " was found " + str(word_count) + " times in this file: "
            print(result_message)
            #create a dictionary for the results
            result_dict = {
                'word': search_word,
                'data': (file_path, word_count)
            }
            results_list.append(result_dict)

except ValueError as e:
    print(e)

#Write the message to the outside file
if results_list:
    with open("wordcount_results.csv",mode ="w") as outside_file:
        for item in results_list:
            word = item['word']
            path = item['data'][0]
            count = item['data'][1]
            csv_line = f"{word},{path},{count}\n"
            outside_file.write(csv_line)
#Add some comments and doc strings 


        






