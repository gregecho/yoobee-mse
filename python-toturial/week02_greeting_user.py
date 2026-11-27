def greet():
    user_fullName = input("Please enter your fullname, separated by a single space: ")
    separated_index = user_fullName.find(' ')
    # Use string slicing to extract the first and last names.
    firstName = user_fullName[0:separated_index].capitalize()
    lastName = user_fullName[separated_index+1:].capitalize()

    print(f"Hi {firstName} {lastName}")

greet()