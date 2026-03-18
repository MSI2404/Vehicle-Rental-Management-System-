def accountant():

    while True:
        # display the menu
        print("Option 1- Record new payment")
        print("option 2- Update existing payment")
        print("option 3- Generate income summary")
        print("option 4- Generate outstanding payment")
        print("option 5- Generate monthly financial summary")
        print("option 6- Go back to the previous menu")

        #try except block for invalid input and error handling
        try:
            user_selection = int(input("choose an option: "))
            if user_selection < 1 or user_selection > 6:
                print("invalid input, enter a number between 1 and 6.")
                continue
        except ValueError:
            print("invalid input, please enter a number.")
            continue

        if user_selection == 1:
            add_new_payment()
        elif user_selection == 2:
            update_payment()
        elif user_selection == 3:
            income_summary()
        elif user_selection == 4:
            outstanding_payment()
        elif user_selection == 5:
            monthly_summary()
        elif user_selection == 6:
            print("Going back to the previous menu")
            break


# add new payment function
def add_new_payment():

    payment_entry = []
    records = []
    try:
        with open('payments.txt', 'r') as readAccountantTextFile:
            for l in readAccountantTextFile:
                records.append(l.strip().split(", "))
    except FileNotFoundError:
        print("payments.txt file not found")

    while True:
        payment_code = input("please enter the payment code or press 0 to return to previous menu: ").strip()

        if payment_code == "":
            print("payment code cannot be empty")
            continue
        if payment_code == "0":
            return

        duplicates = False
        for record in records[1:]:  # skip header
            if payment_code == record[0]:
                duplicates = True
                print("Payment code already exists. Please enter a unique payment code.")
                break

        if duplicates:
            continue


        payment_entry.append(payment_code.upper())
        break


    # checks if the payment amount entered and appends if valid
    while True:
        try:
            payment_amount = int(input("please enter the payment amount: "))
            if payment_amount <= 0:
                print("payment amount should be greater than 0.")
            else:
                payment_entry.append(payment_amount)
                break
        except ValueError:
            print("invalid input, please enter a number.")



    # checks if date of payment is valid and appends to payment_entry
    while True:

            date_of_payment = input("please enter the date of payment: ")
            if len(date_of_payment) !=10 :
                print("date of payment should be 10 digits.")
            elif date_of_payment[2] != "/" or date_of_payment[5] != "/":
                print("Invalid format. Use DD/MM/YYYY.")
            else:
                payment_entry.append(date_of_payment)
                break

    # payment status validity check and appends to payment_entry if valid
    while True:
        payment_status = input("please enter the payment status: ").lower()
        if payment_status == "paid" or payment_status == "unpaid":
              payment_entry.append(payment_status)
              break
        else:
            print("payment status can only be paid or unpaid.")



    #customer ID validation for format, appends if format is valid
    while True:
        customer_id = input("please enter the customer ID: ").strip()
        if len(customer_id) == 0:
            print("customer ID cannot be empty.")
        else:
            payment_entry.append(customer_id)
            break

    #rental ID try and except blocks
    while True:
        rental_id = input("please enter the rental ID: ")
        if len(rental_id) ==0:
            print("rental ID cannot be empty.")
        else:
            payment_entry.append(rental_id)
            break

    # provide a menu for user to choose the car model and append to the list

    while True:
        print("please select the model of the car that was rented out")
        print("1. Lamborghini Urus")
        print("2. Ferrari 488")
        print("3. Mercedes E-class")
        print("4. BMW M4")
        print("5. Audi R8")

        try:
            option = int(input("please enter the option: "))

            if option == 1:
                payment_entry.append("Lamborghini Urus")
                break
            elif option == 2:
                payment_entry.append("Ferrari 488")
                break
            elif option ==3:
                payment_entry.append("Mercedes E-class")
                break
            elif option ==4:
                payment_entry.append("BMW M4")
                break
            elif option ==5:
                payment_entry.append("Audi R8")
                break
            else:
                print("invalid input, please enter a number shown.")

        except ValueError:
            print("invalid input, please enter a number shown.")

# programmer will continue to add new models if they are added to the fleet



    # if all validations are passed, the payment_entry list is added to file
    try:
        with open('payments.txt', 'a') as paymentEntryFile:
            content = ""
            for contents in payment_entry:
                content = content + str(contents) + ", "
            paymentEntryFile.write(content[:-2] + "\n")
    except FileNotFoundError:
        print("payments.txt file not found")


#update payment function
def update_payment():
    records = []

    with open('payments.txt', 'r') as readAccountantTextFile:
        for l in readAccountantTextFile:
            records.append(l.strip().split(", "))
    while True:

        monthly_summary()
        pay_code = input("Please enter the payment code that you want to update: ").strip()

        found = False
        row_index = 1  #  1 so that we can skip header row

        for record in records[1:]:
            if record[0] == pay_code:
                found = True
                break
            row_index += 1

        if not found:
            print("Payment code doesn't exist, please try again.")
            continue

        print("Found payment code")
        print("Please choose the field that you want to update:")
        print("1. Payment Amount")
        print("2. Payment Date")
        print("3. Payment Status")
        print("4. Delete entire row")
        print("6. Go back to the previous menu")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input, please enter a number shown.")
            continue
        # Update amount
        if choice == 1:
            while True:
                try:
                    new_amount = int(input("Please enter the updated payment amount: "))
                    if new_amount <= 0:
                        print("Amount must be greater than 0.")
                        continue
                    records[row_index][1] = new_amount
                    print("Payment amount updated successfully.")
                    break
                except ValueError:
                    print("Invalid input, enter a number.")
        # Update date
        elif choice == 2:
            while True:
                updated_date = input("Please enter the updated payment date (DD/MM/YYYY): ").strip()
                if len(updated_date) != 10 or updated_date[2] != "/" or updated_date[5] != "/":
                    print("Invalid format. Use DD/MM/YYYY.")
                    continue
                records[row_index][2] = updated_date
                print("Payment date updated successfully.")
                break
        # updates the status of payment
        elif choice == 3:
            while True:
                updated_status = input("Please enter the updated payment status (paid/unpaid): ").strip().lower()
                if updated_status not in ["paid", "unpaid"]:
                    print("Payment status can only be 'paid' or 'unpaid'.")
                    continue
                records[row_index][3] = updated_status
                print("Payment status updated successfully.")
                break
        # delete the entire row if user wants to edit more than what is offered in options
        elif choice == 4:
            del records[row_index]
            print("Row deleted successfully. Please go back and add a new payment record if needed.")

        elif choice == 6:
            break

        else:
            print("Invalid choice, please enter 1-4.")
            continue

        # Write the updated list back to file
        with open('payments.txt', 'w') as updatedFile:
            for r in records:
                l = ""
                for items in r:
                    l += str(items) + ", "
                updatedFile.write(l[:-2] + "\n")

        break


# provide income summary function

def income_summary():
    income_list = []
    total = 0
    try:
        with open("payments.txt", "r") as incomeFile:
            for i in incomeFile:
                income_list.append(i.strip().split(", "))

            for counter in income_list[1:]:
                total += int(counter[1])
    except FileNotFoundError:
        print("payments.txt file not found")

    print("Income total: MYR " + str(total))


# function to display outstanding statements
def outstanding_payment():
    # All late payments have a 5% late fee added to the amount
    outstanding_list = []
    with open('payments.txt', 'r') as readAccountantTextFile:

        for lines in readAccountantTextFile:
            outstanding_list.append(lines.strip().split(", "))
        print("outstanding payment list")
        print("PLEASE NOTE THAT ALL OUTSTANDING PAYMENTS HAVE THE 5% LATE FEE APPLIED")
        print("-" * 130)

        for heading in outstanding_list[0]:
            print(f"{heading:20}", end="")
        print()

        for payment in outstanding_list[1:]:
            if payment[3].lower() == "unpaid":
                for index in range(len(payment)):
                    if index == 1:
                        print(f"{payment[index]:^20}", end="")
                    else:
                        print(f"{payment[index]:20}", end="")
                print()


# function to provide monthly summary
def monthly_summary():
    records = []
    try:
        with open('payments.txt', 'r') as readAccountantTextFile:
            for l in readAccountantTextFile:
                records.append(l.strip().split(", "))
        print("Accountant File")
        print("-" * 130)

        for heading in records[0]:
            print(f"{heading:20}", end="")


        for items in records[1:]:
            for index in range(len(items)):
                if index == 1:
                    print(f"{items[index]:^20}", end="")
                else:
                    print(f"{items[index]:20}", end="")
            print()
    except FileNotFoundError:
        print("payments.txt file not found")

accountant()










