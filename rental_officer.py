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
    customers_update = []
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





