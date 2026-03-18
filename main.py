def main():
    while True:
        print("Welcome to abc vehicle rental manager! Please choose an option below: ")
        print("1. Administrator")
        print("2. Accountant")
        print("3. customers")
        print("4. Rental officer")
        print("5. Exit")

        user_choice = input("Enter your choice: ")
        if user_choice == "1":
            administrator_function()
        elif user_choice == "2":
            accountant()
        elif user_choice == "3":
            customer_function()
        elif user_choice =="4":
            rentals_function()
        elif user_choice == "5":
            print("Thank you for using abc vehicle rental manager")
            break
        else:
            print("Invalid choice")
            continue





def administrator_function():
    saved_password = "Admin1234"
    while True:
        print("welcome administrator! please enter your password!: ")
        password = input()
        if password == saved_password:
            print("Welcome!")
        else:
            print("password incorrect")
            continue

        print("choose an option: ")
        print("1. Add new vehicles")
        print("2. Update vehicle information")
        print("3. view payments")
        print("4. View customer information")
        print("5. View rental information")
        print("6. Generate available vehicle report")

        user_choice = input("please choose an option: ")
        if user_choice == "1":
            add_vehicle()
        elif user_choice == "2":
            update_vehicle()
        elif user_choice == "3":
            monthly_summary()
        elif user_choice == "4":
            customer_summary()
        elif user_choice == "5":
            rentals_summary()
        elif user_choice == "6":
            vehicle_summary()
        else:
            print("invalid input! please try again.")
            continue
        break

def add_vehicle():
    vehicles = []
    vehicles_add = []
    with open("car.txt", "r") as vehicles_file:
        for line in vehicles_file:
            vehicles.append(line.strip().split(", "))
        # print(vehicles)
    # checking for valid vehicle ID and if it is valid, then append to the new list
    while True:
        vehicle_id = input("enter vehicle ID: ")
        if vehicle_id == "":
            print("vehicle ID cannot be empty!")
            continue

        for ids in vehicles[1:]:
            if ids[0] == vehicle_id:
                print("vehicle ID already exists.  Please enter a unique vehicle ID.")
                break
        else:
            vehicles_add.append(vehicle_id)
            break

        # checking if YOM is valid and if it checks all validations, add to the list
    while True:
        vehicle_yom = int(input("enter vehicle YOM: "))

        if vehicle_yom <= 0:
            print("vehicle YOM cannot be negative.")
            continue
        if vehicle_yom <= 2000:
            print("No vehicle with YOM available.")
            continue
        else:
            vehicles_add.append(vehicle_yom)
            break
    while True:
        vehicle_brand = input("enter vehicle brand: ")
        if vehicle_brand == "":
            print("vehicle brand cannot be empty.")
            continue
        else:
            vehicles_add.append(vehicle_brand)
            break
    while True:
        vehicle_model = input("enter vehicle model: ")
        if vehicle_model == "":
            print("vehicle model cannot be empty.")
            continue
        else:
            vehicles_add.append(vehicle_model)
            break
    while True:
        vehicle_chassis = input("enter vehicle chassis ID: ")
        if vehicle_chassis == "":
            print("vehicle chassis cannot be empty.")
            continue
        if len(vehicle_chassis) > 12:
            print("vehicle chassis cannot be longer than 12 characters.")
            continue
        else:
            vehicles_add.append(vehicle_chassis)
            break

    with open("car.txt", "a") as vehicleAppend:
        content = ""
        for contents in vehicles_add:
            content = content + str(contents) + ", "
        vehicleAppend.write(content[:-2] + "\n")
    print("New vehicle added successfully!")

def update_vehicle():
    vehicles_lst = []
    vehicles_update = []
    with open("car.txt", "r") as vehicles_file:
        for line in vehicles_file:
            vehicles_lst.append(line.strip().split(", "))

    while True:

        vehicle_summary()
        vehicle_code = input(
            "Please enter the vehicle code that you want to update(press 9 to exit): ").strip()

        if vehicle_code == "9":
            print("exited successfully!")
            break

        found = False
        row_index = 1  # 1 so that we can skip header row

        for record in vehicles_lst[1:]:
            if record[0] == vehicle_code:
                found = True
                break
            row_index += 1

        if not found:
            print("code doesn't exist, please try again.")
            continue

        print("1- YOM")
        print("2- Brand")
        print("3- Model")
        print("4- Chassis")
        print("5- Delete last entry")
        print("press 9 to return to the previous menu")
        user_choice = int(input("choose the field you would like to update: "))

        if user_choice == 1:
            try:
                updated_yom = int(input("enter new YOM value: "))
                if updated_yom <= 0:
                    print("YOM cannot be negative.")
                    continue
                if updated_yom <= 2000:
                    print("No YOM available.")
                    continue

                vehicles_lst[row_index][1] = updated_yom


            except ValueError:
                print("invalid input, please enter a number shown.")

        elif user_choice == 2:
            updated_brand = input("enter new Brand: ")
            if updated_brand == "":
                print("Brand cannot be empty.")
                continue

            vehicles_lst[row_index][2] = updated_brand

        elif user_choice == 3:
            updated_model = input("enter new Model: ")
            if updated_model == "":
                print("Model cannot be empty.")
                continue
            vehicles_lst[row_index][3] = updated_model

        elif user_choice == 4:
            updated_chassis = input("enter new Chassis: ")
            if updated_chassis == "":
                print("Chassis cannot be empty.")
                continue
            if len(updated_chassis) < 12:
                print("Chassis must be greater than 12 characters.")
                continue

            vehicles_lst[row_index][3] = updated_chassis

        elif user_choice == 5:
            vehicles_lst.pop(row_index)
            print("row deleted successfully!")


        elif user_choice == 9:
            break

        with open("car.txt", "w") as vehicleWrite:
            for row in vehicles_lst:
                line = ""
                for item in row:
                    line = line + str(item) + ", "
                vehicleWrite.write(line[:-2] + "\n")

def vehicle_summary():
    recording = []
    try:
        with open('car.txt', 'r') as carTextFile:
            for l in carTextFile:
                recording.append(l.strip().split(", "))
        print("car File")
        print("-" * 130)

        for heading in recording[0]:
            print(f"{heading:20}", end="")
        print()

        for items in recording[1:]:
            for index in range(len(items)):
                if index == 1:
                    print(f"{items[index]:<20}", end="")
                else:
                    print(f"{items[index]:20}", end="")
            print()
    except FileNotFoundError:
        print("car.txt file not found")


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



def customer_function():
    saved_password = "Customerinfo"
    while True:
        print("welcome! please enter your password!: ")
        password = input()
        if password == saved_password:
            print("Welcome!")
        else:
            print("password incorrect")
            continue

        print("choose an option: ")
        print("1. Add new customer")
        print("2. Update customer information")
        print("3. search for a customer")
        print("6. Generate customer report")

        user_choice = input("please choose an option: ")
        if user_choice == "1":
            add_customer()
        elif user_choice == "2":
           update_customer()
        elif user_choice == "3":
            search_customer()

        elif user_choice == "6":
            customer_summary()
        else:
            print("invalid input! please try again.")
            continue
        break


def add_customer():
    customers=[]
    customers_add=[]
    with open("customer.txt","r")as customers_file:
        for line in customers_file:
            customers.append(line.strip().split(", "))

# checking for valid customer ID and if it is valid, then append to the new list
    while True:
        customer_id = input("enter customer ID: ")
        if customer_id =="":
            print("customer ID cannot be empty!")
            continue

        for ids in customers[1:]:
            if ids[0] == customer_id:
                print("vehicle ID already exists.  Please enter a unique vehicle ID.")
                break
        else:
            customers_add.append(customer_id)
            break

        # checking if DOB is valid and if it checks all validations, add to the list
    while True:
        current_year = 2026
        customer_dob = int(input("enter customer DOB: "))
        customer_age = current_year - customer_dob
        if customer_dob <=0:
            print("customer DOB cannot be negative.")
            continue
        if customer_age < 18:
            print("customer must be 18 and above to rent a vehicle.")
            continue
        else:
            customers_add.append(customer_dob)
            break
    while True:
        customer_first = input("enter customer first name: ")
        if customer_first =="":
            print(" first name cannot be empty.")
            continue
        else:
            customers_add.append(customer_first)
            break
    while True:
        customer_last = input("enter customer last name: ")
        if customer_last =="":
            print("customer last name cannot be empty.")
            continue
        else:
            customers_add.append(customer_last)
            break
    while True:
        customer_nationality = input("enter customer nationality: ")
        if customer_nationality =="":
            print("customer nationality cannot be empty.")
            continue

        else:
            customers_add.append(customer_nationality)
            break

    with open("customer.txt","a")as customerAppend:
        content = ""
        for contents in customers_add:
            content = content + str(contents) + ", "
        customerAppend.write(content[:-2] + "\n")
    print("New customer added successfully!")



def update_customer():
    customers_lst = []

    with open("customer.txt", "r") as customers_file:
        for line in customers_file:
            customers_lst.append(line.strip().split(", "))

    while True:

        customer_summary()
        customers_code = input("Please enter the customer code that you want to update(press 9 to exit): ").strip()

        if customers_code == "9":
            print("exited successfully!")
            break

        found = False
        row_index = 1  # 1 so that we can skip header row

        for record in customers_lst[1:]:
            if record[0] == customers_code:
                found = True
                break
            row_index += 1

        if not found:
            print("code doesn't exist, please try again.")
            continue

        print("1- DOB")
        print("2- First Name")
        print("3- Last Name")
        print("4- Nationality")
        print("5- Delete last entry")
        print("press 9 to return to the previous menu")
        user_choice = int(input("choose the field you would like to update: "))

        if user_choice == 1:
            try:
                updated_dob = int(input("enter new DOB value: "))
                if updated_dob <=0:
                    print("DOB cannot be negative.")
                    continue
                if updated_dob <=2000:
                    print("No DOB available.")
                    continue


                customers_lst[row_index][1] = updated_dob


            except ValueError:
                print("invalid input, please enter a number shown.")

        elif user_choice == 2:
            updated_firstname = input("enter new first name: ")
            if updated_firstname =="":
                print("cannot be empty.")
                continue

            customers_lst[row_index][2] = updated_firstname

        elif user_choice == 3:
            updated_lastname = input("enter new last name: ")
            if updated_lastname =="":
                print("Model cannot be empty.")
                continue
            customers_lst[row_index][3] = updated_lastname

        elif user_choice == 4:
            updated_nationality = input("enter new nationality: ")
            if updated_nationality =="":
                print("nationality cannot be empty.")
                continue


            customers_lst[row_index][4] = updated_nationality

        elif user_choice == 5:
            customers_lst.pop(row_index)
            print("row deleted successfully!")


        elif user_choice == 9:
            break


        with open ("customer.txt", "w") as vehicleWrite:
            for row in customers_lst:
                line = ""
                for item in row:
                    line = line + str(item) + ", "
                vehicleWrite.write(line[:-2] + "\n")


def search_customer():
    current_lst = []

    with open("customer.txt", "r") as customerSearch:
        for line in customerSearch:
            current_lst.append(line.strip().split(", "))

    while True:
        search_firstname = input("Enter first name or press b to break: ")

        if search_firstname.lower() == "b":
            break

        if search_firstname == "":
            print("First name cannot be empty.")
            continue

        search_lastname = input("Enter last name: ")

        if search_lastname == "":
            print("Last name cannot be empty.")
            continue

        found_name = False

        for names in current_lst:
            if search_firstname == names[2] and search_lastname == names[3]:
                print("First name and last name exist. The customer code is " + names[0])
                found_name = True
                break

        if not found_name:
            print("Customer doesn't exist, please try again.")



def customer_summary():
    recording = []
    try:
        with open('customer.txt', 'r') as customerTextFile:
            for l in customerTextFile:
                recording.append(l.strip().split(", "))
        print("customer File")
        print("-" * 130)

        for heading in recording[0]:
            print(f"{heading:20}", end="")
        print()

        for items in recording[1:]:
            for index in range(len(items)):
                if index == 1:
                    print(f"{items[index]:<20}", end="")
                else:
                    print(f"{items[index]:20}", end="")
            print()
    except FileNotFoundError:
        print("customer.txt file not found")

def rentals_function():
    saved_password = "Rentalinfo"
    while True:
        print("welcome! please enter your password!: ")
        password = input()
        if password == saved_password:
            print("Welcome!")
        else:
            print("password incorrect")
            continue

        print("choose an option: ")
        print("1. Add new rental")
        print("2. Update rental information")
        print("3. search for a rental")
        print("6. Generate rental report")

        user_choice = input("please choose an option: ")
        if user_choice == "1":
            add_rental()
        elif user_choice == "2":
           update_rental()
        elif user_choice == "6":
            rentals_summary()
        else:
            print("invalid input! please try again.")
            continue
        break


def add_rental():
    rentals=[]
    rentals_add=[]
    with open("rental.txt","r")as rentals_file:
        for line in rentals_file:
            rentals.append(line.strip().split(", "))

# checking for valid rental ID and if it is valid, then append to the new list
    while True:
        rental_id = input("enter rental ID: ")
        if rental_id =="":
            print("ID cannot be empty!")
            continue

        for ids in rentals[1:]:
            if ids[0] == rental_id:
                print("rental ID already exists.  Please enter a unique ID.")
                break
        else:
            rentals_add.append(rental_id)
            break

        # checking if duration is valid and if it checks all validations, add to the list
    while True:

        rental_duration = int(input("enter customer DOB: "))

        if rental_duration <=0:
            print("duration cannot be negative.")
            continue

        else:
            rentals_add.append(rental_duration)
            break
    while True:
        rental_vehicle_id = input("enter customer first name: ")
        if rental_vehicle_id =="":
            print(" cannot be empty.")
            continue
        else:
            rentals.append(rental_vehicle_id)
            break
    while True:
        rental_customer_id = input("enter customer ID: ")
        if rental_customer_id =="":
            print("cannot be empty.")
            continue
        else:
            rentals.append(rental_customer_id)
            break
    while True:
        rental_damages = input("update damages ")

        if rental_damages == "":
            print("cannot be empty.")
            continue

        if rental_damages != "Yes" and rental_damages != "No":
            print("invalid input! please try again.")
            continue

        rentals.append(rental_damages)
        break

    with open("rentals.txt","a")as rentalsAppend:
        content = ""
        for contents in rentals:
            content = content + str(contents) + ", "
        rentalsAppend.write(content[:-2] + "\n")
    print("added successfully!")



def update_rental():
    rentals_lst = []

    with open("rentals.txt", "r") as rentals_file:
        for line in rentals_file:
            rentals_lst.append(line.strip().split(", "))

    while True:

        rentals_summary()
        renters_code = input("Please enter the renter code that you want to update(press 9 to exit): ").strip()

        if renters_code == "9":
            print("exited successfully!")
            break

        found = False
        row_index = 1  # 1 so that we can skip header row

        for record in rentals_lst[1:]:
            if record[0] == renters_code:
                found = True
                break
            row_index += 1

        if not found:
            print("code doesn't exist, please try again.")
            continue

        print("1- Duration(hrs)")
        print("2- Damages")
        print("3- Delete last entry")
        print("press 9 to return to the previous menu")
        user_choice = int(input("choose the field you would like to update: "))

        if user_choice == 1:
            try:
                updated_duration = int(input("enter new value: "))
                if updated_duration <=0:
                    print("Duration cannot be negative.")
                    continue
                if updated_duration <=2000:
                    print("No Duration available.")
                    continue


                rentals_lst[row_index][1] = updated_duration


            except ValueError:
                print("invalid input, please enter a number shown.")


        elif user_choice == 2:
            updated_damages = input("enter new damages: ")
            if updated_damages =="":
                print("damages cannot be empty.")
                continue
            if updated_damages != "Yes" and updated_damages != "No":
                print("invalid input! please try again.")
                continue

            rentals_lst[row_index][4] = updated_damages

        elif user_choice == 5:
            rentals_lst.pop(row_index)
            print("row deleted successfully!")


        elif user_choice == 9:
            break


        with open ("rentals.txt", "w") as rentalsWrite:
            for row in rentals_lst:
                line = ""
                for item in row:
                    line = line + str(item) + ", "
                rentalsWrite.write(line[:-2] + "\n")



def rentals_summary():
    transactions = []
    try:
        with open('rentals.txt', 'r') as rentalTransactionTextFile:
            for l in rentalTransactionTextFile:
                transactions.append(l.strip().split(", "))
        print("rentals File")
        print("-" * 130)

        for heading in transactions[0]:
            print(f"{heading:20}", end="")
        print()

        for items in transactions[1:]:
            for index in range(len(items)):
                if index == 1:
                    print(f"{items[index]:<20}", end="")
                else:
                    print(f"{items[index]:20}", end="")
            print()
    except FileNotFoundError:
        print("rentals.txt file not found")




main()



