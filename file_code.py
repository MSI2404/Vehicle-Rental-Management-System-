accounting_list = [
['payment_code','payment_amount','date_of_rental','payment_status','customer_ID','rental_ID','car_model'],

['P00001',1200,'01/03/2024','paid','CU0007','RC0012','Lamborghini Urus'],
['P00002',1050,'02/03/2024','unpaid','CU0015','RC0004','BMW M4'],
['P00003',1500,'03/03/2024','paid','CU0003','RC0021','Ferrari 488'],
['P00004',800,'04/03/2024','paid','CU0020','RC0017','Mercedes E-Class'],
['P00005',1365,'05/03/2024','unpaid','CU0011','RC0009','Audi R8'],

['P00006',1000,'06/03/2024','paid','CU0025','RC0014','BMW M4'],
['P00007',1500,'07/03/2024','paid','CU0009','RC0025','Ferrari 488'],
['P00008',840,'08/03/2024','unpaid','CU0018','RC0006','Mercedes E-Class'],
['P00009',1200,'09/03/2024','paid','CU0001','RC0029','Lamborghini Urus'],
['P00010',1300,'10/03/2024','paid','CU0029','RC0011','Audi R8'],

['P00011',1050,'11/03/2024','unpaid','CU0013','RC0019','BMW M4'],
['P00012',1500,'12/03/2024','paid','CU0022','RC0008','Ferrari 488'],
['P00013',800,'13/03/2024','paid','CU0005','RC0023','Mercedes E-Class'],
['P00014',1365,'14/03/2024','unpaid','CU0017','RC0016','Audi R8'],
['P00015',1200,'15/03/2024','paid','CU0026','RC0027','Lamborghini Urus'],

['P00016',1000,'16/03/2024','paid','CU0008','RC0010','BMW M4'],
['P00017',840,'17/03/2024','unpaid','CU0021','RC0020','Mercedes E-Class'],
['P00018',1500,'18/03/2024','paid','CU0019','RC0024','Ferrari 488'],
['P00019',1365,'19/03/2024','unpaid','CU0014','RC0002','Audi R8'],
['P00020',1200,'20/03/2024','paid','CU0028','RC0028','Lamborghini Urus'],

['P00021',1000,'21/03/2024','paid','CU0006','RC0015','BMW M4'],
['P00022',800,'22/03/2024','paid','CU0023','RC0007','Mercedes E-Class'],
['P00023',1575,'23/03/2024','unpaid','CU0012','RC0018','Ferrari 488'],
['P00024',1300,'24/03/2024','paid','CU0010','RC0005','Audi R8'],
['P00025',1200,'25/03/2024','paid','CU0027','RC0026','Lamborghini Urus'],

['P00026',1050,'26/03/2024','unpaid','CU0004','RC0013','BMW M4'],
['P00027',800,'27/03/2024','paid','CU0016','RC0022','Mercedes E-Class'],
['P00028',1500,'28/03/2024','paid','CU0024','RC0030','Ferrari 488'],
['P00029',1365,'29/03/2024','unpaid','CU0002','RC0001','Audi R8'],
['P00030',1200,'30/03/2024','paid','CU0030','RC0003','Lamborghini Urus']
]
try:
    with open('payments.txt', 'w') as accountantTextFile:
        for row in accounting_list:
            line = ""
            for item in row:
                line = line + str(item) + ", "
            accountantTextFile.write(line[:-2] + "\n")
except FileNotFoundError:
    print("payments.txt file not found")

