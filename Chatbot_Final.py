# 3. You are working for a bank/financial institution/credit card company and you need to create a chatbot that will help new customers choose what kind of account they want and help get them started signing up

import getpass
import random

name = input("Enter your name: ")
age = int(input("Enter your age: "))
print("Hello " + name + "! Welcome to the chatbot. I work for the bank and I am here to help you set up your account.\n")

while True:
    print("1. Open a checking account \n2. Open a savings account \n3. Get more information \n4. Exit")

    account_choice = int(input("What would you like to do: "))
    if account_choice == 1:
        print("Great choice. Let me help you get started with setting up your checking account.")
        print("First I will need some more information about you.")
        full_name = input("Enter your full name: ")
        dob = input("Enter your date of birth(day-month-year): ")
        number = input("Enter your phone number: ")
        email = input("Enter your email: ")
        print("\nGreat! Now we can continue with setting up your account.\n")
        pin = getpass.getpass(prompt='Enter a 4 digit pin (that you will remember) for your account(it is hidden so just type and hit enter when you are done): ')
        print("\nThank you! Next you will need to have an initial deposit to activate your account.")
        deposit = float(input("How much would you like to deposit. There is a minimum of $100: "))
        while deposit < 100.00:
            deposit = float(input("How much would you like to deposit. There is a minimum of $100: "))
        print("Great! Thank you for depositing $" + str(deposit) + " into your account. We are almost done!")
        account_ID = random.randint(1000,10000)
        print("Your account ID is " + str(account_ID) + "\n")

    elif account_choice == 2:
        print("Great choice. Let me help you get started with setting up your savings account.")
        print("First I will need some more information about you.")
        full_name = input("Enter your full name: ")
        dob = input("Enter your date of birth(day-month-year): ")
        number = input("Enter your phone number: ")
        email = input("Enter your email: ")
        print("Thank you! Next you will need to have an initial deposit to activate your account.")
        deposit = float(input("How much would you like to deposit. There is a minimum of $100: "))
        while deposit < 100.00:
            deposit = float(input("How much would you like to deposit. There is a minimum of $100: "))
        print("Great! Thank you for depositing $" + str(deposit) + " into your account. We are almost done!")
        account_ID = random.randint(1000,10000)
        print("Your account ID is " + str(account_ID) + "\n")

    elif account_choice == 3:
        print("Great! You want to learn a bit more about your options. \nChecking Accounts are great for everyday transactions. \nSavings account are better for earning interest on deposited money.")
    elif account_choice == 4:
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again!")
