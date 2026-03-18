rental_list = [
    ['rental_ID', 'duration(hrs)', 'vehicle_id', 'customer_id', 'Damages'],
    ['R00001', 24, 'V00003', 'C00017', 'No'],
    ['R00002', 12, 'V00001', 'C00005', 'Yes'],
    ['R00003', 48, 'V00005', 'C00022', 'No'],
    ['R00004', 6,  'V00002', 'C00011', 'No'],
    ['R00005', 72, 'V00004', 'C00003', 'Yes'],
    ['R00006', 10, 'V00003', 'C00029', 'No'],
    ['R00007', 36, 'V00001', 'C00014', 'No'],
    ['R00008', 5,  'V00005', 'C00008', 'No'],
    ['R00009', 24, 'V00002', 'C00025', 'Yes'],
    ['R00010', 18, 'V00004', 'C00001', 'No'],
    ['R00011', 30, 'V00003', 'C00020', 'No'],
    ['R00012', 8,  'V00001', 'C00012', 'No'],
    ['R00013', 15, 'V00005', 'C00027', 'Yes'],
    ['R00014', 20, 'V00002', 'C00006', 'No'],
    ['R00015', 50, 'V00004', 'C00018', 'No'],
    ['R00016', 16, 'V00001', 'C00009', 'No'],
    ['R00017', 9,  'V00003', 'C00024', 'Yes'],
    ['R00018', 28, 'V00005', 'C00004', 'No'],
    ['R00019', 22, 'V00002', 'C00030', 'No'],
    ['R00020', 14, 'V00004', 'C00016', 'No'],
    ['R00021', 60, 'V00003', 'C00007', 'Yes'],
    ['R00022', 7,  'V00001', 'C00028', 'No'],
    ['R00023', 32, 'V00005', 'C00010', 'No'],
    ['R00024', 24, 'V00002', 'C00021', 'No'],
    ['R00025', 40, 'V00004', 'C00013', 'Yes'],
    ['R00026', 11, 'V00003', 'C00002', 'No'],
    ['R00027', 19, 'V00001', 'C00026', 'No'],
    ['R00028', 26, 'V00005', 'C00019', 'No'],
    ['R00029', 13, 'V00002', 'C00023', 'Yes'],
    ['R00030', 4,  'V00004', 'C00015', 'No']
]

try:
    with open ('rentals.txt','w') as rentalsFile:
        for row in rental_list:
            line = ""
            for item in row:
                line = line + str(item) + ", "
            rentalsFile.write(line[:-2] + "\n")
except FileNotFoundError:
    print("File not found")

recording = []
try:
        with open('rentals.txt', 'r') as customerTextFile:
            for l in customerTextFile:
                recording.append(l.strip().split(", "))
        print("rental File")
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
        print("rental.txt file not found")




