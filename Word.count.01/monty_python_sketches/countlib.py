def count_one_word(file_contents: str, target_word: str, case_sensitivity: str) -> int:
    """
    Count how many times the target word shows up in the text
   
    Track the if the user wants to make the program upper or lowercase

    if the user says no then make it lowercase 

    if they say yes then make it uppercase

    if they don't say anything at all then default 


    Return the total amount of times that the word appears in the text
    """

    # Clean the search word
    fixed_search_word = target_word.strip()

    if case_sensitivity.lower() == "no":
        word_count = file_contents.lower().count(fixed_search_word())
  
    elif case_sensitivity.lower() == "yes":
        word_count = file_contents.count(fixed_search_word)
    
    else:
        print("This is not a valid option, using default settings")
        word_count = file_contents.count(fixed_search_word)

    return word_count




