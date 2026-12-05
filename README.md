Parcel Delivery Management System

Prepared By: Nadia Hany Fathy

1. Project Overview

The Parcel Delivery Management System is a console-based Python application that manages parcel deliveries. It allows the user to enter parcel information, register different parcel types, display all registered parcels, search for a parcel using its reference number, and cancel a parcel.

The project is implemented using Object-Oriented Programming (OOP) concepts in Python.

2. Project Features

- Create and store delivery address details.
- Register three types of parcels:
  - Regular Parcel
  - Priority Parcel
  - Overseas Parcel
- Calculate the total delivery charge according to the parcel type.
- Validate user input, such as empty text and invalid numeric values.
- Store up to 20 parcels in a dispatch office.
- Display all registered parcels.
- Search for a parcel by its reference number.
- Cancel a parcel using its reference number.

3. OOP Concepts Used

- Classes and Objects: The project uses classes such as Address, Parcel, and DispatchOffice to organize the program.
- Encapsulation: Private attributes protect parcel data. Properties are used to access and validate values.
- Inheritance: RegularParcel, PriorityParcel, and OverseasParcel inherit from the base Parcel class.
- Polymorphism: Parcel subclasses provide their own parcel type and additional information.
- Method Overriding: Child classes override methods such as parcel_kind() and print_additional_info().

4. Parcel Charge Calculation

The basic delivery charge is calculated using:

Base Charge + (Weight × 5)

Additional charges are applied as follows:

- Regular Parcel: Basic delivery charge only.
- Priority Parcel: Basic delivery charge + priority charge.
- Overseas Parcel: Basic delivery charge + border/customs charge.

All charges are displayed in EGP.

5. Project Structure

Assignment02_OOP/

- Assignment02_OOP_reworked.py
- README.md

6. Requirements

- Python 3.x
- No external libraries are required.

7. How to Run

1. Download or clone the project.
2. Open a terminal in the project folder.
3. Run the Python file:

python Assignment02_OOP_reworked.py

4. Follow the instructions displayed in the terminal to enter the dispatch office and parcel details.

8. Program Workflow

1. Enter the dispatch office name.
2. Enter the details of a regular parcel.
3. Enter the details of a priority parcel and its extra charge.
4. Enter the details of an overseas parcel, including its destination country and border charge.
5. The program registers the parcels and displays their information.
6. Enter a reference number to search for a parcel.
7. Enter a reference number to cancel a parcel.
8. The program displays the remaining registered parcels.

9. Notes

- The dispatch office can store a maximum of 20 parcels.
- Parcel weight and base delivery charge must be greater than zero.
- Priority and border charges can be zero, but cannot be negative.
- Required text fields cannot be empty.
