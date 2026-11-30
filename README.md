# Smart Parking Management System 🚗

## Project Overview

The Smart Parking Management System is a Python-based console application designed to manage vehicle parking efficiently. It handles vehicle entry, automatic parking slot allocation, vehicle search, parking duration calculation, and bill generation.

The project supports three types of vehicles: Cars, Bikes, and Trucks, with different parking rates.

## Features

- Manages 10 parking slots.
- Supports Cars, Bikes, and Trucks.
- Automatically allocates the first available parking slot.
- Validates vehicle numbers and prevents duplicate entries.
- Displays available and occupied parking slots.
- Searches for parked vehicles.
- Calculates actual parking duration in hours, minutes, and seconds.
- Generates parking charges based on vehicle type and duration.
- Displays vehicle entry and exit times in standard date and time format.

## Unique Implementations

1. **Automatic Slot Allocation:** Assigns the first available parking slot automatically.
2. **Dynamic Time-Based Billing:** Calculates parking duration using Python's datetime module and rounds partial hours upward for billing.
3. **Vehicle-Based Pricing:** Uses method overriding to apply different parking rates for different vehicle categories.
4. **Duplicate Vehicle Detection:** Uses a Python set to prevent the same vehicle from being parked twice.
5. **Parking Slot Tracking:** Uses a dictionary to maintain available and occupied parking slots.
6. **Vehicle Number Processing:** Uses string slicing to display the prefix, last four characters, and alternate characters of a vehicle number.

## Parking Rates

| Vehicle Type | Rate Per Hour |
|---|---:|
| Car | ₹50 |
| Bike | ₹20 |
| Truck | ₹100 |

Note: Partial hours are rounded up to the next hour. A minimum charge of one hour applies.

## Technologies Used

- Python
- datetime module
- math module
- Object-Oriented Programming

## Python Concepts Used

- Classes and Objects
- Inheritance
- Polymorphism
- Constructors
- Functions and Methods
- Dictionaries
- Tuples
- Sets
- Loops and Conditional Statements
- Exception Handling
- String Manipulation
- Date and Time Operations

## How to Run

1. Clone the repository:

   `git clone YOUR_REPOSITORY_URL`

2. Open the project folder.

3. Run the Python file:

   `python smart_parking.py`

4. Select an option from the menu.

## Future Enhancements

- Digital Parking Receipt Generation
- Database Integration
- Advance Parking Slot Booking
- Parking Time Alerts
- Graphical User Interface (GUI)
- Parking Analytics and Reports

## Project Status

Current Version: Python Console-Based Application.

## Developed By

Revathi Sanapathi

Python Full Stack Trainee
