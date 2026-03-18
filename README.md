# Vehicle Rental Management System

A command-line vehicle rental management system built using Python and fundamental programming concepts.

## Features
- Administrator vehicle management - Provides an overview of all rental operations.
- Customer management - Add, update, delete, search, and view customer records.
- Rental management - Stores and manages rental records, which can be updated as needed.
- Payment tracking - Records transactions and tracks payment status.
- Multiple user roles - Menu-driven system for accessing different functionalities.
- Password protection - Basic access control for each role.

## Technologies
- Python
- File-based storage (.txt)

## System Roles

- Administrator - Manages vehicles and views reports
- Accountant - Handles payments and financial summaries
- Customer Manager - Manages customer records
- Rental Officer - Manages rental transactions

## Project Structure

main.py - Entry point of the application  
administrator_Function.py - Admin operations  
Accountant_Function.py - Payment system  
customer_Function.py - Customer management  
rental_officer.py - Rental operations  

## Default Passwords

- Administrator: Admin1234  
- Customer Manager: Customerinfo  
- Rental Officer: Rentalinfo  

## How to Run

1. Install Python  
2. Run the program:

python main.py

## Future Improvements

- Replace text file storage with a database
- Add a graphical user interface
- Improve authentication system
- Add automated testing