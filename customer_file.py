customer_list = [
    ['customer_ID', 'Year of Birth', 'first_name', 'last_name', 'Nationality'],
    ['C00001', 1997, 'John', 'Doe', 'American'],
    ['C00002', 1995, 'Jane', 'Smith', 'British'],
    ['C00003', 1992, 'Michael', 'Johnson', 'Canadian'],
    ['C00004', 1998, 'Emily', 'Davis', 'Australian'],
    ['C00005', 1991, 'Daniel', 'Brown', 'American'],
    ['C00006', 1996, 'Olivia', 'Wilson', 'New Zealander'],
    ['C00007', 1993, 'Matthew', 'Taylor', 'Irish'],
    ['C00008', 2004, 'Sophia', 'Anderson', 'Swedish'],
    ['C00009', 1990, 'James', 'Thomas', 'American'],
    ['C00010', 1999, 'Isabella', 'Jackson', 'Canadian'],
    ['C00011', 1995, 'Ethan', 'White', 'British'],
    ['C00012', 2001, 'Mia', 'Harris', 'Australian'],
    ['C00013', 1992, 'Alexander', 'Martin', 'German'],
    ['C00014', 1996, 'Charlotte', 'Thompson', 'American'],
    ['C00015', 1991, 'Benjamin', 'Garcia', 'Spanish'],
    ['C00016', 2005, 'Amelia', 'Martinez', 'Mexican'],
    ['C00017', 1994, 'Lucas', 'Robinson', 'American'],
    ['C00018', 1998, 'Harper', 'Clark', 'Canadian'],
    ['C00019', 1990, 'Henry', 'Rodriguez', 'Spanish'],
    ['C00020', 2000, 'Evelyn', 'Lewis', 'British'],
    ['C00021', 1995, 'Sebastian', 'Lee', 'Singaporean'],
    ['C00022', 1996, 'Abigail', 'Walker', 'American'],
    ['C00023', 1992, 'Jack', 'Hall', 'Australian'],
    ['C00024', 1993, 'Ella', 'Allen', 'Irish'],
    ['C00025', 1994, 'Owen', 'Young', 'Canadian'],
    ['C00026', 1991, 'Avery', 'Hernandez', 'Mexican'],
    ['C00027', 2003, 'Logan', 'King', 'American'],
    ['C00028', 1998, 'Scarlett', 'Wright', 'British'],
    ['C00029', 1990, 'Liam', 'Scott', 'Scottish'],
    ['C00030', 2007, 'Chloe', 'Green', 'Australian'],
]

try:
    with open ('customer.txt','w') as carFile:
        for row in customer_list:
            line = ""
            for item in row:
                line = line + str(item) + ", "
            carFile.write(line[:-2] + "\n")
except FileNotFoundError:
    print("File not found")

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



