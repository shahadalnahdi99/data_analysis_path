# Programmer: shahadalnahdi99
# Python101 Final Project #
# Create a Phone Number dictionary #
#

# Create the Dictionary containing the phone numbers and their owners
phone_numbers = {'1111111111': 'Amal', '2222222222': 'Mohammed','3333333333': 'Khadijah', '44444444444': 'Abdullah', '5555555555': 'Rawan', '6666666666': 'Faisal', '7777777777': 'Layla'}
#
# Create a function to search for the Number Owner
def searching_number_owner(phone_num):
    # Boolean flag used to confirm if the inserted number contains symbols or letters other than just digits
    all_digits = True

    # Check if number length doesn't equal 10
    if len(phone_num) != 10:
        print("This is an invalid number --> Phone Number Should Be 10 Digits Long")

    # Check if number length is exactly 10
    elif len(phone_num) == 10:
        for n in phone_num:
            if(not n.isdigit()):
                print("A Phone Number should contain only digits!")
                all_digits = False  # Once a non-digit character is found, change the boolean flag value to False
                break   # Once a non-digit character is found we break the loop immediately

    # If statement to print number owner name if it exists in our dictionary
    if phone_num in phone_numbers:
        print("Number Owner: " + phone_numbers[phone_num])

    # Statement to print if the entered number is a 10-digits valid number BUT it wasn't found in our dictionary
    elif (len(phone_num) == 10) and (all_digits) and (phone_num not in phone_numbers):
        print("Sorry, the phone number is not found")


# Create a function to search for the Phone Number
def searching_phone_num(owner_name):
    found_keys = []
    for key, value in phone_numbers.items():    # We iterate through the dictionary items/pairs to find the key(phone number) associated with the value(owner name) the user entered
        if value == owner_name:     # check if value found equals the owner name
            found_keys.append(key)  # Once a match for the owner name has been found, we add the associated phone number to the found_keys array we have just created
            print(f"\nPhone Number of {owner_name} is: {found_keys}\n")     # Print the Owner Name and his/her Phone Number
    if found_keys == []:
        print(f"Sorry, {owner_name} is not registered in our Phone Number Dictionary...")


# Create a function to ask user to choose which operation to perform
def searching_phone_num_dic():
    value = input("\nChoose From Menu Which Operation To Perform?\n(Enter 1 for 'Phone Number Search' OR 2 for 'Number Owner Name' OR 3 to 'Add New Record' 4 to 'Terminate Program Execution')\n")

    if value == '1':    # Perform a Phone Number Search
        name_to_search_num = input("\nEnter Number Owner Name to search for associated Phone Number:  ")
        searching_phone_num(name_to_search_num)

    elif value == '2':  # Perform a Number Owner Name Search
        num_to_search_name = input("\nEnter Phone Number to search for associated Number Owner Name:  ")
        searching_number_owner(num_to_search_name)

    elif value == '3':
        print(f"\nEnter Phone Number and Owner Name: ")
        num = input("Phone Number:  ")
        name = input("Owner Name:  ")
        add_new_record(num, name)

    elif value == '4':
        print("Program Execution Terminated Successfully.... See You Soon ^_^")
        return 0;

    else:   # If a user entered another input (other than 1 or 2)
        print("\nPlease Enter a Valid Input..!\n")

    cond = 1  # Variable to be used for the while loop continuity condition
    while cond == 1:
            result = searching_phone_num_dic()   # Function used to ask the user which search operation to perform
            if result == 0:
                break

# Create a function to add a new record to the dictionary
def add_new_record(num, name):
    phone_numbers[num] = name   # Add number-name pairs
    print(f"\nNew Record Added\nNumber: {num}\nName: {name}")   # Print the new record values (Phone Number and Number Owner Name)

#  --------------  Testing the program with different parameters to check its behavior and find any errors including logical errors --------------

# add_new_record('1234512345', 'Raghad')
# searching_number_owner('1111111111')
# searching_number_owner('ssssssssss')
# searching_number_owner('2020201')
# searching_number_owner('199999999A')
# searching_number_owner('2020201')
# searching_number_owner('1010101010')

searching_phone_num_dic()

print(f"\n{phone_numbers}")     # Print all records in the Phone Number Dictionary
