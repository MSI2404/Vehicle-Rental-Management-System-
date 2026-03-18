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
            print("y")
        elif user_choice == "4":
            print("user selected 4")
        elif user_choice == "5":
            print("user selected 5")
        elif user_choice == "6":
            vehicle_summary()
        else:
            print("invalid input! please try again.")
            continue
        break


def add_vehicle():
    vehicles=[]
    vehicles_add=[]
    with open("car.txt","r")as vehicles_file:
        for line in vehicles_file:
            vehicles.append(line.strip().split(", "))
        #print(vehicles)
# checking for valid vehicle ID and if it is valid, then append to the new list
    while True:
        vehicle_id = input("enter vehicle ID: ")
        if vehicle_id =="":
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

        if vehicle_yom <=0:
            print("vehicle YOM cannot be negative.")
            continue
        if vehicle_yom <=2000:
            print("No vehicle with YOM available.")
            continue
        else:
            vehicles_add.append(vehicle_yom)
            break
    while True:
        vehicle_brand = input("enter vehicle brand: ")
        if vehicle_brand =="":
            print("vehicle brand cannot be empty.")
            continue
        else:
            vehicles_add.append(vehicle_brand)
            break
    while True:
        vehicle_model = input("enter vehicle model: ")
        if vehicle_model =="":
            print("vehicle model cannot be empty.")
            continue
        else:
            vehicles_add.append(vehicle_model)
            break
    while True:
        vehicle_chassis = input("enter vehicle chassis ID: ")
        if vehicle_chassis =="":
            print("vehicle chassis cannot be empty.")
            continue
        if len(vehicle_chassis) > 12:
            print("vehicle chassis cannot be longer than 12 characters.")
            continue
        else:
            vehicles_add.append(vehicle_chassis)
            break

    with open("car.txt","a")as vehicleAppend:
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
        vehicle_code = input("Please enter the vehicle code that you want to update(press 9 to exit): ").strip()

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
                if updated_yom <=0:
                    print("YOM cannot be negative.")
                    continue
                if updated_yom <=2000:
                    print("No YOM available.")
                    continue


                vehicles_lst[row_index][1] = updated_yom


            except ValueError:
                print("invalid input, please enter a number shown.")

        elif user_choice == 2:
            updated_brand = input("enter new Brand: ")
            if updated_brand =="":
                print("Brand cannot be empty.")
                continue

            vehicles_lst[row_index][2] = updated_brand

        elif user_choice == 3:
            updated_model = input("enter new Model: ")
            if updated_model =="":
                print("Model cannot be empty.")
                continue
            vehicles_lst[row_index][3] = updated_model

        elif user_choice == 4:
            updated_chassis = input("enter new Chassis: ")
            if updated_chassis =="":
                print("Chassis cannot be empty.")
                continue
            if len(updated_chassis) <12:
                print("Chassis must be greater than 12 characters.")
                continue

            vehicles_lst[row_index][3] = updated_chassis

        elif user_choice == 5:
            vehicles_lst.pop(row_index)
            print("row deleted successfully!")


        elif user_choice == 9:
            break


        with open ("car.txt", "w") as vehicleWrite:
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



administrator_function()







