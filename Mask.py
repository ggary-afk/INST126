# create a mask to fit a password with the same length and special character

# create a variable for your password
password = "Subway"

# find the length of the password
length_of_password = len(password)

# get the masking character
character = "*"

# make your mask
mask = character * length_of_password

print("\nThe original password is:", password, 
    "\nAnd the masked version is:", mask, 
         sep = "\n", end = "\n\n")
        