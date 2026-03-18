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
    customers_update = []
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


            customers_lst[row_index][3] = updated_nationality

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



customer_function()




