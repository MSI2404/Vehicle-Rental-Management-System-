vehicle_list = [
    ['vehicle_ID', 'YOM', 'vehicle_brand', 'model', 'chassis_ID'],

    ['V00001', 2019, 'Lamborghini', 'Urus', 'LB90M22C88Q3'],
    ['V00002', 2018, 'Ferrari', '488', 'FR66W44Z31M8'],
    ['V00003', 2017, 'Mercedes-Benz', 'E-Class', 'MB72J44Q11X9'],
    ['V00004', 2016, 'BMW', 'M4', 'WR45I91P23L9'],
    ['V00005', 2020, 'Audi', 'R8', 'AU38K20L98P1']
]
try:
    with open ('car.txt','w') as carFile:
        for row in vehicle_list:
            line = ""
            for item in row:
                line = line + str(item) + ", "
            carFile.write(line[:-2] + "\n")
except FileNotFoundError:
    print("File not found")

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



